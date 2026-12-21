const achievements = {
  format: function(text, count) {
    return text?.replaceAll('$', count);
  },

  log: function(message, icon) {
    const achLogL = document.querySelector('interface .log');
    const achL = document.createElement("span");
    achL.innerHTML = `${!!icon?`<img src="achievements/icons/${icon}">`:""}<span>${message}</span>`;
    achLogL.appendChild(achL);
    const hold_on = getComputedStyle(achL).getPropertyValue("--hold-on").trim();
    const timeout = hold_on.endsWith('ms') ? parseFloat(hold_on) : parseFloat(hold_on) * 1000;
    achL.timer = setTimeout(() => {
      achL.classList.add('fading-out');
      achL.addEventListener('transitionend', achL.remove);
    }, timeout);
    return;
  },

  unlock: function(ach, count) {
    const entry = this.dict?.[ach];
    if (!entry) return;

    const stage = entry.stages?.[count];
    let achName = this.format(entry.name, count);
    let icon = this.format(entry.icon, count);
    if (count !== undefined) {
      if (!stage || stage.unlocked) return;
      achName = stage.name ?? achName;
      icon = stage.icon ?? icon;
      stage.unlocked = true;
    } else {
      if (entry.unlocked) return;
      entry.unlocked = true;
    }

    this.log(achName, icon);
  },

  progress: function(ach, diff = 1) {
    const entry = this.dict?.[ach];
    if (!entry) return;
    if (!entry.stages) {
      if (!entry?.remaining) return;
      entry.remaining -= diff;
      if (entry.remaining === 0) this.unlock(ach);
      return;
    }
    entry.progress = (entry.progress ?? 0) + diff;
    this.unlock(ach, entry.progress);
    return;
  },

  reset: function(ach) {
    const entry = this.dict?.[ach];
    if (!entry) return;
    entry.progress = 0;
  },

  dict: {}
};

achievements.dict = await fetch(new URL('./achievements.json', import.meta.url)).then(r=>r.json());

export default achievements;