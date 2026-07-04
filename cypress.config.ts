import { defineConfig } from 'cypress';

export default defineConfig({
  e2e: {
    baseUrl: 'http://localhost:3000',
    viewportWidth: 1280,
    viewportHeight: 720,
    video: false,
    screenshotOnRunFailure: true,
    defaultCommandTimeout: 10000,
    pageLoadTimeout: 60000,
    retries: 2,
    specPattern: 'tests/ui/features/**/*.feature',
    supportFile: 'tests/shared/support/e2e.ts',
    setupNodeEvents(on, config) {
      // Setup cucumber preprocessor
      const cucumber = require('cypress-cucumber-preprocessor').default;
      on('file:preprocessor', cucumber());
      return config;
    }
  }
});
