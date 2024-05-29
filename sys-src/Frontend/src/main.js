import { setupRoutes } from './routes';
import App from './App.svelte';

const app = new App({
  target: document.body,
  props: {
    name: 'darkness'
  }
});

// Setup routes
//setupRoutes(document.body);

export default app;