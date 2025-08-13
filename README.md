## Mini Scanner de Vulnerabilidades em Sites
Objetivo:
Verificar se um site possui algumas configurações de segurança básicas ausentes ou comportamentos suspeitos.


### O que ele pode verificar:
‣ Headers de segurança ausentes

‣ X-Frame-Options (previne clickjacking)

‣ X-Content-Type-Options (previne execução de tipos MIME errados)

‣ Content-Security-Policy (limita fontes de conteúdo)

‣ Métodos HTTP habilitados desnecessários

‣ Testar se TRACE, PUT ou DELETE estão ativos.

‣ Certificado SSL/TLS

‣ Verificar se o site usa HTTPS e se o certificado é válido.

‣ Redirecionamento inseguro

‣ Detectar se o site redireciona de HTTP para HTTPS corretamente.
