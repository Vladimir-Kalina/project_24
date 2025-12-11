from aiohttp import web
import asyncio


app = web.Application()





class ChatManager:
    
    def __init__(self):
        self.connected_clients = {}  # {'user_id': ws} dict подключенных клиентов
        self.next_client_id = 1
        self._lock = asyncio.Lock()
        
        
    async def add_client(self, ws):
        async with self._lock:
            client_id = self.next_client_id
            self.connected_clients[ws] = client_id
            self.next_client_id += 1
            
        await self.broadcast(f'New user connected.\nTotal:\n{len(self.connected_clients)}')    
        #print(2)
        
    async def remove_client(self, ws):
        #print(3)
        disconected_client = self.connected_clients.pop(ws, None) # safe pop
        await self.broadcast(f'User: {disconected_client} disconnected.\nTotal:\n{len(self.connected_clients)}')
        #print(4)
        
        
    async def broadcast(self, message, sender_id=None):
        #print(5)
        for ws in self.connected_clients.keys():
            #print(6)
            try:
                if sender_id != None:
                    await ws.send_str(f'User {sender_id}: {message}')
                else:
                    await ws.send_str(f'циркуляр: {message}')
                #print(7)
            except Exception as e:
                print(f'Error sending message: {e}')

    async def sender_id(self, ws):
        sender_id = self.connected_clients.get(ws, None)
        return sender_id



chat_manager = ChatManager()

async def websocket_handler(request):
    print(' websocket_handler started')
    # создаем подключение
    ws = web.WebSocketResponse()
    #print('2 web.WebSocket complite')
    
    
    try:
        await ws.prepare(request)
        #print('3 WebSocket соединение установлено')
    except Exception as e:
        print(f"❌ Ошибка при подготовке WebSocket: {e}")
        return ws
       
    await chat_manager.add_client(ws)
    
    sender_id = await chat_manager.sender_id(ws)
    print(f' new client {sender_id}: connected')
    try:
        #print("🔍 5. Вход в главный цикл сообщений")
        #главный цикл обработки сообщений
        async for message in ws:
            #print(f"🔍 6. Получено сообщение типа: {message.type}")
                  
            if message.type == web.WSMsgType.TEXT:
                
                print(f' получено сообщение от {sender_id}: {message.data}')
                
                await chat_manager.broadcast(message=message.data, sender_id=sender_id)
            
            elif message.type == web.WSMsgType.ERROR:
                print(f'8 WebSocket ошибка: {ws.exception()}')
                
    finally:
        
        #print("🔍 10. Начало блока finally")
        #клиент отключился
        
        await chat_manager.remove_client(ws)
        print(f'клиент {sender_id} отключился')
        
    return ws

async def index_handler(request):
    """Простая HTML страница для тестирования WebSocket"""
    print('index_handler запущен')
    html = """
    <!DOCTYPE html>
    <html>
    <head>
        <title>WebSocket Chat Test</title>
    </head>
    <body>
        <h2>WebSocket Chat Test</h2>
        <div id="messages" style="border: 1px solid #ccc; height: 300px; overflow-y: scroll; padding: 10px;"></div>
        <input type="text" id="messageInput" placeholder="Введите сообщение..." style="width: 300px;">
        <button onclick="sendMessage()">Отправить</button>
        
        <script>
            console.log("🔄 Скрипт запускается...")
            const ws = new WebSocket('ws://localhost:8011/ws');
            const messages = document.getElementById('messages');
            
            ws.onopen = function(event) {
                console.log("✅ WebSocket подключен");
                document.getElementById('messages').innerHTML += '<div>Подключено к серверу</div>';
                };
            ws.onmessage = function(event) {
                const message = document.createElement('div');
                message.textContent = event.data;
                messages.appendChild(message);
                messages.scrollTop = messages.scrollHeight;
            };
            
            function sendMessage() {
                const input = document.getElementById('messageInput');
                if (input.value) {
                    ws.send(input.value);
                    input.value = '';
                }
            }
            
            // Отправка по Enter
            document.getElementById('messageInput').addEventListener('keypress', function(e) {
                if (e.key === 'Enter') sendMessage();
            });
        </script>
    </body>
    </html>
    """
    return web.Response(text=html, content_type='text/html')





app.router.add_get('/ws', handler=websocket_handler)
app.router.add_get('/', index_handler)

if __name__ == '__main__':
    print('Started WebSocket server: ws://localhost:8011/ws')
    web.run_app(app, host='localhost', port=8011)