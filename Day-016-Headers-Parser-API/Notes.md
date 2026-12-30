## What are Headers?

Headers are extra information sent with every request,
like browser name (User-Agent), language, host, and API Keys.
They are not visible in thr URL.

## What I Learned:
- What are HTTP Headers
- How to read headers using Header()
- How to get all headers using Request
- Custom headers like X-Custom-Header
- API Key Aauthentication using headers
- Underscore to hyphen conversion in header names

## How to test in /docs:
- /headers will show all headers sent by your browser
- /headers/custom - write any value in x-custom-header, example: hello-fastapi
- /headers/api-key - write mysecret123 for success, anything else will give 401 error

## Note:
In Python we write x_custom_header, FastAPI automatically converts it to 
X-Custom-Header. Underscore(_) becomes hyphen(-).