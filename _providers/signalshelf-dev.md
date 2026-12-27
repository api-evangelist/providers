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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 57.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 32
  human_in_the_loop: 2
  name: SignalShelf Agentic Access
  operation_count: 683
  slug: signalshelf-dev-agentic-access
  summary_line: 683 operations · 32 acting · 2 human-in-the-loop
api_count: 2
apis:
- description: Hosted, stateless Streamable HTTP MCP server at signalshelf.dev/mcp with focused connectors for Google, local leads, creators, reviews, ads, mentions and social data, plus the Uptik growth-teammate co
  name: SignalShelf MCP Server
  slug: signalshelf-mcp-server
- baseURL: https://signalshelf.dev
  baseurl_source: declared
  description: The Account API from SignalShelf, for account.
  name: SignalShelf Account API
  slug: signalshelf-dev-account-api
- baseURL: https://signalshelf.dev
  baseurl_source: declared
  description: The Ads API from SignalShelf, for ads.
  name: SignalShelf Ads API
  slug: signalshelf-dev-ads-api
- baseURL: https://signalshelf.dev
  baseurl_source: declared
  description: The Amazon API from SignalShelf, for amazon.
  name: SignalShelf Amazon API
  slug: signalshelf-dev-amazon-api
- baseURL: https://signalshelf.dev
  baseurl_source: declared
  description: The Amazon Products API from SignalShelf, for amazon products.
  name: SignalShelf Amazon Products API
  slug: signalshelf-dev-amazon-products-api
- baseURL: https://signalshelf.dev
  baseurl_source: declared
  description: The Amazon Reviews API from SignalShelf, for amazon reviews.
  name: SignalShelf Amazon Reviews API
  slug: signalshelf-dev-amazon-reviews-api
- baseURL: https://signalshelf.dev
  baseurl_source: declared
  description: The App Store API from SignalShelf, for app store.
  name: SignalShelf App Store API
  slug: signalshelf-dev-app-store-api
- baseURL: https://signalshelf.dev
  baseurl_source: declared
  description: The Apple Music API from SignalShelf, for apple music.
  name: SignalShelf Apple Music API
  slug: signalshelf-dev-apple-music-api
- baseURL: https://signalshelf.dev
  baseurl_source: declared
  description: The Appstore Reviews API from SignalShelf, for appstore reviews.
  name: SignalShelf Appstore Reviews API
  slug: signalshelf-dev-appstore-reviews-api
- baseURL: https://signalshelf.dev
  baseurl_source: declared
  description: The Auth API from SignalShelf, for auth.
  name: SignalShelf Auth API
  slug: signalshelf-dev-auth-api
- baseURL: https://signalshelf.dev
  baseurl_source: declared
  description: The Batch API from SignalShelf, for batch.
  name: SignalShelf Batch API
  slug: signalshelf-dev-batch-api
- baseURL: https://signalshelf.dev
  baseurl_source: declared
  description: The Bluesky API from SignalShelf, for bluesky.
  name: SignalShelf Bluesky API
  slug: signalshelf-dev-bluesky-api
- baseURL: https://signalshelf.dev
  baseurl_source: declared
  description: The Capabilities API from SignalShelf, for capabilities.
  name: SignalShelf Capabilities API
  slug: signalshelf-dev-capabilities-api
- baseURL: https://signalshelf.dev
  baseurl_source: declared
  description: The Cosmos API from SignalShelf, for cosmos.
  name: SignalShelf Cosmos API
  slug: signalshelf-dev-cosmos-api
- baseURL: https://signalshelf.dev
  baseurl_source: declared
  description: The Coverage API from SignalShelf, for coverage.
  name: SignalShelf Coverage API
  slug: signalshelf-dev-coverage-api
- baseURL: https://signalshelf.dev
  baseurl_source: declared
  description: The Creators API from SignalShelf, for creators.
  name: SignalShelf Creators API
  slug: signalshelf-dev-creators-api
- baseURL: https://signalshelf.dev
  baseurl_source: declared
  description: The Credit Balance API from SignalShelf, for credit balance.
  name: SignalShelf Credit Balance API
  slug: signalshelf-dev-credit-balance-api
- baseURL: https://signalshelf.dev
  baseurl_source: declared
  description: The Demo API from SignalShelf, for demo.
  name: SignalShelf Demo API
  slug: signalshelf-dev-demo-api
- baseURL: https://signalshelf.dev
  baseurl_source: declared
  description: The Export.csv API from SignalShelf, for export.csv.
  name: SignalShelf Export.csv API
  slug: signalshelf-dev-export-csv-api
- baseURL: https://signalshelf.dev
  baseurl_source: declared
  description: The Facebook Ad Library API from SignalShelf, for facebook ad library.
  name: SignalShelf Facebook Ad Library API
  slug: signalshelf-dev-facebook-ad-library-api
- baseURL: https://signalshelf.dev
  baseurl_source: declared
  description: The Facebook API from SignalShelf, for facebook.
  name: SignalShelf Facebook API
  slug: signalshelf-dev-facebook-api
- baseURL: https://signalshelf.dev
  baseurl_source: declared
  description: The Find Social Profiles API from SignalShelf, for find social profiles.
  name: SignalShelf Find Social Profiles API
  slug: signalshelf-dev-find-social-profiles-api
- baseURL: https://signalshelf.dev
  baseurl_source: declared
  description: The Findings API from SignalShelf, for findings.
  name: SignalShelf Findings API
  slug: signalshelf-dev-findings-api
- baseURL: https://signalshelf.dev
  baseurl_source: declared
  description: The Github API from SignalShelf, for github.
  name: SignalShelf GitHub API
  slug: signalshelf-dev-github-api
- baseURL: https://signalshelf.dev
  baseurl_source: declared
  description: The Google API from SignalShelf, for google.
  name: SignalShelf Google API
  slug: signalshelf-dev-google-api
- baseURL: https://signalshelf.dev
  baseurl_source: declared
  description: The Google Maps API from SignalShelf, for google maps.
  name: SignalShelf Google Maps API
  slug: signalshelf-dev-google-maps-api
- baseURL: https://signalshelf.dev
  baseurl_source: declared
  description: The Google Maps Photos API from SignalShelf, for google maps photos.
  name: SignalShelf Google Maps Photos API
  slug: signalshelf-dev-google-maps-photos-api
- baseURL: https://signalshelf.dev
  baseurl_source: declared
  description: The Google Maps Reviews API from SignalShelf, for google maps reviews.
  name: SignalShelf Google Maps Reviews API
  slug: signalshelf-dev-google-maps-reviews-api
- baseURL: https://signalshelf.dev
  baseurl_source: declared
  description: The Google Maps Search API from SignalShelf, for google maps search.
  name: SignalShelf Google Maps Search API
  slug: signalshelf-dev-google-maps-search-api
- baseURL: https://signalshelf.dev
  baseurl_source: declared
  description: The Google Play API from SignalShelf, for google play.
  name: SignalShelf Google Play API
  slug: signalshelf-dev-google-play-api
- baseURL: https://signalshelf.dev
  baseurl_source: declared
  description: The Google Play Reviews API from SignalShelf, for google play reviews.
  name: SignalShelf Google Play Reviews API
  slug: signalshelf-dev-google-play-reviews-api
- baseURL: https://signalshelf.dev
  baseurl_source: declared
  description: The Google Search API from SignalShelf, for google search.
  name: SignalShelf Google Search API
  slug: signalshelf-dev-google-search-api
- baseURL: https://signalshelf.dev
  baseurl_source: declared
  description: The Google Search News API from SignalShelf, for google search news.
  name: SignalShelf Google Search News API
  slug: signalshelf-dev-google-search-news-api
- baseURL: https://signalshelf.dev
  baseurl_source: declared
  description: The Google Search V3 API from SignalShelf, for google search v3.
  name: SignalShelf Google Search V3 API
  slug: signalshelf-dev-google-search-v3-api
- baseURL: https://signalshelf.dev
  baseurl_source: declared
  description: The Health API from SignalShelf, for health.
  name: SignalShelf Health API
  slug: signalshelf-dev-health-api
- baseURL: https://signalshelf.dev
  baseurl_source: declared
  description: The Instagram API from SignalShelf, for instagram.
  name: SignalShelf Instagram API
  slug: signalshelf-dev-instagram-api
- baseURL: https://signalshelf.dev
  baseurl_source: declared
  description: The Integrations API from SignalShelf, for integrations.
  name: SignalShelf Integrations API
  slug: signalshelf-dev-integrations-api
- baseURL: https://signalshelf.dev
  baseurl_source: declared
  description: The Jobs API from SignalShelf, for jobs.
  name: SignalShelf Jobs API
  slug: signalshelf-dev-jobs-api
- baseURL: https://signalshelf.dev
  baseurl_source: declared
  description: The Keys API from SignalShelf, for keys.
  name: SignalShelf Keys API
  slug: signalshelf-dev-keys-api
- baseURL: https://signalshelf.dev
  baseurl_source: declared
  description: The Kick API from SignalShelf, for kick.
  name: SignalShelf Kick API
  slug: signalshelf-dev-kick-api
- baseURL: https://signalshelf.dev
  baseurl_source: declared
  description: The Komi API from SignalShelf, for komi.
  name: SignalShelf Komi API
  slug: signalshelf-dev-komi-api
- baseURL: https://signalshelf.dev
  baseurl_source: declared
  description: The Kwai API from SignalShelf, for kwai.
  name: SignalShelf Kwai API
  slug: signalshelf-dev-kwai-api
- baseURL: https://signalshelf.dev
  baseurl_source: declared
  description: The Leads API from SignalShelf, for leads.
  name: SignalShelf Leads API
  slug: signalshelf-dev-leads-api
- baseURL: https://signalshelf.dev
  baseurl_source: declared
  description: The Linkbio API from SignalShelf, for linkbio.
  name: SignalShelf Linkbio API
  slug: signalshelf-dev-linkbio-api
- baseURL: https://signalshelf.dev
  baseurl_source: declared
  description: The Linkme API from SignalShelf, for linkme.
  name: SignalShelf Linkme API
  slug: signalshelf-dev-linkme-api
- baseURL: https://signalshelf.dev
  baseurl_source: declared
  description: The Linktree API from SignalShelf, for linktree.
  name: SignalShelf Linktree API
  slug: signalshelf-dev-linktree-api
- baseURL: https://signalshelf.dev
  baseurl_source: declared
  description: The Maps API from SignalShelf, for maps.
  name: SignalShelf Maps API
  slug: signalshelf-dev-maps-api
- baseURL: https://signalshelf.dev
  baseurl_source: declared
  description: The Mcp API from SignalShelf, for mcp.
  name: SignalShelf MCP API
  slug: signalshelf-dev-mcp-api
- baseURL: https://signalshelf.dev
  baseurl_source: declared
  description: The Me API from SignalShelf, for me.
  name: SignalShelf Me API
  slug: signalshelf-dev-me-api
- baseURL: https://signalshelf.dev
  baseurl_source: declared
  description: The Mentions API from SignalShelf, for mentions.
  name: SignalShelf Mentions API
  slug: signalshelf-dev-mentions-api
- baseURL: https://signalshelf.dev
  baseurl_source: declared
  description: The Openapi.json API from SignalShelf, for openapi.json.
  name: SignalShelf Openapi.json API
  slug: signalshelf-dev-openapi-json-api
- baseURL: https://signalshelf.dev
  baseurl_source: declared
  description: The Pillar API from SignalShelf, for pillar.
  name: SignalShelf Pillar API
  slug: signalshelf-dev-pillar-api
- baseURL: https://signalshelf.dev
  baseurl_source: declared
  description: The Pinterest API from SignalShelf, for pinterest.
  name: SignalShelf Pinterest API
  slug: signalshelf-dev-pinterest-api
- baseURL: https://signalshelf.dev
  baseurl_source: declared
  description: The Plans API from SignalShelf, for plans.
  name: SignalShelf Plans API
  slug: signalshelf-dev-plans-api
- baseURL: https://signalshelf.dev
  baseurl_source: declared
  description: The Posts API from SignalShelf, for posts.
  name: SignalShelf Posts API
  slug: signalshelf-dev-posts-api
- baseURL: https://signalshelf.dev
  baseurl_source: declared
  description: The Profiles API from SignalShelf, for profiles.
  name: SignalShelf Profiles API
  slug: signalshelf-dev-profiles-api
- baseURL: https://signalshelf.dev
  baseurl_source: declared
  description: The Reddit API from SignalShelf, for reddit.
  name: SignalShelf Reddit API
  slug: signalshelf-dev-reddit-api
- baseURL: https://signalshelf.dev
  baseurl_source: declared
  description: The Reviews API from SignalShelf, for reviews.
  name: SignalShelf Reviews API
  slug: signalshelf-dev-reviews-api
- baseURL: https://signalshelf.dev
  baseurl_source: declared
  description: The Rumble API from SignalShelf, for rumble.
  name: SignalShelf Rumble API
  slug: signalshelf-dev-rumble-api
- baseURL: https://signalshelf.dev
  baseurl_source: declared
  description: The Saved API from SignalShelf, for saved.
  name: SignalShelf Saved API
  slug: signalshelf-dev-saved-api
- baseURL: https://signalshelf.dev
  baseurl_source: declared
  description: The Scrape Creators API from SignalShelf, for scrape creators.
  name: SignalShelf Scrape Creators API
  slug: signalshelf-dev-scrape-creators-api
- baseURL: https://signalshelf.dev
  baseurl_source: declared
  description: The Snapchat API from SignalShelf, for snapchat.
  name: SignalShelf Snapchat API
  slug: signalshelf-dev-snapchat-api
- baseURL: https://signalshelf.dev
  baseurl_source: declared
  description: The Soundcloud API from SignalShelf, for soundcloud.
  name: SignalShelf Soundcloud API
  slug: signalshelf-dev-soundcloud-api
- baseURL: https://signalshelf.dev
  baseurl_source: declared
  description: The Spotify API from SignalShelf, for spotify.
  name: SignalShelf Spotify API
  slug: signalshelf-dev-spotify-api
- baseURL: https://signalshelf.dev
  baseurl_source: declared
  description: The Team Invitations API from SignalShelf, for team invitations.
  name: SignalShelf Team Invitations API
  slug: signalshelf-dev-team-invitations-api
- baseURL: https://signalshelf.dev
  baseurl_source: declared
  description: The Teams API from SignalShelf, for teams.
  name: SignalShelf Teams API
  slug: signalshelf-dev-teams-api
- baseURL: https://signalshelf.dev
  baseurl_source: declared
  description: The Telegram API from SignalShelf, for telegram.
  name: SignalShelf Telegram API
  slug: signalshelf-dev-telegram-api
- baseURL: https://signalshelf.dev
  baseurl_source: declared
  description: The Threads API from SignalShelf, for threads.
  name: SignalShelf Threads API
  slug: signalshelf-dev-threads-api
- baseURL: https://signalshelf.dev
  baseurl_source: declared
  description: The TikTok Ad Library API from SignalShelf, for tiktok ad library.
  name: SignalShelf TikTok Ad Library API
  slug: signalshelf-dev-tiktok-ad-library-api
- baseURL: https://signalshelf.dev
  baseurl_source: declared
  description: The Tiktok API from SignalShelf, for tiktok.
  name: SignalShelf Tiktok API
  slug: signalshelf-dev-tiktok-api
- baseURL: https://signalshelf.dev
  baseurl_source: declared
  description: The Tiktok Shop API from SignalShelf, for tiktok shop.
  name: SignalShelf Tiktok Shop API
  slug: signalshelf-dev-tiktok-shop-api
- baseURL: https://signalshelf.dev
  baseurl_source: declared
  description: The Tripadvisor API from SignalShelf, for tripadvisor.
  name: SignalShelf Tripadvisor API
  slug: signalshelf-dev-tripadvisor-api
- baseURL: https://signalshelf.dev
  baseurl_source: declared
  description: The Tripadvisor Reviews API from SignalShelf, for tripadvisor reviews.
  name: SignalShelf Tripadvisor Reviews API
  slug: signalshelf-dev-tripadvisor-reviews-api
- baseURL: https://signalshelf.dev
  baseurl_source: declared
  description: The Trustpilot API from SignalShelf, for trustpilot.
  name: SignalShelf Trustpilot API
  slug: signalshelf-dev-trustpilot-api
- baseURL: https://signalshelf.dev
  baseurl_source: declared
  description: The Trustpilot Reviews API from SignalShelf, for trustpilot reviews.
  name: SignalShelf Trustpilot Reviews API
  slug: signalshelf-dev-trustpilot-reviews-api
- baseURL: https://signalshelf.dev
  baseurl_source: declared
  description: The Truthsocial API from SignalShelf, for truthsocial.
  name: SignalShelf Truthsocial API
  slug: signalshelf-dev-truthsocial-api
- baseURL: https://signalshelf.dev
  baseurl_source: declared
  description: The Twitch API from SignalShelf, for twitch.
  name: SignalShelf Twitch API
  slug: signalshelf-dev-twitch-api
- baseURL: https://signalshelf.dev
  baseurl_source: declared
  description: The Twitter API from SignalShelf, for twitter.
  name: SignalShelf Twitter API
  slug: signalshelf-dev-twitter-api
- baseURL: https://signalshelf.dev
  baseurl_source: declared
  description: The Usage API from SignalShelf, for usage.
  name: SignalShelf Usage API
  slug: signalshelf-dev-usage-api
- baseURL: https://signalshelf.dev
  baseurl_source: declared
  description: The Watchers API from SignalShelf, for watchers.
  name: SignalShelf Watchers API
  slug: signalshelf-dev-watchers-api
- baseURL: https://signalshelf.dev
  baseurl_source: declared
  description: The Web API from SignalShelf, for web.
  name: SignalShelf Web API
  slug: signalshelf-dev-web-api
- baseURL: https://signalshelf.dev
  baseurl_source: declared
  description: The X API from SignalShelf, for x.
  name: SignalShelf X API
  slug: signalshelf-dev-x-api
- baseURL: https://signalshelf.dev
  baseurl_source: declared
  description: The Youtube API from SignalShelf, for youtube.
  name: SignalShelf YouTube API
  slug: signalshelf-dev-youtube-api
- baseURL: https://signalshelf.dev
  baseurl_source: declared
  description: The Linked In API from SignalShelf, for linked in.
  name: SignalShelf Linked In API
  slug: signalshelf-dev-linked-in-api
artifact_total: 100
common:
- group: other
  href: https://artifacts.apis.io/signalshelf-dev/capabilities/signalshelf-dev-capability-edges.yml
  title: SignalShelf Business Capability Map
  type: CapabilityMap
  url: capabilities/signalshelf-dev-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/signalshelf-dev/agentic-access/signalshelf-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/signalshelf-dev-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/signalshelf-dev/rate-limits/signalshelf-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/signalshelf-dev-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/signalshelf-dev/plans/signalshelf-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/signalshelf-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/signalshelf-dev/rules/signalshelf-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/signalshelf-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/signalshelf-dev/json-ld/signalshelf-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/signalshelf-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/signalshelf-dev/vocabulary/signalshelf-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/signalshelf-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/signalshelf-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/signalshelf-dev/data-model/signalshelf-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/signalshelf-dev-data-model.yml
- group: design
  href: https://artifacts.apis.io/signalshelf-dev/conventions/signalshelf-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/signalshelf-dev-conventions.yml
- group: start
  href: https://artifacts.apis.io/signalshelf-dev/sandbox/signalshelf-dev-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/signalshelf-dev-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/signalshelf-dev/lifecycle/signalshelf-dev-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/signalshelf-dev-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/signalshelf-dev/lifecycle/signalshelf-dev-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/signalshelf-dev-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/signalshelf-dev/errors/signalshelf-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/signalshelf-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/signalshelf-dev/conformance/signalshelf-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/signalshelf-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/signalshelf-dev/llms/signalshelf-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/signalshelf-dev-llms.txt
- group: build
  href: https://artifacts.apis.io/signalshelf-dev/mcp/signalshelf-dev-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/signalshelf-dev-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/signalshelf-dev/mcp/signalshelf-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/signalshelf-dev-mcp.yml
- group: agent
  href: https://artifacts.apis.io/signalshelf-dev/well-known/signalshelf-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/signalshelf-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/signalshelf-dev/hosts/signalshelf-dev-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/signalshelf-dev-hosts.yml
- group: build
  href: https://artifacts.apis.io/signalshelf-dev/integrations/signalshelf-dev-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/signalshelf-dev-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/signalshelf-dev/authentication/signalshelf-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/signalshelf-dev-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://signalshelf.dev/
- group: auth
  href: https://artifacts.apis.io/signalshelf-dev/security/signalshelf-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/signalshelf-dev-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://signalshelf.dev/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://signalshelf.dev/docs/quickstart
- group: company
  title: ''
  type: Blog
  url: https://signalshelf.dev/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://signalshelf.dev/pricing
- group: operate
  title: ''
  type: Roadmap
  url: https://signalshelf.dev/docs/coverage
- group: commercial
  title: ''
  type: TermsOfService
  url: https://signalshelf.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://signalshelf.dev/privacy
- group: other
  title: ''
  type: X-AcceptableUsePolicy
  url: https://signalshelf.dev/acceptable-use
- group: other
  title: ''
  type: X-RapidAPI
  url: https://rapidapi.com/theanujkapoor/api/signalshelf-social-media-scraper-api
- group: other
  title: ''
  type: X-Apify
  url: https://apify.com/signalshelf
- group: build
  title: ''
  type: Integrations
  url: https://signalshelf.dev/docs/integrations
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://signalshelf.dev/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://signalshelf.dev/privacy
created: '2026-12-24'
description: SignalShelf is a prepaid-credit social and web data API, operated by Anuj Kapoor from India, that returns publicly available data from social platforms (Instagram, TikTok, YouTube, X, Facebook, LinkedIn, Reddit, Threads, Bluesky, Twitch, Pinterest), ad libraries, Google Search and Maps, review sites, app stores and Amazon as clean JSON. It offers a REST API keyed with an x-api-key header, batch and background bulk jobs with signed webhooks, scheduled watchers that push new findings, a hosted remote MCP server with OAuth sign-in, published OpenAPI contracts, downloadable agent skills, and listings on RapidAPI and Apify. Cache hits, demo samples and failed requests cost zero credits.
image: https://signalshelf.dev/social-card.png?v=2
json_schemas:
- name: AppleMusicCatalogResponse
  property_count: 38
  slug: signalshelf-dev-apple-music-catalog-response
- name: GithubPublicUserCatalogResponse
  property_count: 54
  slug: signalshelf-dev-github-public-user-catalog-response
- name: GithubUserPullRequestsCatalogResponse
  property_count: 23
  slug: signalshelf-dev-github-user-pull-requests-catalog-response
- name: InstagramProfileCatalogResponse
  property_count: 9
  slug: signalshelf-dev-instagram-profile-catalog-response
- name: ProfileCatalogResponse
  property_count: 55
  slug: signalshelf-dev-profile-catalog-response
- name: YoutubeVideoCatalogResponse
  property_count: 21
  slug: signalshelf-dev-youtube-video-catalog-response
jsonld:
- class_count: 107
  name: Signalshelf Dev Context
  property_count: 407
  slug: signalshelf-dev-context
layout: provider
mcp_servers:
- description: Remote MCP server at signalshelf.dev requiring OAuth; 19 tools listed.
  name: SignalShelf MCP Server
  slug: dev-signalshelf-signalshelf
modified: '2026-12-24'
name: SignalShelf
nav: Providers
network: true
overview: 'SignalShelf publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 84 APIs, including Account API, Ads API, Amazon API, and 81 more. Tagged areas include Company, Social Media Data, Web Scraping, Social Listening, and Influencer Marketing.


  The SignalShelf catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SignalShelf''s developer surface includes sandbox, authentication, documentation, getting-started guide, engineering blog, pricing, and 31 more developer resources.'
plans:
- name: SignalShelf Plans Pricing
  plan_count: 9
  slug: signalshelf-dev-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 2
  name: SignalShelf Rate Limits
  slug: signalshelf-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: SignalShelf API Rules
  rule_count: 55
  severity_counts:
    error: 37
    hint: 0
    info: 5
    warn: 13
  slug: signalshelf-dev-rules
score:
  band: strong
  composite: 56.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.16
      facet: regulatory
      mean: 18.4
      score: 26.1
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 54.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.53
  coverage:
    artifact_dirs: 27
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 35.6
    contract_quality: 74.3
    developer_ergonomics: 48.8
    discoverability: 75.0
    operational_transparency: 35.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 83
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 26.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 11.1
security:
- kind: authentication
  name: SignalShelf Authentication
  slug: signalshelf-dev-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: SignalShelf Domain Security
  slug: signalshelf-dev-domain-security
  summary_line: TLSv1.3
skill_count: 2
skills:
- name: signalshelf-dev-bulk-lookup-job
  slug: signalshelf-dev-bulk-lookup-job
  url: https://artifacts.apis.io/signalshelf-dev/skills/signalshelf-dev-bulk-lookup-job.md
- name: signalshelf-dev-profile-lookup
  slug: signalshelf-dev-profile-lookup
  url: https://artifacts.apis.io/signalshelf-dev/skills/signalshelf-dev-profile-lookup.md
slug: signalshelf-dev
tags:
- Company
- Social Media Data
- Web Scraping
- Social Listening
- Influencer Marketing
- Ad Library
- Reviews
- MCP
- Agent-Native
- Data Extraction
website: https://signalshelf.dev/
---
