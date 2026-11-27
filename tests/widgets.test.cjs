const fs = require("node:fs");
const assert = require("node:assert/strict");
const test = require("node:test");
const {JSDOM, ResourceLoader, VirtualConsole} = require("jsdom");

for (const name of ["gateway-map", "compare-cards", "calculator", "itinerary-tabs"]) {
  test(name, () => {
    const attempts = [];
    const errors = [];
    class Offline extends ResourceLoader {
      fetch(url) {
        attempts.push(url);
        return null;
      }
    }
    const console = new VirtualConsole().on("jsdomError", error => errors.push(error));
    const html = fs.readFileSync(`assets/widgets/${name}.html`, "utf8");
    const dom = new JSDOM(html, {
      runScripts: "dangerously", resources: new Offline(), virtualConsole: console,
      url: "https://example.com/", beforeParse(window) {
        for (const method of ["fetch", "XMLHttpRequest", "WebSocket", "EventSource"]) {
          window[method] = () => { attempts.push(method); throw Error(method); };
        }
      },
    });
    try {
      const root = dom.window.document.querySelector("section.wgt");
      assert.ok(root);
      assert.ok(root.querySelector("button, input, select"));
      const scope = "." + Array.from(root.classList).find(value => value.startsWith("wgt-"));
      const inspect = rules => Array.from(rules).forEach(rule => {
        if (rule.selectorText) {
          assert.ok(rule.selectorText.split(",").every(selector => selector.trim().startsWith(scope)), rule.selectorText);
        } else if (rule.cssRules) {
          inspect(rule.cssRules);
        }
      });
      inspect(root.querySelector("style").sheet.cssRules);
      const filter = root.querySelector('[aria-pressed="false"]');
      if (filter) {
        filter.click();
        assert.equal(filter.getAttribute("aria-pressed"), "true");
      }
      const tab = root.querySelector('[aria-selected="false"]');
      if (tab) {
        tab.click();
        assert.equal(tab.getAttribute("aria-selected"), "true");
      }
      if (name === "calculator") {
        const input = root.querySelector("input");
        const output = root.querySelector("[aria-live]");
        const before = output.textContent;
        input.value = Number(input.value) + 1;
        input.dispatchEvent(new dom.window.Event("input"));
        assert.notEqual(output.textContent, before);
      }
      assert.deepEqual(errors, []);
      assert.deepEqual(attempts, []);
    } finally {
      dom.window.close();
    }
  });
}
