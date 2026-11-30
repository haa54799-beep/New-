import { createConverter, discoverRuntime } from '../../.cache/office-tools/node_modules/@deepseek-ai/libreoffice-kit/lib/index.js';
import path from 'node:path';
import fs from 'node:fs';
const inputPath=path.resolve(process.argv[2]);
const outputPath=path.resolve(process.argv[3]);
const options={timeoutMs:180000,maxImageResolution:300,fontDirectories:['/usr/share/fonts/truetype/dejavu'],initialFontFamilies:['DejaVu Serif','DejaVu Sans']};
const runtime=discoverRuntime(options);
const converter=await createConverter(options);
try {
 const result=await converter.render({inputPath,outputPath});
 console.log(JSON.stringify({inputPath,outputPath,runtime,result},null,2));
} finally {await converter.dispose();}
