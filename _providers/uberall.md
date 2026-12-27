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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 26.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Uberall API provides location marketing capabilities.
  name: Uberall API
  slug: uberall-api-2
- baseURL: https://uberall.com/api
  baseurl_source: declared
  description: Uberall API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-18); not the provider's own document.
  name: Uberall API
  slug: uberall-api
artifact_total: 8
asyncapis:
- description: ''
  name: Uberall Webhooks
  slug: uberall-webhooks
common:
- group: operate
  href: https://artifacts.apis.io/uberall/rate-limits/uberall-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/uberall-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/uberall/rules/uberall-rules.yml
  title: ''
  type: Spectral
  url: rules/uberall-rules.yml
- group: design
  href: https://artifacts.apis.io/uberall/vocabulary/uberall-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/uberall-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/uberall/asyncapi/uberall-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/uberall-webhooks.yml
- group: operate
  href: https://artifacts.apis.io/uberall/changelog/uberall-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/uberall-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.uberall.com/
- group: auth
  href: https://artifacts.apis.io/uberall/authentication/uberall-authentication.yml
  title: ''
  type: Authentication
  url: authentication/uberall-authentication.yml
- group: operate
  href: https://artifacts.apis.io/uberall/lifecycle/uberall-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/uberall-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/uberall/lifecycle/uberall-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/uberall-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/uberall/conformance/uberall-conformance.yml
  title: ''
  type: Conformance
  url: conformance/uberall-conformance.yml
- group: agent
  href: https://artifacts.apis.io/uberall/llms/uberall-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/uberall-llms.txt
- group: other
  href: https://artifacts.apis.io/uberall/a2a/uberall-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/uberall-a2a.yml
- group: agent
  href: https://artifacts.apis.io/uberall/well-known/uberall-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/uberall-well-known.yml
- group: other
  href: https://artifacts.apis.io/uberall/hosts/uberall-hosts.yml
  title: ''
  type: Hosts
  url: hosts/uberall-hosts.yml
- group: other
  href: https://artifacts.apis.io/uberall/vendors/uberall-vendors.yml
  title: ''
  type: Vendors
  url: vendors/uberall-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://uberall.com/en-us/privacy-notice
- group: commercial
  title: ''
  type: Pricing
  url: https://uberall.com/en-us/pricing
- group: start
  title: ''
  type: Login
  url: https://uberall.com/en/app/uberall/login
- group: company
  title: ''
  type: Blog
  url: https://uberall.com/de/resources/blog/ewom
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.uberall.com/guides/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.uberall.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/uberall
- group: auth
  href: https://artifacts.apis.io/uberall/security/uberall-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/uberall-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/uberall/security/uberall-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/uberall-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://uberall.com
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://docs.uberall.com/mcp
  - status: 401
    url: https://academy.uberall.com/api/graphql
  - status: 403
    url: https://trust.uberall.com/api/mcp
  - status: 200
    url: https://uberall.com
  reason: partner-login
  state: gated
created: '2026-12-17'
description: Uberall provides a multi-location marketing platform powered by AI, helping brands manage listings, reviews, and local presence across over 200 directories. Their solutions include location data management, AI-driven review responses, and tools for local SEO, social media, and advertising, enabling businesses to improve visibility, engagement, and revenue at scale.
image: https://cdn.prod.website-files.com/68f8fa26449efa1036abbdf9/692ef6ebf8c4823f2d9ddc1e_Uberall-OG.png
layout: provider
modified: '2026-12-17'
name: Uberall
nav: Providers
network: true
overview: 'Uberall is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketing, Artificial Intelligence, Local SEO, and Listings.


  The Uberall catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Uberall''s developer surface includes changelog, authentication, pricing, engineering blog, getting-started guide, documentation, and 19 more developer resources.'
random_paper: 23
rate_limits:
- limit_count: 14
  name: Uberall Rate Limits
  slug: uberall-rate-limits
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: Uberall API Rules
  rule_count: 37
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 1
  slug: uberall-rules
score:
  band: thin
  composite: 38.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.94
      facet: regulatory
      mean: 15.1
      score: 21.4
      weight: 0.15
    base: 37.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.94
  coverage:
    artifact_dirs: 19
    catalog_earned: 54.8
    catalog_earned_first_party: 12.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 22.0
    contract_quality: 19.7
    developer_ergonomics: 34.9
    discoverability: 73.2
    operational_transparency: 61.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 38.9
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Uberall Authentication
  slug: uberall-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Uberall Domain Security
  slug: uberall-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Uberall Trust Center
  slug: uberall-trust-center
  summary_line: SOC 2, GDPR
slug: uberall
tags:
- Company
- Marketing
- Artificial Intelligence
- Local SEO
- Listings
- Reviews
website: https://uberall.com
---
