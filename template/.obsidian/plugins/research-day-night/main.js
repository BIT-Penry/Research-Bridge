const { Plugin } = require("obsidian");

module.exports = class ResearchDayNight extends Plugin {
  onload() {
    // Only toggle presentation. Keep both saved sidebar states and all open tabs.
    const body = document.body;
    let exit;
    const leave = () => {
      body.classList.remove("rb-reading-focus");
      exit?.remove();
      exit = undefined;
    };
    this.register(leave);
    this.addCommand({
      id: "toggle-reading-focus",
      name: "切换专注阅读 / Toggle reading focus",
      icon: "book-open",
      callback: () => {
        if (exit) return leave();
        exit = body.createEl("button", {
          cls: "rb-focus-exit", text: "退出专注", attr: { type: "button" }
        });
        exit.onclick = leave;
        body.classList.add("rb-reading-focus");
      }
    });

    const schemes = ["minimal-flexoki-light", "minimal-nord-dark"];
    const added = schemes.filter(name => !document.body.classList.contains(name));
    document.body.classList.add(...added);
    this.register(() => document.body.classList.remove(...added));

    let timer, lastBoundary;
    const sync = () => {
      window.clearTimeout(timer);
      const now = new Date();
      const hour = now.getHours();
      const light = hour >= 7 && hour < 19;
      const next = new Date(now);
      next.setHours(hour < 7 ? 7 : light ? 19 : 24 + 7, 0, 0, 0);

      // Respect a manual change until the next day/night boundary or restart.
      if (lastBoundary !== next.getTime()) {
        const theme = light ? "moonstone" : "obsidian";
        if (this.app.vault.getConfig("theme") !== theme) this.app.changeTheme(theme);
        lastBoundary = next.getTime();
      }
      // Recheck the local clock after sleep, timezone changes and long idle periods.
      timer = window.setTimeout(sync, Math.min(60000, next.getTime() - now.getTime()));
    };
    this.register(() => window.clearTimeout(timer));
    this.registerDomEvent(window, "focus", sync);
    this.registerDomEvent(document, "visibilitychange", sync);
    sync();
  }
};
