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
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Voosh Agentic Access
  operation_count: 11
  slug: voosh-agentic-access
  summary_line: 11 operations · 3 acting
api_count: 1
apis:
- baseURL: https://growapiservicesv2server.voosh.ai
  baseurl_source: declared
  description: 'The **Dispute Manager API** enables partners to access dispute data for common clients across delivery platforms (DoorDash, DoorDash Drive, Uber Eats, Grubhub, Skip The Dishes). This API provides: - *'
  name: Voosh Dispute Manager API
  slug: voosh-dispute-manager-api-api
- baseURL: https://growapiservicesv2server.voosh.ai
  baseurl_source: declared
  description: The **Financial Reconciliation API** enables partners to access financial reconciliation data per listing for common clients across delivery platforms (DoorDash, Uber Eats, Grubhub, ezCater). This API
  name: Voosh Financial Reconciliation API
  slug: voosh-financial-reconciliation-api-api
- baseURL: https://growapiservicesv2server.voosh.ai
  baseurl_source: declared
  description: 'The **Orders API** enables seamless aggregation of order data from multiple third-party platforms for clients common to Voosh and its partners. This API provides: - **Order Details**: Retrieves compre'
  name: Voosh Orders API
  slug: voosh-orders-api-api
- baseURL: https://growapiservicesv2server.voosh.ai
  baseurl_source: declared
  description: The Partner Authentication APIs enable Voosh and its partners to securely fetch and manage shared client data. These APIs facilitate seamless integration by providing access to common clients across p
  name: Voosh Partner Authentication API
  slug: voosh-partner-authentication-api
- baseURL: https://growapiservicesv2server.voosh.ai
  baseurl_source: declared
  description: '**The Restaurant Details API** enables partners to retrieve all restaurant listings associated with **Voosh**, including delivery platform mappings (**DoorDash, Uber Eats, Grubhub**) and store-level a'
  name: Voosh Restaurant Details API
  slug: voosh-restaurant-details-api-api
- baseURL: https://growapiservicesv2server.voosh.ai
  baseurl_source: declared
  description: 'The **Reviews API** enables partners to access, manage, and respond to customer reviews for common clients across multiple platforms. This API provides: - **Reviews Data** – Retrieve detailed reviews '
  name: Voosh Reviews API
  slug: voosh-reviews-api-api
artifact_total: 16
common:
- group: agent
  href: https://artifacts.apis.io/voosh/agentic-access/voosh-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/voosh-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/voosh/rate-limits/voosh-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/voosh-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/voosh/rules/voosh-rules.yml
  title: ''
  type: Spectral
  url: rules/voosh-rules.yml
- group: design
  href: https://artifacts.apis.io/voosh/vocabulary/voosh-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/voosh-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/voosh/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/voosh/conventions/voosh-conventions.yml
  title: ''
  type: Conventions
  url: conventions/voosh-conventions.yml
- group: start
  href: https://artifacts.apis.io/voosh/sandbox/voosh-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/voosh-sandbox.yml
- group: design
  href: https://artifacts.apis.io/voosh/errors/voosh-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/voosh-problem-types.yml
- group: design
  href: https://artifacts.apis.io/voosh/conformance/voosh-conformance.yml
  title: ''
  type: Conformance
  url: conformance/voosh-conformance.yml
- group: other
  href: https://artifacts.apis.io/voosh/hosts/voosh-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/voosh-hosts.yml
- group: build
  href: https://artifacts.apis.io/voosh/integrations/voosh-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/voosh-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/voosh/vendors/voosh-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/voosh-vendors.yml
- group: auth
  href: https://artifacts.apis.io/voosh/authentication/voosh-authentication.yml
  title: ''
  type: Authentication
  url: authentication/voosh-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.voosh.ai/
- group: auth
  href: https://artifacts.apis.io/voosh/security/voosh-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/voosh-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://api.voosh.ai/main
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.voosh.ai/main
- group: start
  title: ''
  type: GettingStarted
  url: https://api.voosh.ai/main/section/api-environment-and-access
- group: company
  title: ''
  type: Blog
  url: https://www.voosh.ai/blogs
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.voosh.ai/privacy-policy
- group: company
  title: ''
  type: Partners
  url: https://www.voosh.ai/partner
- group: start
  title: ''
  type: Login
  url: https://dashboard.voosh.ai/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/vooshusa
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/voosh.ai/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@vooshai
created: '2026-12-24'
description: 'Voosh (Voosh Software Technologies Inc., San Francisco, Y Combinator-backed) is an AI restaurant operations automation platform for off-premise and third-party delivery: it aggregates data from DoorDash, Uber Eats, Grubhub, ezCater and other marketplaces to automate order-error dispute recovery, promotions and ads analytics, store downtime control, review replies and finance reconciliation against POS data. Its partner API, documented on a Redocly portal at api.voosh.ai, exposes restaurant listings, orders and order financials, reviews and replies, disputes and reconciliation for clients shared with Voosh partners; the documented host is a mock server until a partner receives a live gateway URL and partner token.'
image: https://api.voosh.ai/assets/logo.fd232c0200131755b3bf52407fe864a24c12721b71fffe619cb41b99c7017a6e.9c1bb791.png
layout: provider
modified: '2026-12-24'
name: Voosh
nav: Providers
network: true
overview: 'Voosh publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Dispute Manager API, Financial Reconciliation API, Orders API, and 3 more. Tagged areas include Company, Restaurant, Food Delivery, Disputes, and Reviews.


  The Voosh catalog on APIs.io includes 1 Spectral governance ruleset.


  Voosh''s developer surface includes sandbox, authentication, documentation, getting-started guide, engineering blog, YouTube channel, and 19 more developer resources.'
plans:
- name: Voosh Plans Pricing
  plan_count: 0
  slug: voosh-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 1
  name: Voosh Rate Limits
  slug: voosh-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Voosh API Rules
  rule_count: 54
  severity_counts:
    error: 48
    hint: 0
    info: 5
    warn: 1
  slug: voosh-rules
score:
  band: developing
  composite: 40.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.31
      facet: regulatory
      mean: 15.1
      score: 17.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.35
  coverage:
    artifact_dirs: 21
    catalog_earned: 50.8
    catalog_earned_first_party: 8.0
    catalog_gap: 64.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 19.1
    contract_governance: 22.0
    contract_quality: 52.9
    developer_ergonomics: 59.9
    discoverability: 66.1
    operational_transparency: 19.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Voosh Authentication
  slug: voosh-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Voosh Domain Security
  slug: voosh-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: voosh-dispute-manager-fetch
  slug: voosh-dispute-manager-fetch
  url: https://artifacts.apis.io/voosh/skills/voosh-dispute-manager-fetch.md
- name: voosh-orders-and-reconciliation
  slug: voosh-orders-and-reconciliation
  url: https://artifacts.apis.io/voosh/skills/voosh-orders-and-reconciliation.md
- name: voosh-partner-authentication
  slug: voosh-partner-authentication
  url: https://artifacts.apis.io/voosh/skills/voosh-partner-authentication.md
- name: voosh-reviews-fetch-and-reply
  slug: voosh-reviews-fetch-and-reply
  url: https://artifacts.apis.io/voosh/skills/voosh-reviews-fetch-and-reply.md
slug: voosh
tags:
- Company
- Restaurant
- Food Delivery
- Disputes
- Reviews
- Financial Reconciliation
- Order
- Partner API
website: https://www.voosh.ai/
---
