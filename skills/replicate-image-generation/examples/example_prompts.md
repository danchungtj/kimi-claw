# Example Prompts for Replicate Image Generation

## API Types Educational Diagrams

### REST API — Bus Route
```
High school computer science textbook illustration, flat vector style, clean educational diagram. A city bus route map showing how REST APIs work. The diagram shows a bus labeled "Client" traveling along a route with six clearly marked bus stops. Each bus stop has a sign with a different endpoint name: Stop 1 sign reads "/users", Stop 2 sign reads "/products", Stop 3 sign reads "/orders", Stop 4 sign reads "/reviews", Stop 5 sign reads "/payments", Stop 6 sign reads "/shipping". At each stop, the bus picks up a small data package icon and drops one off, showing the "request/response" cycle. Each stop is completely independent — the bus doesn't remember previous stops. Arrows show the bus route connecting all stops. 

Text labels on the image: Title at top "REST API — Like a Bus Route with Independent Stops". Subtitle below: "REST API — 像一条有独立站点的公交路线". A callout box in the corner: "Each stop = one endpoint URL. Each ride = one request. Stateless — the bus forgets everything after each stop." in small instructional text.

Color palette: blue route lines, orange bus, white bus stop signs with dark text. Clean white background. Textbook educational quality, no photorealism, no 3D.
```

### GraphQL — Custom Bento Box
```
High school computer science textbook illustration, flat vector style, clean educational diagram. A comparison diagram showing REST vs GraphQL side by side. 

LEFT SIDE labeled "REST": A waiter carrying a huge overloaded tray with many dishes — a whole chicken, a giant fish, a bowl of rice, vegetables, soup — everything even though the customer only wanted rice. The customer at the table looks overwhelmed. Speech bubble from customer: "I only wanted rice..." Caption: "Over-fetching — you get everything".

RIGHT SIDE labeled "GraphQL": A bento box with custom compartments. The customer hands a small order slip to the chef. The order slip reads: "Name: ___  Photo: ___  Price: ___" (three checkboxes ticked). The chef hands back exactly a small tray with only three items matching the checkboxes. Speech bubble from customer: "Exactly what I asked for!" Caption: "Single endpoint — you get only what you request".

Main title at top: "GraphQL — Ask for Exactly What You Need". Subtitle: "GraphQL — 只拿你需要的". Small instructional box at bottom: "One endpoint (/graphql). Client shapes the response. No more, no less." in small text.

Color palette: warm restaurant tones, beige background for the restaurant scenes. Left side slightly muted/reddish (problem), right side bright green/gold (solution). Clean flat style. Textbook educational quality, no photorealism, no 3D.
```

### WebSocket — Phone Call
```
High school computer science textbook illustration, flat vector style, clean educational diagram. A split comparison diagram showing two communication styles.

TOP HALF labeled "REST (HTTP)": Two stick-figure characters. Person A holds an envelope and walks it to Person B, then walks back empty-handed. Person B then writes a reply, walks it to Person A, walks back. Multiple small arrows show this back-and-forth walking. A clock icon shows time passing between each delivery. Label: "Like sending letters — separate request for every message".

BOTTOM HALF labeled "WebSocket": Two stick-figure characters holding tin-can telephones connected by a single taught string/line. Speech bubbles flow simultaneously in BOTH directions along the line. Both characters are talking and listening at the same time. No clock icon — everything is instant. A glowing "LIVE" indicator light on the line. Label: "Like a phone call — both sides talk anytime".

Main title at top: "WebSocket — Always-On Two-Way Connection". Subtitle: "WebSocket — 永远在线的双向连接". A highlight box: "Full-Duplex = Both sides send & receive simultaneously" with the Chinese "全双工 = 双方同时收发". 

Color palette: blue for REST (cool/formal), green for WebSocket (live/connected). Clean white background. Textbook educational quality, no photorealism, no 3D.
```

### gRPC — High-Speed Train
```
High school computer science textbook illustration, flat vector style, clean educational diagram. A speed comparison diagram showing two delivery methods side by side.

LEFT SIDE labeled "REST (JSON over HTTP)": A postal delivery truck on a regular road. The truck carries a large package labeled "JSON Text" that is visibly bulky and wrapped in brown paper. A speedometer shows "1x Speed". The road has traffic lights and stop signs.

RIGHT SIDE labeled "gRPC (Protocol Buffers over HTTP/2)": A sleek high-speed bullet train on an elevated dedicated track. The train carries a compact package labeled "Protobuf Binary" that is small, compressed, and streamlined. A speedometer shows "10x Speed". The track is clear with no stops. Small labels on the train: "Streaming", "Multiplexed". 

Between the two, a conversion visual: Left side shows a text file icon with "{"name":"Alice","age":16}" in readable text. An arrow points to the right side showing a compressed binary block icon with "0x1A FF 3B..." in hex. Label between them: "Binary is 10x faster for machines to read".

Main title at top: "gRPC — The High-Speed Train for Machine-to-Machine". Subtitle: "gRPC — 机器间的高速列车". Warning box at bottom: "⚠️ gRPC is NOT for browsers — it's for server-to-server microservices" with Chinese "⚠️ gRPC 不适用于浏览器 — 用于服务器间微服务通信".

Color palette: muted gray/blue for left (REST), vibrant green/cyan for right (gRPC). Clean white background. Textbook educational quality, no photorealism, no 3D.
```

### Webhooks — Doorbell
```
High school computer science textbook illustration, flat vector style, clean educational diagram. A visual comparison of "polling" vs "webhooks" using a door scenario.

TOP HALF labeled "Polling (Inefficient)": A person stands at a front door, repeatedly opening it every few seconds to check if a package has arrived. Sweat drops and a tired expression. A clock shows many wasted checks with "No package yet... No package yet... No package yet..." thought bubbles. Label: "Constantly checking wastes resources".

BOTTOM HALF labeled "Webhooks (Efficient)": A doorbell button is pressed by a delivery person holding a package. A notification wave travels from the doorbell to the homeowner sitting comfortably on a sofa reading a book, who then calmly walks to the door. The homeowner's phone shows a notification "📦 Package delivered!". Label: "You're notified only when something happens".

Main title at top: "Webhooks — The Doorbell That Tells You When Something Happens". Subtitle: "Webhooks — 像门铃一样即时通知你". 

A diagram in the corner showing the technical flow: Box 1 "Event occurs (e.g. payment)" → Arrow → Box 2 "Server sends HTTP POST" → Arrow → Box 3 "Your callback URL receives data". Below this: "You provide a URL. The server calls YOU when an event happens." with Chinese "你提供一个URL，事件发生时服务器会调用你"。

Color palette: warm home colors, beige/wood tones for the door scene. Clean white background. Textbook educational quality, no photorealism, no 3D.
```

### SOAP — Formal Document
```
High school computer science textbook illustration, flat vector style, clean educational diagram. A formal diagram showing SOAP as an official government document exchange.

CENTER: A large sealed envelope with a red wax seal and official stamps. The envelope is labeled "SOAP Envelope" with sub-labels pointing to different parts: "Header" (top section with authentication stamps), "Body" (middle section with data content), "Fault" (bottom section for error handling). The envelope is made of thick parchment-style material, looking very official.

LEFT SIDE: A government office building labeled "Bank A" sending the envelope.
RIGHT SIDE: A government office building labeled "Bank B" receiving the envelope.

Between them, a contract document labeled "WSDL Contract" that both sides have signed — it defines exactly what messages are allowed, like a legal agreement.

Bottom comparison box: "SOAP vs REST" — left icon shows a formal sealed envelope (SOAP), right icon shows a simple postcard (REST). Caption: "SOAP = Formal registered mail with signatures. REST = A simple postcard." with Chinese "SOAP = 带签名的正式挂号信。REST = 一张简单的明信片"。

Main title at top: "SOAP — The Official Document Protocol". Subtitle: "SOAP — 官方文档协议". Small note: "Still used in banking, government, and enterprise systems" with Chinese "仍在银行、政府和企业系统中使用".

Color palette: formal navy blue, gold/amber wax seal, parchment beige, official red stamps. Clean white background. Textbook educational quality, no photorealism, no 3D.
```

### Decision Tree
```
High school computer science textbook illustration, flat vector style, clean educational diagram. A professional flowchart/decision tree for choosing the right API type.

The tree starts at the TOP with a rounded rectangle containing the question: "What are you building?" (你在构建什么？).

From this, six branches split downward, each a different color-coded path:

Branch 1 (Blue): "Simple CRUD app? Blog, product catalog?" → Rectangle answer: "Use REST" with a small bus icon.
Branch 2 (Purple): "Complex queries? Mobile app with limited bandwidth?" → Rectangle answer: "Use GraphQL" with a small bento box icon.
Branch 3 (Green): "Real-time chat? Live updates? Gaming?" → Rectangle answer: "Use WebSocket" with a small phone icon.
Branch 4 (Cyan): "High-speed microservices? Server-to-server?" → Rectangle answer: "Use gRPC" with a small train icon.
Branch 5 (Orange): "Event notifications? Payment callbacks?" → Rectangle answer: "Use Webhooks" with a small doorbell icon.
Branch 6 (Navy): "Enterprise banking? Government systems?" → Rectangle answer: "Use SOAP" with a small document icon.

At the bottom, a mnemonic box: "Memory Trick: Really Good Web Guys Write Software" with the first letter of each word colored to match: R(EST) G(raphQL) W(ebSocket) G(RPC) W(ebhooks) S(OAP).

Main title at top: "Which API Do I Choose? — Decision Tree". Subtitle: "选择哪种API？— 决策树". 

Clean flowchart style with rounded rectangles, colored branches, and clear arrows. Textbook educational quality, no photorealism, no 3D.
```

### Day in Life Timeline
```
High school social studies/computer science textbook illustration, flat vector style, clean educational timeline. A horizontal day-in-the-life timeline showing a Chinese student's day, from morning to night, connected by API calls.

The timeline has 7 panels, each showing the time, an activity illustration, and the API type used:

Panel 1 — 7:00 AM: A student in bed looking at a weather app on their phone. Phone screen shows a sun icon and temperature. Colored label below: "REST" (blue). Chinese label: "小米天气 · 天气 API".

Panel 2 — 7:30 AM: The student in a car/didi vehicle. A map pin moving in real-time on their phone. Colored label below: "WebSocket" (green). Chinese label: "滴滴出行 · 实时位置更新".

Panel 3 — 8:00 AM: The student scanning a QR code at a breakfast shop with 支付宝. A notification checkmark appears on the shopkeeper's device. Colored label below: "Webhook" (orange). Chinese label: "支付宝 · 支付确认通知".

Panel 4 — 10:00 AM: The student in a classroom group chat on 微信. Multiple speech bubbles going back and forth in real-time. Colored label below: "WebSocket" (green). Chinese label: "微信 · 实时群聊消息".

Panel 5 — 12:00 PM: The student ordering lunch on 美团 app. Behind the app screen, a diagram shows multiple connected boxes (restaurant→payment→delivery) zipping data. Colored label below: "gRPC" (cyan). Chinese label: "美团 · 微服务内部通信".

Panel 6 — 6:00 PM: The student watching a live stream on 抖音. Live comments scrolling on screen in real-time. Colored label below: "WebSocket" (green). Chinese label: "抖音 · 直播弹幕".

Panel 7 — 9:00 PM: The student shopping on 淘宝. Search filters (size, color, price) are checked, and only matching products appear. Colored label below: "GraphQL" (purple). Chinese label: "淘宝 · 精准商品搜索".

Main title at top: "A Day in Your Life — Through APIs". Subtitle: "你的一天 — 通过API连接". A connecting arrow runs across all 7 panels showing the flow of the day. Clean white background. Textbook educational quality, no photorealism, no 3D.
```

## Prompt Structure Template

```
High school [subject] textbook illustration, flat vector style, clean educational diagram. 

LAYOUT:
- [Describe main components and their positions]
- [Specify arrangement: left/right, top/bottom, center]

LABELS:
- "[Label 1]"
- "[Label 2]"
- [List all text that should appear]

NOTES/ARROWS:
- [Describe any arrows, connections, or annotations]

Main title at top: "[Title in English]". Subtitle: "[Title in Chinese]". 

Color palette: [colors]. Clean white background. Textbook educational quality, no photorealism, no 3D.
```

## Tips for Better Results

1. **Always specify "flat vector style"** — This prevents photorealistic output
2. **Always specify "educational diagram"** — Keeps content appropriate
3. **Always specify "16:9 wide landscape format"** — Matches our layout
4. **Use quotes for text that should appear** — Nano Banana Pro renders quoted text
5. **Specify color palette** — Ensures consistent styling
6. **Add "no photorealism, no 3D"** — Prevents unwanted styles
7. **Include both English and Chinese text** — Matches our bilingual format
