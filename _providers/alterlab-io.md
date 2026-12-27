---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 78.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 514
  human_in_the_loop: 26
  name: AlterLab Agentic Access
  operation_count: 979
  slug: alterlab-io-agentic-access
  summary_line: 979 operations · 514 acting · 26 human-in-the-loop
api_count: 7
apis:
- description: Hosted remote MCP server (Streamable HTTP) exposing AlterLab scraping, search, crawl, extraction, monitoring, data-marketplace and Hands tools to AI agents; OAuth sign-in or API key, with keyless publ
  name: AlterLab MCP Server
  slug: alterlab-mcp-server
- baseURL: https://api.alterlab.io
  baseurl_source: declared
  description: The Account API from AlterLab, for account.
  name: AlterLab Account API
  slug: alterlab-io-account-api
- baseURL: https://api.alterlab.io
  baseurl_source: declared
  description: Link and unlink external OAuth providers to an existing account.
  name: AlterLab Account Linking API
  slug: alterlab-io-account-linking-api
- baseURL: https://api.alterlab.io
  baseurl_source: declared
  description: The Affiliates API from AlterLab, for affiliates.
  name: AlterLab Affiliates API
  slug: alterlab-io-affiliates-api
- baseURL: https://api.alterlab.io
  baseurl_source: declared
  description: The Agent Feedback API from AlterLab, for agent feedback.
  name: AlterLab Agent Feedback API
  slug: alterlab-io-agent-feedback-api
- baseURL: https://api.alterlab.io
  baseurl_source: declared
  description: The Agent Onboarding API from AlterLab, for agent onboarding.
  name: AlterLab Agent Onboarding API
  slug: alterlab-io-agent-onboarding-api
- baseURL: https://api.alterlab.io
  baseurl_source: declared
  description: The Agent Signup API from AlterLab, for agent signup.
  name: AlterLab Agent Signup API
  slug: alterlab-io-agent-signup-api
- baseURL: https://api.alterlab.io
  baseurl_source: declared
  description: The Agent Support API from AlterLab, for agent support.
  name: AlterLab Agent Support API
  slug: alterlab-io-agent-support-api
- baseURL: https://api.alterlab.io
  baseurl_source: declared
  description: The Agent Trial API from AlterLab, for agent trial.
  name: AlterLab Agent Trial API
  slug: alterlab-io-agent-trial-api
- baseURL: https://api.alterlab.io
  baseurl_source: declared
  description: The Agent Visibility API from AlterLab, for agent visibility.
  name: AlterLab Agent Visibility API
  slug: alterlab-io-agent-visibility-api
- baseURL: https://api.alterlab.io
  baseurl_source: declared
  description: The AI Chat API from AlterLab, for ai chat.
  name: AlterLab AI Chat API
  slug: alterlab-io-ai-chat-api
- baseURL: https://api.alterlab.io
  baseurl_source: declared
  description: The AI Visibility API from AlterLab, for ai visibility.
  name: AlterLab AI Visibility API
  slug: alterlab-io-ai-visibility-api
- baseURL: https://api.alterlab.io
  baseurl_source: declared
  description: Manage alert rules and notification channels for monitors.
  name: AlterLab Alerts API
  slug: alterlab-io-alerts-api
- baseURL: https://api.alterlab.io
  baseurl_source: declared
  description: Public-facing analytics and usage statistics.
  name: AlterLab Analytics API
  slug: alterlab-io-analytics-api
- baseURL: https://api.alterlab.io
  baseurl_source: declared
  description: Public product announcements and changelogs.
  name: AlterLab Announcement API
  slug: alterlab-io-announcement-api
- baseURL: https://api.alterlab.io
  baseurl_source: declared
  description: Create, list, and revoke API keys.
  name: AlterLab API Keys API
  slug: alterlab-io-api-keys-api
- baseURL: https://api.alterlab.io
  baseurl_source: declared
  description: The Artifacts API from AlterLab, for artifacts.
  name: AlterLab Artifacts API
  slug: alterlab-io-artifacts-api
- baseURL: https://api.alterlab.io
  baseurl_source: declared
  description: Authentication, registration, and session management.
  name: AlterLab Auth API
  slug: alterlab-io-auth-api
- baseURL: https://api.alterlab.io
  baseurl_source: declared
  description: Extended authentication flows including password reset and email verification.
  name: AlterLab Auth Extended API
  slug: alterlab-io-auth-extended-api
- baseURL: https://api.alterlab.io
  baseurl_source: declared
  description: Enterprise bulk intake endpoints — requires enterprise account type (account_type == 'enterprise'). Contact support to enable.
  name: AlterLab B2B Intake API
  slug: alterlab-io-b2b-intake-api
- baseURL: https://api.alterlab.io
  baseurl_source: declared
  description: The B2B Onboarding API from AlterLab, for b2b onboarding.
  name: AlterLab B2B Onboarding API
  slug: alterlab-io-b2b-onboarding-api
- baseURL: https://api.alterlab.io
  baseurl_source: declared
  description: The B2B Portal API from AlterLab, for b2b portal.
  name: AlterLab B2B Portal API
  slug: alterlab-io-b2b-portal-api
- baseURL: https://api.alterlab.io
  baseurl_source: declared
  description: Submit and manage bulk scraping jobs.
  name: AlterLab Batch API
  slug: alterlab-io-batch-api
- baseURL: https://api.alterlab.io
  baseurl_source: declared
  description: The Beta Features API from AlterLab, for beta features.
  name: AlterLab Beta Features API
  slug: alterlab-io-beta-features-api
- baseURL: https://api.alterlab.io
  baseurl_source: declared
  description: Subscription management, invoices, and payment methods.
  name: AlterLab Billing API
  slug: alterlab-io-billing-api
- baseURL: https://api.alterlab.io
  baseurl_source: declared
  description: Public blog post listing and retrieval.
  name: AlterLab Blog API
  slug: alterlab-io-blog-api
- baseURL: https://api.alterlab.io
  baseurl_source: declared
  description: The Booking API from AlterLab, for booking.
  name: AlterLab Booking API
  slug: alterlab-io-booking-api
- baseURL: https://api.alterlab.io
  baseurl_source: declared
  description: The Buyer Dashboard API from AlterLab, for buyer dashboard.
  name: AlterLab Buyer Dashboard API
  slug: alterlab-io-buyer-dashboard-api
- baseURL: https://api.alterlab.io
  baseurl_source: declared
  description: The BYOK LLM Keys API from AlterLab, for byok llm keys.
  name: AlterLab BYOK LLM Keys API
  slug: alterlab-io-byok-llm-keys-api
- baseURL: https://api.alterlab.io
  baseurl_source: declared
  description: The Contact Lists API from AlterLab, for contact lists.
  name: AlterLab Contact Lists API
  slug: alterlab-io-contact-lists-api
- baseURL: https://api.alterlab.io
  baseurl_source: declared
  description: Discover and scrape entire websites. Start a crawl, poll for progress, cancel with automatic credit refunds. Supports depth crawling, URL filtering, priority scoring, cost controls, change tracking, o
  name: AlterLab Crawl API
  slug: alterlab-io-crawl-api
- baseURL: https://api.alterlab.io
  baseurl_source: declared
  description: Create recurring crawl schedules with cron expressions.
  name: AlterLab Crawl Schedules API
  slug: alterlab-io-crawl-schedules-api
- baseURL: https://api.alterlab.io
  baseurl_source: declared
  description: The Creator Payouts API from AlterLab, for creator payouts.
  name: AlterLab Creator Payouts API
  slug: alterlab-io-creator-payouts-api
- baseURL: https://api.alterlab.io
  baseurl_source: declared
  description: The Creator Storefront API from AlterLab, for creator storefront.
  name: AlterLab Creator Storefront API
  slug: alterlab-io-creator-storefront-api
- baseURL: https://api.alterlab.io
  baseurl_source: declared
  description: The Creator Subscriptions API from AlterLab, for creator subscriptions.
  name: AlterLab Creator Subscriptions API
  slug: alterlab-io-creator-subscriptions-api
- baseURL: https://api.alterlab.io
  baseurl_source: declared
  description: The Cross-sell API from AlterLab, for cross-sell.
  name: AlterLab Cross Sell API
  slug: alterlab-io-cross-sell-api
- baseURL: https://api.alterlab.io
  baseurl_source: declared
  description: The Custom Connectors API from AlterLab, for custom connectors.
  name: AlterLab Custom Connectors API
  slug: alterlab-io-custom-connectors-api
- baseURL: https://api.alterlab.io
  baseurl_source: declared
  description: 'Dashboard widgets: recent activity, usage summaries, and quick stats.'
  name: AlterLab Dashboard API
  slug: alterlab-io-dashboard-api
- baseURL: https://api.alterlab.io
  baseurl_source: declared
  description: The Diagnostics (Public) API from AlterLab, for diagnostics (public).
  name: AlterLab Diagnostics (Public) API
  slug: alterlab-io-diagnostics-public-api
- baseURL: https://api.alterlab.io
  baseurl_source: declared
  description: The Domain Stats (Public) API from AlterLab, for domain stats (public).
  name: AlterLab Domain Stats (Public) API
  slug: alterlab-io-domain-stats-public-api
- baseURL: https://api.alterlab.io
  baseurl_source: declared
  description: The Email Tracking API from AlterLab, for email tracking.
  name: AlterLab Email Tracking API
  slug: alterlab-io-email-tracking-api
- baseURL: https://api.alterlab.io
  baseurl_source: declared
  description: One-click email unsubscribe endpoints.
  name: AlterLab Email Unsubscribe API
  slug: alterlab-io-email-unsubscribe-api
- baseURL: https://api.alterlab.io
  baseurl_source: declared
  description: Submit and query reports from the AlterLab browser extension.
  name: AlterLab Extension Reports API
  slug: alterlab-io-extension-reports-api
- baseURL: https://api.alterlab.io
  baseurl_source: declared
  description: Structured data extraction from web pages using LLM-powered schemas.
  name: AlterLab Extraction API
  slug: alterlab-io-extraction-api
- baseURL: https://api.alterlab.io
  baseurl_source: declared
  description: The Extraction Templates API from AlterLab, for extraction templates.
  name: AlterLab Extraction Templates API
  slug: alterlab-io-extraction-templates-api
- baseURL: https://api.alterlab.io
  baseurl_source: declared
  description: Favicon proxy for displaying site icons in the dashboard.
  name: AlterLab Favicon API
  slug: alterlab-io-favicon-api
- baseURL: https://api.alterlab.io
  baseurl_source: declared
  description: The Feasibility Checker API from AlterLab, for feasibility checker.
  name: AlterLab Feasibility Checker API
  slug: alterlab-io-feasibility-checker-api
- baseURL: https://api.alterlab.io
  baseurl_source: declared
  description: The Feature Flags API from AlterLab, for feature flags.
  name: AlterLab Feature Flags API
  slug: alterlab-io-feature-flags-api
- baseURL: https://api.alterlab.io
  baseurl_source: declared
  description: The Feed Samples API from AlterLab, for feed samples.
  name: AlterLab Feed Samples API
  slug: alterlab-io-feed-samples-api
- baseURL: https://api.alterlab.io
  baseurl_source: declared
  description: Submit user feedback for Cortex extraction quality improvement.
  name: AlterLab Feedback API
  slug: alterlab-io-feedback-api
- baseURL: https://api.alterlab.io
  baseurl_source: declared
  description: Drop-in compatible endpoints for migrating from Firecrawl. Same request format, same response shape — just change the base URL.
  name: AlterLab Firecrawl Compatible API
  slug: alterlab-io-firecrawl-compatible-api
- baseURL: https://api.alterlab.io
  baseurl_source: declared
  description: The Firecrawl v1 Compatible API from AlterLab, for firecrawl v1 compatible.
  name: AlterLab Firecrawl v1 Compatible API
  slug: alterlab-io-firecrawl-v1-compatible-api
- baseURL: https://api.alterlab.io
  baseurl_source: declared
  description: The Firecrawl v2 Compatible API from AlterLab, for firecrawl v2 compatible.
  name: AlterLab Firecrawl v2 Compatible API
  slug: alterlab-io-firecrawl-v2-compatible-api
- baseURL: https://api.alterlab.io
  baseurl_source: declared
  description: The Geocode API from AlterLab, for geocode.
  name: AlterLab Geocode API
  slug: alterlab-io-geocode-api
- baseURL: https://api.alterlab.io
  baseurl_source: declared
  description: The Hands API from AlterLab, for hands.
  name: AlterLab Hands API
  slug: alterlab-io-hands-api
- baseURL: https://api.alterlab.io
  baseurl_source: declared
  description: The Hands Demo API from AlterLab, for hands demo.
  name: AlterLab Hands Demo API
  slug: alterlab-io-hands-demo-api
- baseURL: https://api.alterlab.io
  baseurl_source: declared
  description: Service health checks and readiness probes.
  name: AlterLab Health API
  slug: alterlab-io-health-api
- baseURL: https://api.alterlab.io
  baseurl_source: declared
  description: Poll for job status and retrieve results for delegated (async) scrapes.
  name: AlterLab Jobs API
  slug: alterlab-io-jobs-api
- baseURL: https://api.alterlab.io
  baseurl_source: declared
  description: The Knowledge Base API from AlterLab, for knowledge base.
  name: AlterLab Knowledge Base API
  slug: alterlab-io-knowledge-base-api
- baseURL: https://api.alterlab.io
  baseurl_source: declared
  description: The Listings API from AlterLab, for listings.
  name: AlterLab Listings API
  slug: alterlab-io-listings-api
- baseURL: https://api.alterlab.io
  baseurl_source: declared
  description: The Maintenance API from AlterLab, for maintenance.
  name: AlterLab Maintenance API
  slug: alterlab-io-maintenance-api
- baseURL: https://api.alterlab.io
  baseurl_source: declared
  description: 'Lightweight site structure discovery without scraping. Discover URLs via sitemap parsing and link extraction. List history, compare snapshots, and export results as CSV, JSON, or Sitemap XML. Costs 1 '
  name: AlterLab Map API
  slug: alterlab-io-map-api
- baseURL: https://api.alterlab.io
  baseurl_source: declared
  description: Create recurring map schedules with cron expressions.
  name: AlterLab Map Schedules API
  slug: alterlab-io-map-schedules-api
- baseURL: https://api.alterlab.io
  baseurl_source: declared
  description: Configure uptime and content-change monitors for URLs.
  name: AlterLab Monitors API
  slug: alterlab-io-monitors-api
- baseURL: https://api.alterlab.io
  baseurl_source: declared
  description: The News API from AlterLab, for news.
  name: AlterLab News API
  slug: alterlab-io-news-api
- baseURL: https://api.alterlab.io
  baseurl_source: declared
  description: In-app notification feed and read-state management.
  name: AlterLab Notifications API
  slug: alterlab-io-notifications-api
- baseURL: https://api.alterlab.io
  baseurl_source: declared
  description: OAuth2 provider callbacks and token exchange.
  name: AlterLab O Auth2 API
  slug: alterlab-io-oauth2-api
- baseURL: https://api.alterlab.io
  baseurl_source: declared
  description: The OAuth2 Connections API from AlterLab, for oauth2 connections.
  name: AlterLab OAuth2 Connections API
  slug: alterlab-io-oauth2-connections-api
- baseURL: https://api.alterlab.io
  baseurl_source: declared
  description: Team and organization management with role-based access.
  name: AlterLab Organizations API
  slug: alterlab-io-organizations-api
- baseURL: https://api.alterlab.io
  baseurl_source: declared
  description: The Page Inspect API from AlterLab, for page inspect.
  name: AlterLab Page Inspect API
  slug: alterlab-io-page-inspect-api
- baseURL: https://api.alterlab.io
  baseurl_source: declared
  description: The Platform Sub-Accounts API from AlterLab, for platform sub-accounts.
  name: AlterLab Platform Sub-Accounts API
  slug: alterlab-io-platform-sub-accounts-api
- baseURL: https://api.alterlab.io
  baseurl_source: declared
  description: The Pricing API from AlterLab, for pricing.
  name: AlterLab Pricing API
  slug: alterlab-io-pricing-api
- baseURL: https://api.alterlab.io
  baseurl_source: declared
  description: The Privacy API from AlterLab, for privacy.
  name: AlterLab Privacy API
  slug: alterlab-io-privacy-api
- baseURL: https://api.alterlab.io
  baseurl_source: declared
  description: The Product Defaults API from AlterLab, for product defaults.
  name: AlterLab Product Defaults API
  slug: alterlab-io-product-defaults-api
- baseURL: https://api.alterlab.io
  baseurl_source: declared
  description: The Product Presets API from AlterLab, for product presets.
  name: AlterLab Product Presets API
  slug: alterlab-io-product-presets-api
- baseURL: https://api.alterlab.io
  baseurl_source: declared
  description: Redeem promotional codes for bonus balance.
  name: AlterLab Promo Codes API
  slug: alterlab-io-promo-codes-api
- baseURL: https://api.alterlab.io
  baseurl_source: declared
  description: Bring-your-own-proxy configuration and proxy provider integrations.
  name: AlterLab Proxy Integrations API
  slug: alterlab-io-proxy-integrations-api
- baseURL: https://api.alterlab.io
  baseurl_source: declared
  description: The public API from AlterLab, for public.
  name: AlterLab Public API
  slug: alterlab-io-public-api
- baseURL: https://api.alterlab.io
  baseurl_source: declared
  description: The Public Pages API from AlterLab, for public pages.
  name: AlterLab Public Pages API
  slug: alterlab-io-public-pages-api
- baseURL: https://api.alterlab.io
  baseurl_source: declared
  description: The Quote Builder API from AlterLab, for quote builder.
  name: AlterLab Quote Builder API
  slug: alterlab-io-quote-builder-api
- baseURL: https://api.alterlab.io
  baseurl_source: declared
  description: The Referral API from AlterLab, for referral.
  name: AlterLab Referral API
  slug: alterlab-io-referral-api
- baseURL: https://api.alterlab.io
  baseurl_source: declared
  description: The Referrals API from AlterLab, for referrals.
  name: AlterLab Referrals API
  slug: alterlab-io-referrals-api
- baseURL: https://api.alterlab.io
  baseurl_source: declared
  description: The Report Leads API from AlterLab, for report leads.
  name: AlterLab Report Leads API
  slug: alterlab-io-report-leads-api
- baseURL: https://api.alterlab.io
  baseurl_source: declared
  description: The Research API from AlterLab, for research.
  name: AlterLab Research API
  slug: alterlab-io-research-api
- baseURL: https://api.alterlab.io
  baseurl_source: declared
  description: The Research Schedules API from AlterLab, for research schedules.
  name: AlterLab Research Schedules API
  slug: alterlab-io-research-schedules-api
- baseURL: https://api.alterlab.io
  baseurl_source: declared
  description: The Runs API from AlterLab, for runs.
  name: AlterLab Runs API
  slug: alterlab-io-runs-api
- baseURL: https://api.alterlab.io
  baseurl_source: declared
  description: The Sales Meetings API from AlterLab, for sales meetings.
  name: AlterLab Sales Meetings API
  slug: alterlab-io-sales-meetings-api
- baseURL: https://api.alterlab.io
  baseurl_source: declared
  description: Create recurring scrape schedules with cron expressions.
  name: AlterLab Schedules API
  slug: alterlab-io-schedules-api
- baseURL: https://api.alterlab.io
  baseurl_source: declared
  description: The Scrape Templates API from AlterLab, for scrape templates.
  name: AlterLab Scrape Templates API
  slug: alterlab-io-scrape-templates-api
- baseURL: https://api.alterlab.io
  baseurl_source: declared
  description: Legacy per-tier scraping endpoints (light, JS, PDF, OCR). Use Unified endpoint for new integrations.
  name: AlterLab Scraping (Legacy) API
  slug: alterlab-io-scraping-legacy-api
- baseURL: https://api.alterlab.io
  baseurl_source: declared
  description: Core scraping endpoint with intelligent tier escalation. Recommended for all new integrations.
  name: AlterLab Scraping (Unified) API
  slug: alterlab-io-scraping-unified-api
- baseURL: https://api.alterlab.io
  baseurl_source: declared
  description: The Screenshot API from AlterLab, for screenshot.
  name: AlterLab Screenshot API
  slug: alterlab-io-screenshot-api
- baseURL: https://api.alterlab.io
  baseurl_source: declared
  description: Web search with structured result extraction.
  name: AlterLab Search API
  slug: alterlab-io-search-api
- baseURL: https://api.alterlab.io
  baseurl_source: declared
  description: The Search Demo API from AlterLab, for search demo.
  name: AlterLab Search Demo API
  slug: alterlab-io-search-demo-api
- baseURL: https://api.alterlab.io
  baseurl_source: declared
  description: The Search Keyless API from AlterLab, for search keyless.
  name: AlterLab Search Keyless API
  slug: alterlab-io-search-keyless-api
- baseURL: https://api.alterlab.io
  baseurl_source: declared
  description: The Search Saved Queries API from AlterLab, for search saved queries.
  name: AlterLab Search Saved Queries API
  slug: alterlab-io-search-saved-queries-api
- baseURL: https://api.alterlab.io
  baseurl_source: declared
  description: The Search Schedules API from AlterLab, for search schedules.
  name: AlterLab Search Schedules API
  slug: alterlab-io-search-schedules-api
- baseURL: https://api.alterlab.io
  baseurl_source: declared
  description: The Secrets API from AlterLab, for secrets.
  name: AlterLab Secrets API
  slug: alterlab-io-secrets-api
- baseURL: https://api.alterlab.io
  baseurl_source: declared
  description: The SERP API from AlterLab, for serp.
  name: AlterLab SERP API
  slug: alterlab-io-serp-api
- baseURL: https://api.alterlab.io
  baseurl_source: declared
  description: Bring-your-own-session management for persistent browser contexts.
  name: AlterLab Session Integrations (BYOS) API
  slug: alterlab-io-session-integrations-byos-api
- baseURL: https://api.alterlab.io
  baseurl_source: declared
  description: Session data export and deletion (data-subject requests).
  name: AlterLab Session Privacy (GDPR) API
  slug: alterlab-io-session-privacy-gdpr-api
- baseURL: https://api.alterlab.io
  baseurl_source: declared
  description: The Source Attribution API from AlterLab, for source attribution.
  name: AlterLab Source Attribution API
  slug: alterlab-io-source-attribution-api
- baseURL: https://api.alterlab.io
  baseurl_source: declared
  description: Configure spending limits and budget alerts.
  name: AlterLab Spend Limits API
  slug: alterlab-io-spend-limits-api
- baseURL: https://api.alterlab.io
  baseurl_source: declared
  description: The SSO API from AlterLab, for sso.
  name: AlterLab SSO API
  slug: alterlab-io-sso-api
- baseURL: https://api.alterlab.io
  baseurl_source: declared
  description: Connect external storage providers (S3, GCS) for scrape output delivery.
  name: AlterLab Storage Integrations API
  slug: alterlab-io-storage-integrations-api
- baseURL: https://api.alterlab.io
  baseurl_source: declared
  description: The Storefronts API from AlterLab, for storefronts.
  name: AlterLab Storefronts API
  slug: alterlab-io-storefronts-api
- baseURL: https://api.alterlab.io
  baseurl_source: declared
  description: The Support API from AlterLab, for support.
  name: AlterLab Support API
  slug: alterlab-io-support-api
- baseURL: https://api.alterlab.io
  baseurl_source: declared
  description: The Support Attachments API from AlterLab, for support attachments.
  name: AlterLab Support Attachments API
  slug: alterlab-io-support-attachments-api
- baseURL: https://api.alterlab.io
  baseurl_source: declared
  description: The Template Marketplace API from AlterLab, for template marketplace.
  name: AlterLab Template Marketplace API
  slug: alterlab-io-template-marketplace-api
- baseURL: https://api.alterlab.io
  baseurl_source: declared
  description: The Tools API from AlterLab, for tools.
  name: AlterLab Tools API
  slug: alterlab-io-tools-api
- baseURL: https://api.alterlab.io
  baseurl_source: declared
  description: Balance, usage history, and consumption analytics.
  name: AlterLab Usage API
  slug: alterlab-io-usage-api
- baseURL: https://api.alterlab.io
  baseurl_source: declared
  description: User-configured webhook subscriptions for scrape and crawl events.
  name: AlterLab User Webhooks API
  slug: alterlab-io-user-webhooks-api
- baseURL: https://api.alterlab.io
  baseurl_source: declared
  description: The Volume Contact API from AlterLab, for volume contact.
  name: AlterLab Volume Contact API
  slug: alterlab-io-volume-contact-api
- baseURL: https://api.alterlab.io
  baseurl_source: declared
  description: Register webhook endpoints for event-driven notifications.
  name: AlterLab Webhooks API
  slug: alterlab-io-webhooks-api
- baseURL: https://api.alterlab.io
  baseurl_source: declared
  description: The Workflow Templates API from AlterLab, for workflow templates.
  name: AlterLab Workflow Templates API
  slug: alterlab-io-workflow-templates-api
- baseURL: https://api.alterlab.io
  baseurl_source: declared
  description: The Workflow Webhooks API from AlterLab, for workflow webhooks.
  name: AlterLab Workflow Webhooks API
  slug: alterlab-io-workflow-webhooks-api
- baseURL: https://api.alterlab.io
  baseurl_source: declared
  description: The Workflows API from AlterLab, for workflows.
  name: AlterLab Workflows API
  slug: alterlab-io-workflows-api
- baseURL: https://api.alterlab.io
  baseurl_source: declared
  description: The Workspaces API from AlterLab, for workspaces.
  name: AlterLab Workspaces API
  slug: alterlab-io-workspaces-api
artifact_total: 146
asyncapis:
- description: ''
  name: Alterlab Io Webhooks
  slug: alterlab-io-webhooks
common:
- group: other
  href: https://artifacts.apis.io/alterlab-io/capabilities/alterlab-io-capability-edges.yml
  title: AlterLab Business Capability Map
  type: CapabilityMap
  url: capabilities/alterlab-io-capability-edges.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.alterlab.io`\nand
- group: agent
  href: https://artifacts.apis.io/alterlab-io/agentic-access/alterlab-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/alterlab-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/alterlab-io/rate-limits/alterlab-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/alterlab-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/alterlab-io/plans/alterlab-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/alterlab-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/alterlab-io/rules/alterlab-io-rules.yml
  title: ''
  type: Spectral
  url: rules/alterlab-io-rules.yml
- group: design
  href: https://artifacts.apis.io/alterlab-io/json-ld/alterlab-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/alterlab-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/alterlab-io/vocabulary/alterlab-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/alterlab-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/alterlab-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/alterlab-io/asyncapi/alterlab-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/alterlab-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/alterlab-io/data-model/alterlab-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/alterlab-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/alterlab-io/cli/alterlab-io-cli.yml
  title: ''
  type: CLI
  url: cli/alterlab-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/alterlab-io/changelog/alterlab-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/alterlab-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/alterlab-io/conventions/alterlab-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/alterlab-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/alterlab-io/conventions/alterlab-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/alterlab-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/alterlab-io/sandbox/alterlab-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/alterlab-io-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/alterlab-io/scopes/alterlab-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/alterlab-io-scopes.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://alterlab.io/docs/reference/versioning
- group: design
  href: https://artifacts.apis.io/alterlab-io/lifecycle/alterlab-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/alterlab-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/alterlab-io/errors/alterlab-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/alterlab-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/alterlab-io/errors/alterlab-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/alterlab-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/alterlab-io/conformance/alterlab-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/alterlab-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/alterlab-io/llms/alterlab-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/alterlab-io-llms.txt
- group: other
  href: https://artifacts.apis.io/alterlab-io/a2a/alterlab-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/alterlab-io-a2a.yml
- group: build
  href: https://artifacts.apis.io/alterlab-io/mcp/alterlab-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/alterlab-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/alterlab-io/mcp/alterlab-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/alterlab-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/alterlab-io/well-known/alterlab-io-store-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/alterlab-io-store-security.txt
- group: auth
  href: https://artifacts.apis.io/alterlab-io/well-known/alterlab-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/alterlab-io-security.txt
- group: agent
  href: https://artifacts.apis.io/alterlab-io/well-known/alterlab-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/alterlab-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/alterlab-io/hosts/alterlab-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/alterlab-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/alterlab-io/integrations/alterlab-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/alterlab-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/alterlab-io/vendors/alterlab-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/alterlab-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/alterlab-io/packages/alterlab-io-packages.yml
  title: ''
  type: Packages
  url: packages/alterlab-io-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://alterlab.io/status
- group: auth
  title: ''
  type: Security
  url: https://alterlab.io/security/disclosure
- group: start
  title: ''
  type: Sandbox
  url: https://alterlab.io/playground
- group: build
  title: ''
  type: SDKs
  url: https://alterlab.io/sdks
- group: auth
  href: https://artifacts.apis.io/alterlab-io/authentication/alterlab-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/alterlab-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/alterlab-io/security/alterlab-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/alterlab-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/alterlab-io/security/alterlab-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/alterlab-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/alterlab-io/security/alterlab-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/alterlab-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://alterlab.io/
- group: docs
  title: ''
  type: Documentation
  url: https://alterlab.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://alterlab.io/docs/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://alterlab.io/docs/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://alterlab.io/pricing
- group: company
  title: ''
  type: Blog
  url: https://alterlab.io/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://alterlab.io/changelog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/RapierCraft
- group: start
  title: ''
  type: SignUp
  url: https://alterlab.io/signup
- group: start
  title: ''
  type: Login
  url: https://alterlab.io/signin
- group: commercial
  title: ''
  type: TermsOfService
  url: https://alterlab.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://alterlab.io/privacy
- group: operate
  title: ''
  type: Support
  url: https://alterlab.io/contact
- group: company
  title: ''
  type: Newsroom
  url: https://alterlab.io/press/hands
- group: other
  title: ''
  type: Subprocessors
  url: https://alterlab.io/subprocessors
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://alterlab.io/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://alterlab.io/privacy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://alterlab.io/trust
- group: other
  title: ''
  type: DataResidency
  url: https://alterlab.io/trust
- group: design
  title: ''
  type: AccessibilityConformance
  url: https://alterlab.io/accessibility
- group: operate
  title: ''
  type: SupportLifetime
  url: https://alterlab.io/docs/reference/versioning
created: '2026-12-24'
description: AlterLab, operated by RapierCraft Inc., is a pay-per-success web data API for developers and AI agents. Its REST API at api.alterlab.io scrapes any URL to clean markdown, text, HTML or JSON with automatic anti-bot handling and tier escalation, and adds web search, SERP results, site maps, crawling, batch jobs, LLM-based structured extraction, screenshots, scheduled scrapes, change monitors, alerts and webhooks, plus a data marketplace and agent features such as human-approved agent signup, trial keys and spend approvals. It ships official Python and Node.js SDKs, a CLI, a hosted remote MCP server, Agent Skills and an A2A agent card.
image: https://alterlab.io/api/og?type=landing&title=Web+Scraping+API+for+Developers+and+AI+Agents+%7C+AlterLab&subtitle=Turn+web+pages+into+structured+data+for+apps+and+AI+agents.
json_schemas:
- name: CrawlRequest
  property_count: 35
  slug: alterlab-io-crawl-request
- name: SearchRequest
  property_count: 52
  slug: alterlab-io-search-request
- name: SerpRequest
  property_count: 29
  slug: alterlab-io-serp-request
- name: SerpResponse
  property_count: 41
  slug: alterlab-io-serp-response
- name: UnifiedScrapeRequest
  property_count: 43
  slug: alterlab-io-unified-scrape-request
- name: UnifiedScrapeResponse
  property_count: 66
  slug: alterlab-io-unified-scrape-response
jsonld:
- class_count: 120
  name: Alterlab Io Context
  property_count: 421
  slug: alterlab-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.alterlab.io over streamable HTTP requiring OAuth; 76 tools listed.
  name: AlterLab MCP Server
  slug: alterlab
modified: '2026-12-24'
name: AlterLab
nav: Providers
network: true
overview: 'AlterLab publishes 7 API contracts, indexed on the [APIs.io](https://apis.io/) network as 118 APIs, including Account API, Account Linking API, Affiliates API, and 115 more. Tagged areas include Web Scraping, Data Extraction, Web Search, SERP, and Crawling.


  The AlterLab catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  AlterLab''s developer surface includes CLI, changelog, sandbox, authentication, documentation, API reference, getting-started guide, and 55 more developer resources.'
plans:
- name: AlterLab Plans Pricing
  plan_count: 10
  slug: alterlab-io-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 21
  name: AlterLab Rate Limits
  slug: alterlab-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 112
  extends:
  - spectral:oas
  name: AlterLab API Rules
  rule_count: 71
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 20
  slug: alterlab-io-rules
scopes:
- name: AlterLab Scopes
  scope_count: 8
  slug: alterlab-io-scopes
  summary_line: 8 scopes
score:
  band: exemplar
  composite: 85.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 8.68
      facet: regulatory
      mean: 15.1
      score: 73.0
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 74.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 85.83
  coverage:
    artifact_dirs: 32
    catalog_earned: 86.2
    catalog_earned_first_party: 24.0
    catalog_gap: 28.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 83.0
    developer_ergonomics: 86.0
    discoverability: 91.7
    operational_transparency: 85.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 117
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 73.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 33.3
security:
- kind: authentication
  name: AlterLab Authentication
  slug: alterlab-io-authentication
  summary_line: apiKey/http/oauth2 · 3 schemes
- kind: domain-security
  name: AlterLab Domain Security
  slug: alterlab-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: AlterLab Vulnerability Disclosure
  slug: alterlab-io-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: AlterLab Trust Center
  slug: alterlab-io-trust-center
  summary_line: trust center published
skill_count: 10
skills:
- name: alterlab-crawl
  slug: alterlab-io-crawl
  url: https://artifacts.apis.io/alterlab-io/skills/alterlab-io-crawl.md
- name: alterlab-extract
  slug: alterlab-io-extract
  url: https://artifacts.apis.io/alterlab-io/skills/alterlab-io-extract.md
- name: alterlab-hands
  slug: alterlab-io-hands
  url: https://artifacts.apis.io/alterlab-io/skills/alterlab-io-hands.md
- name: alterlab-knowledge
  slug: alterlab-io-knowledge
  url: https://artifacts.apis.io/alterlab-io/skills/alterlab-io-knowledge.md
- name: alterlab-monitor
  slug: alterlab-io-monitor
  url: https://artifacts.apis.io/alterlab-io/skills/alterlab-io-monitor.md
- name: alterlab-research
  slug: alterlab-io-research
  url: https://artifacts.apis.io/alterlab-io/skills/alterlab-io-research.md
- name: alterlab-scrape
  slug: alterlab-io-scrape
  url: https://artifacts.apis.io/alterlab-io/skills/alterlab-io-scrape.md
- name: alterlab-search
  slug: alterlab-io-search
  url: https://artifacts.apis.io/alterlab-io/skills/alterlab-io-search.md
- name: alterlab-serp
  slug: alterlab-io-serp
  url: https://artifacts.apis.io/alterlab-io/skills/alterlab-io-serp.md
- name: alterlab-store
  slug: alterlab-io-store
  url: https://artifacts.apis.io/alterlab-io/skills/alterlab-io-store.md
slug: alterlab-io
tags:
- Web Scraping
- Data Extraction
- Web Search
- SERP
- Crawling
- AI Agents
- MCP
- Data as a Service
- Company
website: https://alterlab.io/
---
