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
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: documented
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 54.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: ScrapingRabbit Agentic Access
  operation_count: 196
  slug: scrapingrabbit-com-agentic-access
  summary_line: 196 operations · 2 acting
api_count: 2
apis:
- baseURL: https://api.scrapingrabbit.com/v1
  baseurl_source: declared
  description: 'Account and onboarding endpoints of the ScrapingRabbit API: GET /account/credits returns the key''s remaining credit balance, and POST /signup with POST /signup/verify is a two-step email-code sign-up '
  name: ScrapingRabbit Account API
  slug: scrapingrabbit-com-account-api
- baseURL: https://api.scrapingrabbit.com/v1
  baseurl_source: declared
  description: Read-only GET endpoints (3 operations) that return JSON scraped from public Airbnb pages; the data comes from Airbnb, a third-party site, not ScrapingRabbit, and is served through api.scrapingrabbit.c
  name: ScrapingRabbit Airbnb API
  slug: scrapingrabbit-com-airbnb-api
- baseURL: https://api.scrapingrabbit.com/v1
  baseurl_source: declared
  description: Read-only GET endpoints (5 operations) that return JSON scraped from public Amazon pages; the data comes from Amazon, a third-party site, not ScrapingRabbit, and is served through api.scrapingrabbit.c
  name: ScrapingRabbit Amazon API
  slug: scrapingrabbit-com-amazon-api
- baseURL: https://api.scrapingrabbit.com/v1
  baseurl_source: declared
  description: Read-only GET endpoints (3 operations) that return JSON scraped from public Apple App Store pages; the data comes from Apple App Store, a third-party site, not ScrapingRabbit, and is served through ap
  name: ScrapingRabbit Apple App Store API
  slug: scrapingrabbit-com-apple-app-store-api
- baseURL: https://api.scrapingrabbit.com/v1
  baseurl_source: declared
  description: Read-only GET endpoints (4 operations) that return JSON scraped from public Apple Music pages; the data comes from Apple Music, a third-party site, not ScrapingRabbit, and is served through api.scrapi
  name: ScrapingRabbit Apple Music API
  slug: scrapingrabbit-com-apple-music-api
- baseURL: https://api.scrapingrabbit.com/v1
  baseurl_source: declared
  description: Read-only GET endpoints (2 operations) that return JSON scraped from public Auto Scout24 pages; the data comes from Auto Scout24, a third-party site, not ScrapingRabbit, and is served through api.scra
  name: ScrapingRabbit Auto Scout24 API
  slug: scrapingrabbit-com-autoscout24-api
- baseURL: https://api.scrapingrabbit.com/v1
  baseurl_source: declared
  description: Read-only GET endpoints (3 operations) that return JSON scraped from public Bluesky pages; the data comes from Bluesky, a third-party site, not ScrapingRabbit, and is served through api.scrapingrabbit
  name: ScrapingRabbit Bluesky API
  slug: scrapingrabbit-com-bluesky-api
- baseURL: https://api.scrapingrabbit.com/v1
  baseurl_source: declared
  description: Read-only GET endpoints (7 operations) that return JSON scraped from public Cosmos pages; the data comes from Cosmos, a third-party site, not ScrapingRabbit, and is served through api.scrapingrabbit.c
  name: ScrapingRabbit Cosmos API
  slug: scrapingrabbit-com-cosmos-api
- baseURL: https://api.scrapingrabbit.com/v1
  baseurl_source: declared
  description: Read-only GET endpoint (1 operation, GET /social-profiles/emails) that returns contact emails found on public creator social profiles as JSON, served through api.scrapingrabbit.com/v1 with an x-api-ke
  name: ScrapingRabbit Creator emails API
  slug: scrapingrabbit-com-creator-emails-api
- baseURL: https://api.scrapingrabbit.com/v1
  baseurl_source: declared
  description: Read-only GET endpoints (7 operations) that return JSON scraped from public Facebook pages; the data comes from Facebook, a third-party site, not ScrapingRabbit, and is served through api.scrapingrabb
  name: ScrapingRabbit Facebook API
  slug: scrapingrabbit-com-facebook-api
- baseURL: https://api.scrapingrabbit.com/v1
  baseurl_source: declared
  description: Read-only GET endpoints (1 operation) that return JSON scraped from public Forex Factory pages; the data comes from Forex Factory, a third-party site, not ScrapingRabbit, and is served through api.scr
  name: ScrapingRabbit Forex Factory API
  slug: scrapingrabbit-com-forex-factory-api
- baseURL: https://api.scrapingrabbit.com/v1
  baseurl_source: declared
  description: Read-only GET endpoints (3 operations) that return JSON scraped from public GitHub pages; the data comes from GitHub, a third-party site, not ScrapingRabbit, and is served through api.scrapingrabbit.c
  name: ScrapingRabbit GitHub API
  slug: scrapingrabbit-com-github-api
- baseURL: https://api.scrapingrabbit.com/v1
  baseurl_source: declared
  description: Read-only GET endpoints (22 operations) returning JSON scraped from public Google surfaces (Search, Maps places, reviews and photos, News, Trends, Autocomplete, Flights, Hotels); the data comes from G
  name: ScrapingRabbit Google API
  slug: scrapingrabbit-com-google-api
- baseURL: https://api.scrapingrabbit.com/v1
  baseurl_source: declared
  description: Read-only GET endpoints (2 operations) that return JSON scraped from public Home Depot pages; the data comes from Home Depot, a third-party site, not ScrapingRabbit, and is served through api.scraping
  name: ScrapingRabbit Home Depot API
  slug: scrapingrabbit-com-home-depot-api
- baseURL: https://api.scrapingrabbit.com/v1
  baseurl_source: declared
  description: Read-only GET endpoints (1 operation) that return JSON scraped from public Idealista pages; the data comes from Idealista, a third-party site, not ScrapingRabbit, and is served through api.scrapingrab
  name: ScrapingRabbit Idealista API
  slug: scrapingrabbit-com-idealista-api
- baseURL: https://api.scrapingrabbit.com/v1
  baseurl_source: declared
  description: Read-only GET endpoints (12 operations) that return JSON scraped from public Instagram pages; the data comes from Instagram, a third-party site, not ScrapingRabbit, and is served through api.scrapingr
  name: ScrapingRabbit Instagram API
  slug: scrapingrabbit-com-instagram-api
- baseURL: https://api.scrapingrabbit.com/v1
  baseurl_source: declared
  description: Read-only GET endpoints (1 operation) that return JSON scraped from public Investing.com pages; the data comes from Investing.com, a third-party site, not ScrapingRabbit, and is served through api.scr
  name: ScrapingRabbit Investing.com API
  slug: scrapingrabbit-com-investing-com-api
- baseURL: https://api.scrapingrabbit.com/v1
  baseurl_source: declared
  description: Read-only GET endpoints (1 operation) that return JSON scraped from public Kleinanzeigen pages; the data comes from Kleinanzeigen, a third-party site, not ScrapingRabbit, and is served through api.scr
  name: ScrapingRabbit Kleinanzeigen API
  slug: scrapingrabbit-com-kleinanzeigen-api
- baseURL: https://api.scrapingrabbit.com/v1
  baseurl_source: declared
  description: Read-only GET endpoints (3 operations) that return JSON scraped from public Kwai pages; the data comes from Kwai, a third-party site, not ScrapingRabbit, and is served through api.scrapingrabbit.com/v
  name: ScrapingRabbit Kwai API
  slug: scrapingrabbit-com-kwai-api
- baseURL: https://api.scrapingrabbit.com/v1
  baseurl_source: declared
  description: Read-only GET endpoint (1 operation, GET /linkinbio) that returns the links listed on a public link-in-bio page as JSON, served through api.scrapingrabbit.com/v1 with an x-api-key header.
  name: ScrapingRabbit Link in bio API
  slug: scrapingrabbit-com-link-in-bio-api
- baseURL: https://api.scrapingrabbit.com/v1
  baseurl_source: declared
  description: 'Read-only GET endpoints (2 operations) that return JSON scraped from public OLX pages; the data comes from OLX, a third-party site, not ScrapingRabbit, and is served through api.scrapingrabbit.com/v1 '
  name: ScrapingRabbit OLX API
  slug: scrapingrabbit-com-olx-api
- baseURL: https://api.scrapingrabbit.com/v1
  baseurl_source: declared
  description: Read-only GET endpoints (7 operations) that return JSON scraped from public Pinterest pages; the data comes from Pinterest, a third-party site, not ScrapingRabbit, and is served through api.scrapingra
  name: ScrapingRabbit Pinterest API
  slug: scrapingrabbit-com-pinterest-api
- baseURL: https://api.scrapingrabbit.com/v1
  baseurl_source: declared
  description: Read-only GET endpoints (4 operations) for scholarly paper search, paper details, researcher profiles and researcher search, returned as JSON scraped from public academic sources through api.scrapingr
  name: ScrapingRabbit Research papers API
  slug: scrapingrabbit-com-research-papers-api
- baseURL: https://api.scrapingrabbit.com/v1
  baseurl_source: declared
  description: Read-only GET endpoints (2 operations) that return JSON scraped from public Rumble pages; the data comes from Rumble, a third-party site, not ScrapingRabbit, and is served through api.scrapingrabbit.c
  name: ScrapingRabbit Rumble API
  slug: scrapingrabbit-com-rumble-api
- baseURL: https://api.scrapingrabbit.com/v1
  baseurl_source: declared
  description: 'Read-only GET endpoints (4 operations) for SEO and domain data: domain age, domain authority, website traffic estimates and email verification, returned as JSON through api.scrapingrabbit.com/v1 with '
  name: ScrapingRabbit SEO API
  slug: scrapingrabbit-com-seo-api
- baseURL: https://api.scrapingrabbit.com/v1
  baseurl_source: declared
  description: Read-only GET endpoints (2 operations) that return JSON scraped from public Shopify pages; the data comes from Shopify, a third-party site, not ScrapingRabbit, and is served through api.scrapingrabbit
  name: ScrapingRabbit Shopify API
  slug: scrapingrabbit-com-shopify-api
- baseURL: https://api.scrapingrabbit.com/v1
  baseurl_source: declared
  description: Read-only GET endpoints (2 operations) that return JSON scraped from public Similar Web pages; the data comes from Similar Web, a third-party site, not ScrapingRabbit, and is served through api.scrapi
  name: ScrapingRabbit Similar Web API
  slug: scrapingrabbit-com-similarweb-api
- baseURL: https://api.scrapingrabbit.com/v1
  baseurl_source: declared
  description: Read-only GET endpoints (3 operations) that return JSON scraped from public Snapchat pages; the data comes from Snapchat, a third-party site, not ScrapingRabbit, and is served through api.scrapingrabb
  name: ScrapingRabbit Snapchat API
  slug: scrapingrabbit-com-snapchat-api
- baseURL: https://api.scrapingrabbit.com/v1
  baseurl_source: declared
  description: Read-only GET endpoints (3 operations) that return JSON scraped from public Sound Cloud pages; the data comes from Sound Cloud, a third-party site, not ScrapingRabbit, and is served through api.scrapi
  name: ScrapingRabbit Sound Cloud API
  slug: scrapingrabbit-com-soundcloud-api
- baseURL: https://api.scrapingrabbit.com/v1
  baseurl_source: declared
  description: Read-only GET endpoints (7 operations) that return JSON scraped from public Spotify pages; the data comes from Spotify, a third-party site, not ScrapingRabbit, and is served through api.scrapingrabbit
  name: ScrapingRabbit Spotify API
  slug: scrapingrabbit-com-spotify-api
- baseURL: https://api.scrapingrabbit.com/v1
  baseurl_source: declared
  description: Read-only GET endpoints (3 operations) that return JSON scraped from public Telegram pages; the data comes from Telegram, a third-party site, not ScrapingRabbit, and is served through api.scrapingrabb
  name: ScrapingRabbit Telegram API
  slug: scrapingrabbit-com-telegram-api
- baseURL: https://api.scrapingrabbit.com/v1
  baseurl_source: declared
  description: Read-only GET endpoints (4 operations) that return JSON scraped from public Threads pages; the data comes from Threads, a third-party site, not ScrapingRabbit, and is served through api.scrapingrabbit
  name: ScrapingRabbit Threads API
  slug: scrapingrabbit-com-threads-api
- baseURL: https://api.scrapingrabbit.com/v1
  baseurl_source: declared
  description: Read-only GET endpoints (16 operations) that return JSON scraped from public Tik Tok pages; the data comes from Tik Tok, a third-party site, not ScrapingRabbit, and is served through api.scrapingrabbi
  name: ScrapingRabbit Tik Tok API
  slug: scrapingrabbit-com-tiktok-api
- baseURL: https://api.scrapingrabbit.com/v1
  baseurl_source: declared
  description: Read-only GET endpoints (4 operations) that return JSON scraped from public Twitch pages; the data comes from Twitch, a third-party site, not ScrapingRabbit, and is served through api.scrapingrabbit.c
  name: ScrapingRabbit Twitch API
  slug: scrapingrabbit-com-twitch-api
- baseURL: https://api.scrapingrabbit.com/v1
  baseurl_source: declared
  description: Read-only GET endpoints (3 operations) that return JSON scraped from public Vinted pages; the data comes from Vinted, a third-party site, not ScrapingRabbit, and is served through api.scrapingrabbit.c
  name: ScrapingRabbit Vinted API
  slug: scrapingrabbit-com-vinted-api
- baseURL: https://api.scrapingrabbit.com/v1
  baseurl_source: declared
  description: Read-only GET endpoints (4 operations) that return JSON scraped from public Walmart pages; the data comes from Walmart, a third-party site, not ScrapingRabbit, and is served through api.scrapingrabbit
  name: ScrapingRabbit Walmart API
  slug: scrapingrabbit-com-walmart-api
- baseURL: https://api.scrapingrabbit.com/v1
  baseurl_source: declared
  description: Read-only GET endpoints (4 operations) that return JSON scraped from public Weibo pages; the data comes from Weibo, a third-party site, not ScrapingRabbit, and is served through api.scrapingrabbit.com
  name: ScrapingRabbit Weibo API
  slug: scrapingrabbit-com-weibo-api
- baseURL: https://api.scrapingrabbit.com/v1
  baseurl_source: declared
  description: Read-only GET endpoints (4 operations) that return JSON scraped from public X (Twitter) pages; the data comes from X (Twitter), a third-party site, not ScrapingRabbit, and is served through api.scrapi
  name: ScrapingRabbit X (Twitter) API
  slug: scrapingrabbit-com-x-twitter-api
- baseURL: https://api.scrapingrabbit.com/v1
  baseurl_source: declared
  description: Read-only GET endpoints (3 operations) that return JSON scraped from public Yahoo Finance pages; the data comes from Yahoo Finance, a third-party site, not ScrapingRabbit, and is served through api.sc
  name: ScrapingRabbit Yahoo Finance API
  slug: scrapingrabbit-com-yahoo-finance-api
- baseURL: https://api.scrapingrabbit.com/v1
  baseurl_source: declared
  description: Read-only GET endpoints (3 operations) that return JSON scraped from public Yelp pages; the data comes from Yelp, a third-party site, not ScrapingRabbit, and is served through api.scrapingrabbit.com/v
  name: ScrapingRabbit Yelp API
  slug: scrapingrabbit-com-yelp-api
- baseURL: https://api.scrapingrabbit.com/v1
  baseurl_source: declared
  description: Read-only GET endpoints (21 operations) that return JSON scraped from public YouTube pages; the data comes from YouTube, a third-party site, not ScrapingRabbit, and is served through api.scrapingrabbi
  name: ScrapingRabbit YouTube API
  slug: scrapingrabbit-com-youtube-api
- baseURL: https://api.scrapingrabbit.com/v1
  baseurl_source: declared
  description: The Linked In API from ScrapingRabbit, for linked in.
  name: ScrapingRabbit Linked In API
  slug: scrapingrabbit-com-linked-in-api
artifact_total: 57
asyncapis:
- description: ''
  name: Scrapingrabbit Com Webhooks
  slug: scrapingrabbit-com-webhooks
common:
- group: start
  href: https://artifacts.apis.io/scrapingrabbit-com/sandbox/scrapingrabbit-com-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/scrapingrabbit-com-sandbox.yml
- group: start
  title: ''
  type: Sandbox
  url: https://scrapingrabbit.com/dashboard/playground
- group: start
  title: ''
  type: DeveloperPortal
  url: https://scrapingrabbit.com/free-tools/developer
- group: auth
  href: https://artifacts.apis.io/scrapingrabbit-com/security/scrapingrabbit-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/scrapingrabbit-com-vulnerability-disclosure.yml
- group: other
  href: https://artifacts.apis.io/scrapingrabbit-com/overlays/scrapingrabbit-com-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/scrapingrabbit-com-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/scrapingrabbit-com/well-known/scrapingrabbit-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/scrapingrabbit-com-well-known.yml
- group: build
  href: https://artifacts.apis.io/scrapingrabbit-com/integrations/scrapingrabbit-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/scrapingrabbit-com-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/scrapingrabbit-com/agentic-access/scrapingrabbit-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/scrapingrabbit-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/scrapingrabbit-com/rate-limits/scrapingrabbit-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/scrapingrabbit-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/scrapingrabbit-com/plans/scrapingrabbit-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/scrapingrabbit-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/scrapingrabbit-com/rules/scrapingrabbit-com-rules.yml
  title: ''
  type: Spectral
  url: rules/scrapingrabbit-com-rules.yml
- group: design
  href: https://artifacts.apis.io/scrapingrabbit-com/json-ld/scrapingrabbit-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/scrapingrabbit-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/scrapingrabbit-com/vocabulary/scrapingrabbit-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/scrapingrabbit-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/scrapingrabbit-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/scrapingrabbit-com/asyncapi/scrapingrabbit-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/scrapingrabbit-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/scrapingrabbit-com/data-model/scrapingrabbit-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/scrapingrabbit-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/scrapingrabbit-com/cli/scrapingrabbit-com-cli.yml
  title: ''
  type: CLI
  url: cli/scrapingrabbit-com-cli.yml
- group: operate
  href: https://artifacts.apis.io/scrapingrabbit-com/changelog/scrapingrabbit-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/scrapingrabbit-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/scrapingrabbit-com/conventions/scrapingrabbit-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/scrapingrabbit-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/scrapingrabbit-com/lifecycle/scrapingrabbit-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/scrapingrabbit-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/scrapingrabbit-com/errors/scrapingrabbit-com-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/scrapingrabbit-com-error-codes.yml
- group: design
  href: https://artifacts.apis.io/scrapingrabbit-com/errors/scrapingrabbit-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/scrapingrabbit-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/scrapingrabbit-com/conformance/scrapingrabbit-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/scrapingrabbit-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/scrapingrabbit-com/llms/scrapingrabbit-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/scrapingrabbit-com-llms.txt
- group: build
  href: https://artifacts.apis.io/scrapingrabbit-com/mcp/scrapingrabbit-com-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/scrapingrabbit-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/scrapingrabbit-com/mcp/scrapingrabbit-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/scrapingrabbit-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/scrapingrabbit-com/hosts/scrapingrabbit-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/scrapingrabbit-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/scrapingrabbit-com/packages/scrapingrabbit-com-packages.yml
  title: ''
  type: SDKs
  url: packages/scrapingrabbit-com-packages.yml
- group: build
  href: https://artifacts.apis.io/scrapingrabbit-com/packages/scrapingrabbit-com-packages.yml
  title: ''
  type: Packages
  url: packages/scrapingrabbit-com-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://scrapingrabbit.com/status
- group: auth
  title: ''
  type: Security
  url: https://scrapingrabbit.com/legal/security
- group: company
  title: ''
  type: Website
  url: https://scrapingrabbit.com
- group: docs
  title: ''
  type: Documentation
  url: https://scrapingrabbit.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://scrapingrabbit.com/apis
- group: commercial
  title: ''
  type: Pricing
  url: https://scrapingrabbit.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://scrapingrabbit.com/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://scrapingrabbit.com/changelog
- group: start
  title: ''
  type: Login
  url: https://scrapingrabbit.com/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/scrapingrabbit
- group: commercial
  title: ''
  type: TermsOfService
  url: https://scrapingrabbit.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://scrapingrabbit.com/legal/privacy
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/scrapingrabbit/scrapingrabbit-mcp
- group: auth
  href: https://artifacts.apis.io/scrapingrabbit-com/authentication/scrapingrabbit-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/scrapingrabbit-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/scrapingrabbit-com/security/scrapingrabbit-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scrapingrabbit-com-domain-security.yml
- group: design
  title: ''
  type: Webhooks
  url: https://scrapingrabbit.com/docs#webhooks
- group: start
  title: ''
  type: GettingStarted
  url: https://scrapingrabbit.com/docs#quick-start
- group: operate
  title: ''
  type: Support
  url: https://scrapingrabbit.com/support
- group: build
  title: ''
  type: Integrations
  url: https://scrapingrabbit.com/integrations
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://scrapingrabbit.com/legal/privacy
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/scrapingrabbit/scrapingrabbit-python
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/scrapingrabbit/scrapingrabbit-node
- group: other
  title: ''
  type: APICatalog
  url: https://scrapingrabbit.com/.well-known/api-catalog
created: '2026-12-18'
description: 'ScrapingRabbit is a read-only web scraping API: ready-made GET endpoints that return normalised JSON for public data from third-party sites, including YouTube, TikTok, Instagram, Facebook, LinkedIn, X, Threads, Amazon, Walmart, Yelp, Google Search, Maps and News, app stores, marketplaces and SEO data. The data is scraped from those other services, not ScrapingRabbit''s own; its value is one interface, one API key (x-api-key header) and one credit-based billing model across many sources. It accepts no writes: the only POST calls are a two-step sign-up that lets a script or agent obtain a key by email code. It publishes an OpenAPI file, an RFC 9727 API catalog, llms.txt, Python and Node.js SDKs, agent skills, and an MIT-licensed stdio MCP server and CLI.'
image: https://scrapingrabbit.com/opengraph-image?eb933f7e4c17914d
json_schemas:
- name: Envelope
  property_count: 4
  slug: scrapingrabbit-com-envelope
jsonld:
- class_count: 3
  name: Scrapingrabbit Com Context
  property_count: 12
  slug: scrapingrabbit-com-context
layout: provider
mcp_servers:
- description: MCP server requiring an API key; 194 tools listed.
  name: ScrapingRabbit MCP server
  slug: scrapingrabbit-mcp-server
modified: '2026-12-24'
name: ScrapingRabbit
nav: Providers
network: true
overview: 'ScrapingRabbit publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 42 APIs, including Account API, Airbnb API, Amazon API, and 39 more. Tagged areas include Web Scraping, Data Extraction, Social Media, E-Commerce, and SEO.


  The ScrapingRabbit catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  ScrapingRabbit''s developer surface includes sandbox, CLI, changelog, documentation, API reference, pricing, engineering blog, and 45 more developer resources.'
plans:
- name: ScrapingRabbit Plans Pricing
  plan_count: 7
  slug: scrapingrabbit-com-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 4
  name: ScrapingRabbit Rate Limits
  slug: scrapingrabbit-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 114
  extends:
  - spectral:oas
  name: ScrapingRabbit API Rules
  rule_count: 73
  severity_counts:
    error: 63
    hint: 0
    info: 1
    warn: 9
  slug: scrapingrabbit-com-rules
score:
  band: exemplar
  composite: 72.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.93
      facet: regulatory
      mean: 15.1
      score: 34.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 70.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 72.34
  coverage:
    artifact_dirs: 30
    catalog_earned: 80.2
    catalog_earned_first_party: 24.0
    catalog_gap: 34.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 6.3
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 78.2
    developer_ergonomics: 86.0
    discoverability: 81.7
    operational_transparency: 78.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 66.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 42
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: ScrapingRabbit Authentication
  slug: scrapingrabbit-com-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: ScrapingRabbit Domain Security
  slug: scrapingrabbit-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: ScrapingRabbit Vulnerability Disclosure
  slug: scrapingrabbit-com-vulnerability-disclosure
  summary_line: contact published
skill_count: 4
skills:
- name: scrapingrabbit
  slug: scrapingrabbit-com-provider-scrapingrabbit
  url: https://artifacts.apis.io/scrapingrabbit-com/skills/scrapingrabbit-com-provider-scrapingrabbit.md
- name: web-data
  slug: scrapingrabbit-com-provider-web-data
  url: https://artifacts.apis.io/scrapingrabbit-com/skills/scrapingrabbit-com-provider-web-data.md
- name: seo-domain-check
  slug: scrapingrabbit-com-seo-domain-check
  url: https://artifacts.apis.io/scrapingrabbit-com/skills/scrapingrabbit-com-seo-domain-check.md
- name: youtube-video-research
  slug: scrapingrabbit-com-youtube-transcript
  url: https://artifacts.apis.io/scrapingrabbit-com/skills/scrapingrabbit-com-youtube-transcript.md
slug: scrapingrabbit-com
tags:
- Web Scraping
- Data Extraction
- Social Media
- E-Commerce
- SEO
- Search
- MCP
- Company
website: https://scrapingrabbit.com
---
