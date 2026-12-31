import {defineConfig} from '@playwright/test'
export default defineConfig({testDir:'./tests',workers:process.env.CI?2:4,reporter:'list'})
