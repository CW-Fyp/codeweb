# Kit MCP Mula

Pelayan MCP satu fail untuk cPanel (PHP 8.2+). Dua alat contoh, baca sahaja.

1. Muat naik folder `mcp-mula` ke `public_html`.
2. Uji: `curl -X POST https://domain-anda/mcp-mula/index.php -d '{"jsonrpc":"2.0","id":1,"method":"tools/list"}'`
3. Di claude.ai: Customize > Connectors > Add custom connector. Tampal `https://domain-anda/mcp-mula/index.php`, pilih No sign-in.
4. Tanya: "Guna kedai-contoh, berapa harga 3 laksa?"

**Pelayan ini terbuka kepada sesiapa yang tahu alamatnya.** Jangan letak data peribadi, dan jangan tambah alat yang menulis atau memadam tanpa log masuk (OAuth).
