---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: ShopMy Agentic Access
  operation_count: 10
  slug: shopmy-agentic-access
  summary_line: 10 operations · 4 acting
api_count: 1
apis:
- baseURL: https://api.shopmy.us/v1/Partners
  baseurl_source: declared
  description: Search the ShopMy catalog and resolve/rate product URLs (OAuth).
  name: ShopMy Catalog API
  phrasing_intents:
  - id: fetchUrlRate
    intent: Get a user's merchant rate for a URL
    question: What merchant rate does a user have for a product URL?
  - id: searchCatalog
    intent: Search or resolve products in the catalog
    question: How do I find a product by name in the catalog?
  phrasing_ops: 2
  slug: shopmy-catalog-api
- baseURL: https://api.shopmy.us/v1/Partners
  baseurl_source: declared
  description: Create, edit and fetch a user's ShopMy shelf collections (OAuth).
  name: ShopMy Collections API
  phrasing_intents:
  - id: fetchCollections
    intent: List a user's collections
    question: Which collections does a user have saved?
  - id: createCollection
    intent: Create a public collection
    question: How do I create a new public collection for a user?
  - id: editCollection
    intent: Edit a user's collection
    question: How do I rename or edit an existing collection?
  phrasing_ops: 3
  slug: shopmy-collections-api
- baseURL: https://api.shopmy.us/v1/Partners
  baseurl_source: declared
  description: Create and fetch a user's ShopMy product links (OAuth).
  name: ShopMy Links API
  phrasing_intents:
  - id: fetchLinks
    intent: List a user's product links
    question: Which product links has a user created?
  - id: createLink
    intent: Create a product link from a URL
    question: How do I add a product link from a URL?
  phrasing_ops: 2
  slug: shopmy-links-api
- baseURL: https://api.shopmy.us/v1/Partners
  baseurl_source: declared
  description: Brand Partner affiliate order reports (developer-key auth).
  name: ShopMy Order Reporting API
  phrasing_intents:
  - id: fetchOrderReport
    intent: Report on orders to my brand
    question: How do I pull a report of orders from my brand's affiliate programs?
  phrasing_ops: 1
  slug: shopmy-order-reporting-api
- baseURL: https://api.shopmy.us/v1/Partners
  baseurl_source: declared
  description: Read the authenticated user's public ShopMy profile (OAuth).
  name: ShopMy Profile API
  phrasing_intents:
  - id: fetchProfile
    intent: Get my public profile
    question: What public profile information is available for the user I'm authenticated as?
  phrasing_ops: 1
  slug: shopmy-profile-api
- description: Server-to-server affiliate tracking routes a brand calls to report completed orders to ShopMy for creator commission attribution, and to keep those commissions accurate through returns, edits and canc
  name: ShopMy Tracking API
  slug: shopmy-tracking-api
- baseURL: https://api.shopmy.us/v1/Partners
  baseurl_source: declared
  description: OAuth token exchange for developer applications.
  name: ShopMy O Auth API
  phrasing_intents:
  - id: oauthExchangeToken
    intent: Exchange an OAuth code for a long-term access token
    question: How do I turn the authorization code from the OAuth redirect into a long-term access token?
  phrasing_ops: 1
  slug: shopmy-oauth-api
artifact_total: 26
asyncapis:
- description: ''
  name: Shopmy Tracking Events
  slug: shopmy-tracking-events
collections:
- collection_type: open
  name: ShopMy Partners Catalog API
  slug: open-shopmy-catalog-api
- collection_type: open
  name: ShopMy Partners Catalog Collections API
  slug: open-shopmy-collections-api
- collection_type: open
  name: ShopMy Partners Catalog Links API
  slug: open-shopmy-links-api
- collection_type: open
  name: ShopMy Partners Catalog OAuth API
  slug: open-shopmy-oauth-api
- collection_type: open
  name: ShopMy Partners Catalog Order Reporting API
  slug: open-shopmy-order-reporting-api
- collection_type: open
  name: ShopMy Partners Catalog Profile API
  slug: open-shopmy-profile-api
common:
- group: other
  href: https://artifacts.apis.io/shopmy/capabilities/shopmy-capability-edges.yml
  title: ShopMy Business Capability Map
  type: CapabilityMap
  url: capabilities/shopmy-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/shopmy/overlays/shopmy-partners-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/shopmy-partners-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.shopmy.us/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.shopmy.us/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.shopmy.us/reference/getting-started-with-your-api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.shopmy.us/reference/getting-started-with-your-api
- group: auth
  href: https://artifacts.apis.io/shopmy/authentication/shopmy-authentication.yml
  title: ''
  type: Authentication
  url: authentication/shopmy-authentication.yml
- group: auth
  href: https://artifacts.apis.io/shopmy/scopes/shopmy-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/shopmy-scopes.yml
- group: design
  href: https://artifacts.apis.io/shopmy/conventions/shopmy-conventions.yml
  title: ''
  type: Conventions
  url: conventions/shopmy-conventions.yml
- group: design
  href: https://artifacts.apis.io/shopmy/errors/shopmy-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/shopmy-problem-types.yml
- group: design
  href: https://artifacts.apis.io/shopmy/errors/shopmy-outcome-codes.yml
  title: ''
  type: ErrorCodes
  url: errors/shopmy-outcome-codes.yml
- group: design
  href: https://artifacts.apis.io/shopmy/conventions/shopmy-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/shopmy-conventions.yml
- group: operate
  href: https://artifacts.apis.io/shopmy/rate-limits/shopmy-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/shopmy-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/shopmy/plans/shopmy-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/shopmy-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/shopmy/packages/shopmy-packages.yml
  title: ''
  type: Packages
  url: packages/shopmy-packages.yml
- group: other
  href: https://artifacts.apis.io/shopmy/asyncapi/shopmy-tracking-events.yml
  title: ''
  type: EventCatalog
  url: asyncapi/shopmy-tracking-events.yml
- group: build
  href: https://artifacts.apis.io/shopmy/components/shopmy-components.yml
  title: ''
  type: Integrations
  url: components/shopmy-components.yml
- group: auth
  title: ''
  type: Compliance
  url: https://docs.shopmy.us/reference/privacy-and-data-handling
- group: design
  href: https://artifacts.apis.io/shopmy/lifecycle/shopmy-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/shopmy-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/shopmy/data-model/shopmy-data-model.yml
  title: ''
  type: DataModel
  url: data-model/shopmy-data-model.yml
- group: start
  href: https://artifacts.apis.io/shopmy/sandbox/shopmy-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/shopmy-sandbox.yml
- group: design
  href: https://artifacts.apis.io/shopmy/conformance/shopmy-conformance.yml
  title: ''
  type: Conformance
  url: conformance/shopmy-conformance.yml
- group: agent
  href: https://artifacts.apis.io/shopmy/mcp/shopmy-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/shopmy-mcp.yml
- group: agent
  href: https://artifacts.apis.io/shopmy/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/shopmy/agentic-access/shopmy-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/shopmy-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/shopmy/llms/shopmy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/shopmy-llms.txt
- group: auth
  href: https://artifacts.apis.io/shopmy/security/shopmy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shopmy-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://shopmy.us/blog
- group: start
  title: ''
  type: SignUp
  url: https://shopmy.us/signup
- group: operate
  title: ''
  type: Support
  url: https://shopmy.us/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://shopmy.us/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://shopmy.us/legal/privacy-policy
- group: company
  title: ''
  type: Website
  url: https://shopmy.us/home
- group: commercial
  href: https://artifacts.apis.io/shopmy/terms/shopmy-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/shopmy-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/shopmy/privacy/shopmy-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/shopmy-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/shopmy/eligibility/shopmy-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/shopmy-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/shopmy/ai-preferences/shopmy-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/shopmy-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/shopmy/data-license/shopmy-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/shopmy-data-license.yml
created: '2026-07-17'
description: ShopMy is a creator-commerce and influencer-marketing platform connecting top brands with content creators across beauty, fashion, and lifestyle. Creators build curated digital shops and earn performance commissions (typically 10-30%) plus paid brand partnerships, while brands run affiliate programs, product gifting (Lookbooks), and performance budgets (Opportunities). The ShopMy Partners API lets Brand Partners pull detailed affiliate order reports, and lets OAuth developer applications create and read product links, manage shelf collections, resolve and rate product URLs, search the catalog, and read public profile information on behalf of authenticated ShopMy users. Backed by Bain Capital Ventures, Bessemer Venture Partners, and Menlo Ventures.
finops:
- has_sources: true
  method: derived
  name: ShopMy Finops
  primary_unit: ''
  service_category: ''
  slug: shopmy-finops
  template: true
image: https://shopmy.us/favicon.ico
layout: provider
modified: '2026-08-13'
name: ShopMy
nav: Providers
network: true
overview: 'ShopMy publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Catalog API, Collections API, Links API, and 4 more. Tagged areas include Company, Commerce, Creator Economy, Creator Commerce, and Affiliate Marketing.


  The ShopMy catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  ShopMy''s developer surface includes documentation, API reference, getting-started guide, authentication, sandbox, engineering blog, signup flow, and 31 more developer resources.'
plans:
- name: ShopMy Plans Pricing
  plan_count: 0
  slug: shopmy-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 2
  name: ShopMy Rate Limits
  slug: shopmy-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: ShopMy API Rules
  rule_count: 62
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 1
  slug: shopmy-rules
scopes:
- name: ShopMy Scopes
  scope_count: 5
  slug: shopmy-scopes
  summary_line: 5 scopes · authorizationCode
score:
  band: developing
  composite: 47.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.68
      facet: regulatory
      mean: 15.1
      score: 26.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.42
  coverage:
    artifact_dirs: 41
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 31.8
    contract_quality: 66.4
    developer_ergonomics: 59.9
    discoverability: 73.2
    operational_transparency: 19.0
  previous_composite: 47.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/shopmy/shopmy-2026-08-17T081840.png
security:
- kind: authentication
  name: ShopMy Authentication
  slug: shopmy-authentication
  summary_line: apiKey/http/oauth2 · 3 schemes
- kind: domain-security
  name: ShopMy Domain Security
  slug: shopmy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: Build and edit a ShopMy collection
  slug: shopmy-build-collection
  url: https://artifacts.apis.io/shopmy/skills/shopmy-build-collection.md
- name: Create a ShopMy product link
  slug: shopmy-create-product-link
  url: https://artifacts.apis.io/shopmy/skills/shopmy-create-product-link.md
- name: Pull a ShopMy brand order report
  slug: shopmy-pull-order-report
  url: https://artifacts.apis.io/shopmy/skills/shopmy-pull-order-report.md
- name: Report a ShopMy order for commission attribution
  slug: shopmy-report-order-for-attribution
  url: https://artifacts.apis.io/shopmy/skills/shopmy-report-order-for-attribution.md
slug: shopmy
tags:
- Company
- Commerce
- Creator Economy
- Creator Commerce
- Affiliate Marketing
- Influencer Marketing
- E-Commerce
- Retail
website: https://shopmy.us/home
---
