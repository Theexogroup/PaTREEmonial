// Bloquea documentos internos del repositorio (no son parte del sitio público).
export async function onRequest(context) {
  const path = new URL(context.request.url).pathname.toLowerCase();
  if (path.startsWith('/interno') || path.startsWith('/herramientas') || path.startsWith('/functions')) {
    const page = await context.env.ASSETS.fetch(new URL('/404.html', context.request.url));
    return new Response(page.body, { status: 404, headers: { 'content-type': 'text/html; charset=utf-8', 'x-robots-tag': 'noindex' } });
  }
  return context.next();
}
