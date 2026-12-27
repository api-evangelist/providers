---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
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
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
  score: 34.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Involve Asia Agentic Access
  operation_count: 9
  slug: involve-asia-agentic-access
  summary_line: 9 operations · 8 acting
api_count: 1
apis:
- baseURL: https://api.involve.asia/api
  baseurl_source: declared
  description: The Auth API from Involve Asia — 1 operation(s) for auth.
  name: Involve Asia Auth API
  phrasing_intents:
  - id: authenticate
    intent: Get a bearer token for the publisher API
    question: How do I get a bearer token to call the publisher API?
  phrasing_ops: 1
  slug: involve-asia-auth-api
- baseURL: https://api.involve.asia/api
  baseurl_source: declared
  description: The Campaigns API from Involve Asia — 1 operation(s) for campaigns.
  name: Involve Asia Campaigns API
  phrasing_intents:
  - id: campaignsAll
    intent: List campaigns I can promote
    question: Which seasonal vouchers and landing pages can I promote?
  phrasing_ops: 1
  slug: involve-asia-campaigns-api
- baseURL: https://api.involve.asia/api
  baseurl_source: declared
  description: The Conversions API from Involve Asia — 3 operation(s) for conversions.
  name: Involve Asia Conversions API
  phrasing_intents:
  - id: conversionsAll
    intent: Dump all conversions
    question: How do I pull every conversion attributed to my account for a cold sync?
  - id: conversionsRange
    intent: Pull conversions by date range
    question: How do I get all conversions that happened between two dates?
  - id: conversionsDataRange
    intent: List conversions in a datetime range
    question: How do I pull conversions between two exact timestamps?
  phrasing_ops: 3
  slug: involve-asia-conversions-api
- baseURL: https://api.involve.asia/api
  baseurl_source: declared
  description: The Deeplink API from Involve Asia — 1 operation(s) for deeplink.
  name: Involve Asia Deeplink API
  phrasing_intents:
  - id: deeplink
    intent: Generate a trackable affiliate link
    question: How do I turn a destination URL into a link I can track for an offer?
  phrasing_ops: 1
  slug: involve-asia-deeplink-api
- baseURL: https://api.involve.asia/api
  baseurl_source: declared
  description: The Offers API from Involve Asia — 2 operation(s) for offers.
  name: Involve Asia Offers API
  phrasing_intents:
  - id: offersAll
    intent: List offers I can access
    question: Which offers can I promote as a publisher?
  - id: offersLastUpdatedRange
    intent: List offers updated in a date range
    question: How do I sync only offers that changed recently?
  phrasing_ops: 2
  slug: involve-asia-offers-api
- baseURL: https://api.involve.asia/api
  baseurl_source: declared
  description: The Shopee API from Involve Asia — 1 operation(s) for shopee.
  name: Involve Asia Shopee API
  phrasing_intents:
  - id: shopeeXtra
    intent: List Shopee Commission Xtra brands
    question: Which brands get boosted payouts through Shopee Commission Xtra?
  phrasing_ops: 1
  slug: involve-asia-shopee-api
arazzos:
- description: Authenticate, resolve an offer, and mint a trackable affiliate deeplink.
  name: Involve Asia Generate Deeplink
  slug: involve-asia-generate-deeplink-workflow
- description: Authenticate and pull attributed conversions for a date range.
  name: Involve Asia Sync Conversions
  slug: involve-asia-sync-conversions-workflow
artifact_total: 25
asyncapis:
- description: ''
  name: Involve Asia Webhooks
  slug: involve-asia-webhooks
collections:
- collection_type: open
  name: Involve Asia Publisher Auth API
  slug: open-involve-asia-auth-api
- collection_type: open
  name: Involve Asia Publisher Auth Campaigns API
  slug: open-involve-asia-campaigns-api
- collection_type: open
  name: Involve Asia Publisher Auth Conversions API
  slug: open-involve-asia-conversions-api
- collection_type: open
  name: Involve Asia Publisher Auth Deeplink API
  slug: open-involve-asia-deeplink-api
- collection_type: open
  name: Involve Asia Publisher Auth Offers API
  slug: open-involve-asia-offers-api
- collection_type: open
  name: Involve Asia Publisher Auth Shopee API
  slug: open-involve-asia-shopee-api
common:
- group: commercial
  href: https://artifacts.apis.io/involve-asia/plans/involve-asia-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/involve-asia-plans-pricing.yml
- group: company
  title: ''
  type: Blog
  url: https://involve.asia/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://involve.asia/feed/
- group: other
  href: https://artifacts.apis.io/involve-asia/capabilities/involve-asia-capability-edges.yml
  title: Involve Asia Business Capability Map
  type: CapabilityMap
  url: capabilities/involve-asia-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://involve.asia
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.involve.asia/docs/
- group: docs
  title: ''
  type: Documentation
  url: https://involve.asia/partners/api-overview/
- group: docs
  title: ''
  type: APIReference
  url: https://api.involve.asia/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://api.involve.asia/docs/#quickstart
- group: operate
  title: ''
  type: Support
  url: https://helpcentre.involve.asia/
- group: company
  title: ''
  type: Blog
  url: https://involve.asia/publisher-blog/
- group: start
  title: ''
  type: SignUp
  url: https://involve.asia/publisher/
- group: start
  title: ''
  type: Login
  url: https://app.involve.asia/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://involve.asia/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://app.involve.asia/publisher/privacypolicy
- group: build
  title: ''
  type: Postman
  url: https://api.involve.asia/docs/collection.json
- group: docs
  href: https://artifacts.apis.io/involve-asia/openapi/_original/involve-asia-publisher-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/involve-asia-publisher-openapi.yml
- group: other
  href: https://artifacts.apis.io/involve-asia/overlays/involve-asia-publisher-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/involve-asia-publisher-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/involve-asia/authentication/involve-asia-authentication.yml
  title: ''
  type: Authentication
  url: authentication/involve-asia-authentication.yml
- group: design
  href: https://artifacts.apis.io/involve-asia/conventions/involve-asia-conventions.yml
  title: ''
  type: Conventions
  url: conventions/involve-asia-conventions.yml
- group: design
  href: https://artifacts.apis.io/involve-asia/errors/involve-asia-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/involve-asia-problem-types.yml
- group: design
  href: https://artifacts.apis.io/involve-asia/lifecycle/involve-asia-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/involve-asia-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/involve-asia/changelog/involve-asia-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/involve-asia-changelog.yml
- group: design
  href: https://artifacts.apis.io/involve-asia/conformance/involve-asia-conformance.yml
  title: ''
  type: Conformance
  url: conformance/involve-asia-conformance.yml
- group: design
  href: https://artifacts.apis.io/involve-asia/data-model/involve-asia-data-model.yml
  title: ''
  type: DataModel
  url: data-model/involve-asia-data-model.yml
- group: auth
  href: https://artifacts.apis.io/involve-asia/security/involve-asia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/involve-asia-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/involve-asia/agentic-access/involve-asia-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/involve-asia-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/involve-asia/mcp/involve-asia-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/involve-asia-mcp.yml
- group: agent
  href: https://artifacts.apis.io/involve-asia/llms/involve-asia-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/involve-asia-llms.txt
- group: agent
  href: https://artifacts.apis.io/involve-asia/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/involve-asia/arazzo/involve-asia-generate-deeplink-workflow.yml
  title: Involve Asia Generate Deeplink
  type: Arazzo
  url: arazzo/involve-asia-generate-deeplink-workflow.yml
- group: design
  href: https://artifacts.apis.io/involve-asia/arazzo/involve-asia-sync-conversions-workflow.yml
  title: Involve Asia Sync Conversions
  type: Arazzo
  url: arazzo/involve-asia-sync-conversions-workflow.yml
- group: operate
  href: https://artifacts.apis.io/involve-asia/rate-limits/involve-asia-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/involve-asia-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/involve-asia/asyncapi/involve-asia-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/involve-asia-webhooks.yml
- group: build
  href: https://artifacts.apis.io/involve-asia/packages/involve-asia-packages.yml
  title: ''
  type: Packages
  url: packages/involve-asia-packages.yml
- group: commercial
  href: https://artifacts.apis.io/involve-asia/terms/involve-asia-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/involve-asia-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/involve-asia/privacy/involve-asia-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/involve-asia-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/involve-asia/eligibility/involve-asia-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/involve-asia-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/involve-asia/ai-preferences/involve-asia-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/involve-asia-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/involve-asia/data-license/involve-asia-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/involve-asia-data-license.yml
created: '2026-07-17'
description: 'Involve Asia (Involve Asia Technologies Sdn. Bhd.) is a leading affiliate and partnership-marketing network across Southeast Asia and Taiwan, connecting advertisers with publishers and creators to grow revenue through performance marketing. Its public Publisher API lets publishers programmatically pull conversion (commission) data, browse offers and campaigns, generate trackable affiliate deeplinks, and access Shopee Commission Xtra boosted-payout brands — without logging into the dashboard. The API is REST over HTTPS with bearer-JWT auth (2-hour token TTL), form-urlencoded requests, page-number pagination, a 60 requests/minute throttle, and a 1,000-link rolling 30-day deeplink cap. Involve Asia publishes first-party machine-readable artifacts: an OpenAPI 3.1 spec, a Claude Skill, an llms.txt, and a Postman collection.'
finops:
- has_sources: true
  method: derived
  name: Involve Asia Finops
  primary_unit: ''
  service_category: ''
  slug: involve-asia-finops
  template: true
image: https://api.involve.asia/docs/assets/f4c704c9-e5f3-4fea-8ccd-89209c3f2451.svg
layout: provider
modified: '2026-10-06'
name: Involve Asia
nav: Providers
network: true
overview: 'Involve Asia publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Auth API, Campaigns API, Conversions API, and 3 more. Tagged areas include Affiliate Marketing, Performance Marketing, Partnership Marketing, Publishers, and Creators.


  The Involve Asia catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Involve Asia''s developer surface includes engineering blog, documentation, API reference, getting-started guide, support, signup flow, authentication, and 33 more developer resources.'
plans:
- name: Involve Asia Plans Pricing
  plan_count: 0
  slug: involve-asia-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 2
  name: Involve Asia Rate Limits
  slug: involve-asia-rate-limits
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Involve Asia API Rules
  rule_count: 66
  severity_counts:
    error: 64
    hint: 0
    info: 1
    warn: 1
  slug: involve-asia-rules
score:
  band: developing
  composite: 51.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.92
  coverage:
    artifact_dirs: 41
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 60.6
    developer_ergonomics: 67.4
    discoverability: 73.2
    operational_transparency: 40.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 51.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/involve-asia/involve-asia-2026-07-25T222801.png
security:
- kind: authentication
  name: Involve Asia Authentication
  slug: involve-asia-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Involve Asia Domain Security
  slug: involve-asia-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: involve-asia-generate-deeplinks
  slug: involve-asia-generate-deeplinks
  url: https://artifacts.apis.io/involve-asia/skills/involve-asia-generate-deeplinks.md
- name: involve-asia-publisher-api
  slug: involve-asia-publisher-api
  url: https://artifacts.apis.io/involve-asia/skills/involve-asia-publisher-api.md
- name: involve-asia-sync-conversions
  slug: involve-asia-sync-conversions
  url: https://artifacts.apis.io/involve-asia/skills/involve-asia-sync-conversions.md
slug: involve-asia
tags:
- Affiliate Marketing
- Performance Marketing
- Partnership Marketing
- Publishers
- Creators
- Conversion
- Deep Links
- Commissions
- E-Commerce
- Southeast Asia
- Shopee
- Company
website: https://involve.asia
---
