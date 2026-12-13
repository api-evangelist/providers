---
access_model:
  confidence: medium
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
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: true
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_server: documented
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    pagination_ratio: partial
    protected_resource_metadata: false
    rate_limit_signal: verified
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 54.9
  scored_at: '2026-12-12'
api_count: 3
apis:
- baseURL: https://api.sylvia-api.com/v1
  baseurl_source: declared
  description: The Live API from Sylvia API — 1 operation(s) for live.
  name: Sylvia API Live API
  slug: sylvia-api-live-api
- baseURL: https://api.sylvia-api.com/v1
  baseurl_source: declared
  description: The Subreddits API from Sylvia API — 2 operation(s) for subreddits.
  name: Sylvia API Subreddits API
  slug: sylvia-api-subreddits-api
- baseURL: https://api.sylvia-api.com/v1
  baseurl_source: declared
  description: The Users API from Sylvia API — 3 operation(s) for users.
  name: Sylvia API Users API
  slug: sylvia-api-users-api
- baseURL: https://api.sylvia-api.com/v1
  baseurl_source: declared
  description: The Account API from Sylvia API — 5 operation(s) for account.
  name: Sylvia API Account API
  slug: sylvia-api-account-api
- baseURL: https://api.sylvia-api.com/v1
  baseurl_source: declared
  description: The Billing API from Sylvia API — 2 operation(s) for billing.
  name: Sylvia API Billing API
  slug: sylvia-api-billing-api
- baseURL: https://api.sylvia-api.com/v1
  baseurl_source: declared
  description: The Discovery API from Sylvia API — 3 operation(s) for discovery.
  name: Sylvia API Discovery API
  slug: sylvia-api-discovery-api
- baseURL: https://api.sylvia-api.com/v1
  baseurl_source: declared
  description: The Domains API from Sylvia API — 2 operation(s) for domains.
  name: Sylvia API Domains API
  slug: sylvia-api-domains-api
- baseURL: https://api.sylvia-api.com/v1
  baseurl_source: declared
  description: The Health API from Sylvia API — 1 operation(s) for health.
  name: Sylvia API Health API
  slug: sylvia-api-health-api
- baseURL: https://api.sylvia-api.com/v1
  baseurl_source: declared
  description: The Keys API from Sylvia API — 2 operation(s) for keys.
  name: Sylvia API Keys API
  slug: sylvia-api-keys-api
- baseURL: https://api.sylvia-api.com/v1
  baseurl_source: declared
  description: The Posts & Comments API from Sylvia API — 6 operation(s) for posts & comments.
  name: Sylvia API Posts & Comments API
  slug: sylvia-api-posts-comments-api
- baseURL: https://api.sylvia-api.com/v1
  baseurl_source: declared
  description: The Search API from Sylvia API — 1 operation(s) for search.
  name: Sylvia API Search API
  slug: sylvia-api-search-api
- baseURL: https://api.sylvia-api.com/v1
  baseurl_source: declared
  description: The Templates API from Sylvia API — 2 operation(s) for templates.
  name: Sylvia API Templates API
  slug: sylvia-api-templates-api
- baseURL: https://api.sylvia-api.com/v1
  baseurl_source: declared
  description: The Comments API from Sylvia API — 2 operation(s) for comments.
  name: Sylvia API Comments API
  slug: sylvia-api-comments-api
- baseURL: https://api.sylvia-api.com/v1
  baseurl_source: declared
  description: The Datasets API from Sylvia API — 1 operation(s) for datasets.
  name: Sylvia API Datasets API
  slug: sylvia-api-datasets-api
- baseURL: https://api.sylvia-api.com/v1
  baseurl_source: declared
  description: The Posts API from Sylvia API — 2 operation(s) for posts.
  name: Sylvia API Posts API
  slug: sylvia-api-posts-api
- baseURL: https://api.sylvia-api.com/v1
  baseurl_source: declared
  description: The Usage API from Sylvia API — 1 operation(s) for usage.
  name: Sylvia API Usage API
  slug: sylvia-api-usage-api
artifact_total: 24
collections:
- collection_type: postman
  name: Sylvia API
  slug: postman-sylvia-api
common:
- group: other
  href: https://artifacts.apis.io/sylvia-api/capabilities/sylvia-api-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/sylvia-api-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://sylvia-api.com/
- group: agent
  title: ''
  type: LlmsText
  url: https://sylvia-api.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/sylvia-api/authentication/sylvia-api-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sylvia-api-authentication.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://sylvia-api.com/
- group: docs
  title: ''
  type: Documentation
  url: https://sylvia-api.com/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://sylvia-api.com/docs/
- group: commercial
  title: ''
  type: Pricing
  url: https://sylvia-api.com/pricing/
- group: commercial
  href: https://artifacts.apis.io/sylvia-api/plans/sylvia-api-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sylvia-api-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sylvia-api/rate-limits/sylvia-api-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sylvia-api-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sylvia-api/finops/sylvia-api-finops.yml
  title: ''
  type: FinOps
  url: finops/sylvia-api-finops.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://sylvia-api.instatus.com/
- group: design
  href: https://artifacts.apis.io/sylvia-api/lifecycle/sylvia-api-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sylvia-api-lifecycle.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://sylvia-api.com/changelog/
- group: auth
  title: ''
  type: Security
  url: https://sylvia-api.com/security/
- group: auth
  href: https://artifacts.apis.io/sylvia-api/well-known/sylvia-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sylvia-api-security.txt
- group: auth
  title: ''
  type: VulnerabilityDisclosure
  url: https://sylvia-api.com/.well-known/security.txt
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sylvia-api.com/privacy/
- group: company
  title: ''
  type: Blog
  url: https://sylvia-api.com/blog/
- group: build
  title: ''
  type: SDK
  url: https://sylvia-api.com/sdk/
- group: build
  title: ''
  type: Packages
  url: https://pypi.org/project/sylvia-api/
- group: agent
  title: ''
  type: MCPServer
  url: https://api.sylvia-api.com/mcp
- group: other
  href: https://artifacts.apis.io/sylvia-api/a2a/sylvia-api-agent-card.json
  title: ''
  type: AgentCard
  url: a2a/sylvia-api-agent-card.json
- group: other
  href: https://artifacts.apis.io/sylvia-api/well-known/sylvia-api-api-catalog.json
  title: ''
  type: APICatalog
  url: well-known/sylvia-api-api-catalog.json
- group: agent
  href: https://artifacts.apis.io/sylvia-api/well-known/sylvia-api-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sylvia-api-well-known.yml
- group: other
  title: ''
  type: APIsJSON
  url: https://sylvia-api.com/apis.json
- group: docs
  title: ''
  type: OpenAPI
  url: https://sylvia-api.com/openapi.json
- group: agent
  href: https://artifacts.apis.io/sylvia-api/agentic-access/sylvia-api-agentic-access-contract.json
  title: ''
  type: AgenticAccess
  url: agentic-access/sylvia-api-agentic-access-contract.json
- group: build
  href: https://artifacts.apis.io/sylvia-api/postman/sylvia-api.postman_collection.json
  title: ''
  type: Postman
  url: postman/sylvia-api.postman_collection.json
- group: design
  href: https://artifacts.apis.io/sylvia-api/conformance/sylvia-api-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sylvia-api-conformance.yml
- group: auth
  href: https://artifacts.apis.io/sylvia-api/conformance/sylvia-api-conformance.yml
  title: ''
  type: Compliance
  url: conformance/sylvia-api-conformance.yml
- group: other
  href: https://artifacts.apis.io/sylvia-api/overlays/sylvia-api-overlay.json
  title: ''
  type: Overlay
  url: overlays/sylvia-api-overlay.json
- group: operate
  href: https://artifacts.apis.io/sylvia-api/lifecycle/sylvia-api-deprecation.md
  title: ''
  type: Deprecation
  url: lifecycle/sylvia-api-deprecation.md
- group: agent
  href: https://artifacts.apis.io/sylvia-api/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/sylvia-api/errors/sylvia-api-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/sylvia-api-error-codes.yml
- group: other
  href: https://artifacts.apis.io/sylvia-api/privacy/sylvia-api-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sylvia-api-privacy-policy.yml
created: '2026-08-04'
description: 'Sylvia API is a third-party Reddit data API that serves Reddit content as JSON — posts, comments with full recursive threads, subreddit and user surfaces, global search, and a live comment stream. Thirty-six operations across twelve tags cover the read surface (posts, comments, subreddits, users, search, domains, discovery and live feeds) plus account self-service: API key issue and revoke, response-format templates, usage history and crypto billing. Authentication is an API key for data endpoints and a separate account token for account operations. It occupies the gap left by Pushshift, giving researchers and developers queryable Reddit history without going through OAuth on the first-party API.'
finops:
- has_sources: true
  method: searched
  name: Sylvia API Finops
  primary_unit: ''
  service_category: ''
  slug: sylvia-api-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sylvia-api.png
layout: provider
mcp_servers:
- description: ''
  name: Sylvia API MCP Server
  slug: mcp
modified: '2026-08-20'
name: Sylvia API
nav: Providers
network: true
overview: 'Sylvia API publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Live API, Subreddits API, Users API, and 13 more. Tagged areas include Reddit, Social, Data, Search, and Comments.


  The Sylvia API catalog on APIs.io includes 1 Spectral governance ruleset.


  Sylvia API''s developer surface includes authentication, documentation, API reference, pricing, changelog, engineering blog, SDKs, and 29 more developer resources.'
plans:
- name: Sylvia API Plans Pricing
  plan_count: 7
  slug: sylvia-api-plans-pricing
- name: Sylvia API Price Estimates
  plan_count: 0
  slug: sylvia-api-price-estimates
random_paper: 15
rate_limits:
- limit_count: 0
  name: Sylvia API Rate Limits
  slug: sylvia-api-rate-limits
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Sylvia API API Rules
  rule_count: 66
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 8
  slug: sylvia-api-rules
score:
  band: developing
  composite: 52.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.99
      facet: regulatory
      mean: 15.1
      score: 28.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.97
  coverage:
    artifact_dirs: 31
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -3.3
  facets:
    access_clarity: 53.2
    contract_governance: 30.0
    contract_quality: 60.1
    developer_ergonomics: 48.4
    discoverability: 83.3
    operational_transparency: 26.2
  previous_composite: 55.3
  provenance:
    conformance: unknown
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 56.3
      total: 16
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.4
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/sylvia-api/sylvia-api-2026-09-02T161619.png
security:
- kind: authentication
  name: Sylvia API Authentication
  slug: sylvia-api-authentication
  summary_line: 1 scheme
slug: sylvia-api
tags:
- Reddit
- Social
- Data
- Search
- Comments
- Research
- Content
- Datasets
- A2A
website: https://sylvia-api.com/
---
