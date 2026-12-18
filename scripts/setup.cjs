#!/usr/bin/env node
const {createInterface} = require('node:readline');
const {join, dirname} = require('node:path');
const {homedir} = require('node:os');
const {existsSync, cpSync, mkdirSync} = require('node:fs');
const custom = process.env.CODEX_HOME && join(process.env.CODEX_HOME,'skills');
const canonical = join(homedir(),'.agents','skills');
const {spawnSync} = require('node:child_process');

async function choose() {
  const input = createInterface({input:process.stdin, crlfDelay:Infinity});
  const lines = input[Symbol.asyncIterator]();
  async function ask(prompt) {
    process.stdout.write(prompt+' ');
    const line = await lines.next();
    return line.done ? '' : line.value.trim();
  }
  try {
    const ru = await ask('1 English / 2 Русский [1]') === '2';
    const msg = (en,rus) => ru ? rus : en;
    const mode = await ask(msg(
      '1 CSV and public pages / 2 Local Browser (Windows) / 3 API / 4 existing tools [1]',
      '1 CSV и открытые страницы / 2 Local Browser (Windows) / 3 API / 4 готовые подключения [1]')) || '1';
    if (!['1','2','3','4'].includes(mode)) throw Error('Choose 1–4.');
    const browser = mode === '2' && process.platform === 'win32';
    if (mode === '2' && !browser)
      console.log(msg('Local Browser requires Windows. Use another connected browser or exports.',
        'Local Browser работает в Windows. Используйте другой подключённый браузер или выгрузки.'));
    const names = browser ? ['yandex-seo','local-browser'] : ['yandex-seo'];
    const pending = names.filter(name => ![canonical,join(homedir(),'.codex','skills'),custom]
      .some(dir => dir && existsSync(join(dir,name,'SKILL.md'))));
    const ok = !pending.length || /^(yes|y|да|д)$/i.test(await ask(
      msg('Install for Codex in all projects: ','Установить для Codex во всех проектах: ')+
      pending.map(n=>'joewebkid/'+n).join(', ')+'? [y/N]'));
    const extra = custom && custom !== canonical ? names.filter(name =>
      !existsSync(join(custom,name)) && (pending.includes(name) || existsSync(join(canonical,name,'SKILL.md')))) : [];
    const copy = ok && extra.length && /^(yes|y|д|да)$/i.test(await ask(msg(
      'Custom CODEX_HOME. Also copy to its skills folder? Skip if already visible.',
      'Задан CODEX_HOME. Скопировать также в его папку skills? Пропустите, если навыки уже видны.')+' [y/N]'));
    return {msg,ru,mode,browser,pending,ok,copy,extra};
  } finally { input.close(); }
}

async function main(){
  const {msg,ru,mode,browser,pending,ok,copy,extra} = await choose();
  if (!ok) return;
  for (const name of pending) {
    const args = ['--yes','--package=skills@1.11.0','--','skills','add','joewebkid/'+name,
      '--agent','codex','--skill',name,'--copy','--global','--yes'];
    const npx = join(dirname(process.execPath),'node_modules/npm/bin/npx-cli.js');
    const result = process.env.npm_execpath ?
      spawnSync(process.execPath,[process.env.npm_execpath,'exec',...args],{stdio:'inherit'}) :
      existsSync(npx) ? spawnSync(process.execPath,[npx,...args],{stdio:'inherit'}) :
      spawnSync('npx',args,{stdio:'inherit'});
    if (result.status !== 0 || !existsSync(join(homedir(),'.agents','skills',name,'SKILL.md')))
      throw Error('Check installation: '+name);
  }
  if (copy) {
    mkdirSync(custom,{recursive:true});
    for (const name of extra) {
      const target=join(custom,name);
      if (existsSync(target)) continue;
      cpSync(join(canonical,name),target,{recursive:true,errorOnExist:true,force:false});
      console.log(msg('Copied: ','Скопировано: ')+name);
    }
  }
  if (!pending.length) console.log(msg('Keeping existing skills.','Существующие навыки сохранены.'));
  console.log(msg('Open a new Codex session and paste:','В новой сессии Codex отправьте запрос:'));
  if(browser) console.log(msg(
    '$yandex-seo Use $local-browser to set up a dedicated Yandex profile. Ask me which services to connect, confirm MCP registration and let me sign in manually. Check access without changing the sites.',
    '$yandex-seo Настрой отдельный профиль Яндекса через $local-browser. Уточни нужные сервисы, согласуй регистрацию MCP и дай мне войти вручную. Проверь доступ без изменений на сайтах.'));
  else if(mode==='3') console.log(msg('$yandex-seo Guide me through read-only API setup.','$yandex-seo Помоги настроить доступ к API только для чтения.'));
  else if(mode==='1') console.log(msg('$yandex-seo Compare the two bundled CSV examples.','$yandex-seo Сравни два демонстрационных CSV из папки examples навыка.'));
  else console.log(msg('$yandex-seo Check existing tools and confirm the site.','$yandex-seo Проверь доступные инструменты и уточни сайт.'));
  console.log('https://github.com/joewebkid/yandex-seo/blob/main/references/connect'+(ru?'.ru':'')+'.md');
}
main().catch(e=>{console.error(e.message);process.exitCode=1;});
