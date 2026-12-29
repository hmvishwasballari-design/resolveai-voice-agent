import os

CSP = (
    "default-src 'self'; "
    "script-src 'self'; "
    "style-src 'self'; "
    "img-src 'self' data:; "
    "font-src 'self'; "
    "connect-src 'self'; "
    "media-src 'self' blob:; "
    "object-src 'none'; "
    "base-uri 'self'; "
    "form-action 'self'; "
    "frame-ancestors 'none'"
)

def install_security_headers(app):
    @app.middleware('http')
    async def security_headers(request, call_next):
        response = await call_next(request)
        response.headers['X-Frame-Options'] = 'DENY'
        response.headers['X-Content-Type-Options'] = 'nosniff'
        response.headers['Referrer-Policy'] = 'strict-origin-when-cross-origin'
        response.headers['Permissions-Policy'] = 'camera=(), microphone=(self), geolocation=(), payment=(), usb=()'
        if os.getenv('ENABLE_HSTS', '').lower() == 'true':
            response.headers['Strict-Transport-Security'] = 'max-age=31536000'
        policy = ('Content-Security-Policy' if os.getenv('CSP_ENFORCE', '').lower() == 'true'
                  else 'Content-Security-Policy-Report-Only')
        response.headers[policy] = CSP
        if request.url.path.startswith('/api/'):
            response.headers['Cache-Control'] = 'no-store'
        return response
