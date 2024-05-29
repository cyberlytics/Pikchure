import page from 'page';
import Drawing from './Drawing.svelte';
import App from './App.svelte';

function mountComponent(target, Component, props = {}) {
  const component = new Component({
    target,
    props,
    hydrate: true,
  });

  return component;
}

export function setupRoutes(target) {
  page('/', () => {
    mountComponent(target, App, { name: 'App' });
  });

  page('/draw', () => {
    mountComponent(target, Drawing, { name: 'Drawing' });
  });

  page('*', () => {
    mountComponent(target, App, { name: 'Not Found' });
  });

  page();
}
