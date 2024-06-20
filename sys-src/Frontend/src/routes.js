import page from 'page';
import Drawing from './Drawing.svelte';
import App from './App.svelte';
import Gallery from "./Gallery.svelte";
import SignUp from "./SignUp.svelte";
import Login from "./Login.svelte";
import Logout from "./Logout.svelte";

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

  page("/signup", () => {
    mountComponent(target, SignUp, {name: "SignUp"});
  });

  page("/login", () => {
    mountComponent(target, Login, {name: "Login"});
  });

  page("/logout", () => {
    mountComponent(target, Logout, {name: "Logout"});
  });

  page("/gallery", () => {
    mountComponent(target, Gallery, {name: "Gallery"});
  });

  page('*', () => {
    mountComponent(target, App, { name: 'Not Found' });
  });

  page();
}
