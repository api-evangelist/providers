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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 7.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: REST API for Aura Vision resources and campaigns -- locations, recordings, recording uptime, campaigns, organisation and available metrics, and service status -- authenticated with a Bearer token, per
  name: Aura Vision Core REST API
  slug: aura-vision-core-rest-api
- description: Streaming WebSocket API delivering Aura Vision analytics over a single connection -- footfall entries, passers-by, capture rate, dwell time, occupancy, area utilisation, demographics, sales conversion
  name: Aura Vision Metrics WebSocket API
  slug: aura-vision-metrics-websocket-api
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/aura-vision/plans/aura-vision-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aura-vision-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/aura-vision/conventions/aura-vision-conventions.yml
  title: ''
  type: Conventions
  url: conventions/aura-vision-conventions.yml
- group: auth
  href: https://artifacts.apis.io/aura-vision/authentication/aura-vision-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aura-vision-authentication.yml
- group: design
  href: https://artifacts.apis.io/aura-vision/lifecycle/aura-vision-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/aura-vision-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/aura-vision/errors/aura-vision-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/aura-vision-problem-types.yml
- group: design
  href: https://artifacts.apis.io/aura-vision/conformance/aura-vision-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aura-vision-conformance.yml
- group: agent
  href: https://artifacts.apis.io/aura-vision/llms/aura-vision-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aura-vision-llms.txt
- group: other
  href: https://artifacts.apis.io/aura-vision/hosts/aura-vision-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aura-vision-hosts.yml
- group: build
  href: https://artifacts.apis.io/aura-vision/integrations/aura-vision-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/aura-vision-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/aura-vision/vendors/aura-vision-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aura-vision-vendors.yml
- group: auth
  href: https://artifacts.apis.io/aura-vision/security/aura-vision-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aura-vision-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://auravision.ai
- group: docs
  title: ''
  type: APIReference
  url: https://auravision.ai/api
- group: start
  title: ''
  type: GettingStarted
  url: https://auravision.ai/api/quickstart
- group: auth
  title: ''
  type: Authentication
  url: https://auravision.ai/api/authentication
- group: design
  title: ''
  type: Errors
  url: https://auravision.ai/api/errors
- group: operate
  title: ''
  type: FAQ
  url: https://auravision.ai/api/faq
- group: company
  title: ''
  type: Blog
  url: https://auravision.ai/blog
- group: company
  title: ''
  type: Newsroom
  url: https://auravision.ai/press
- group: company
  title: ''
  type: About
  url: https://auravision.ai/about
- group: commercial
  title: ''
  type: Pricing
  url: https://auravision.ai/pricing
- group: operate
  title: ''
  type: Contact
  url: https://auravision.ai/contact
- group: other
  title: ''
  type: KnowledgeBase
  url: https://auravision.ai/knowledge
- group: operate
  title: ''
  type: Support
  url: https://support.auravision.ai/portal/en/home
- group: operate
  title: ''
  type: StatusPage
  url: https://status.auravision.ai/
- group: auth
  title: ''
  type: Security
  url: https://auravision.ai/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://auravision.ai/privacy
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://auravision.ai/product-privacy
- group: commercial
  title: ''
  type: DataProcessingAgreement
  url: https://auravision.ai/data-processing-addendum
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/auravisionlabs
created: '2026-12-09'
description: Aura Vision is a London-based retail analytics company, founded in 2017 by University of Southampton computer vision PhDs and a Y Combinator (W19) alumnus, that turns retailers' existing in-store security cameras into an AI analyst. It measures footfall, capture rate, conversion, dwell, occupancy and visitor demographics without new sensors or personal data, and offers an API giving programmatic access to the visitor analytics behind its dashboards.
image: https://auravision.ai/og-default.jpg
layout: provider
modified: '2026-12-09'
name: Aura Vision
nav: Providers
network: true
overview: 'Aura Vision is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Retail Analytics, Computer Vision, Artificial Intelligence, and Footfall Counting.


  Aura Vision''s developer surface includes authentication, API reference, getting-started guide, FAQ, engineering blog, pricing, support, and 23 more developer resources.'
plans:
- name: Aura Vision Plans Pricing
  plan_count: 3
  slug: aura-vision-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 0
  name: Aura Vision Rate Limits
  slug: aura-vision-rate-limits
score:
  band: thin
  composite: 31.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.84
      facet: regulatory
      mean: 15.1
      score: 20.7
      weight: 0.15
    base: 30.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.44
  coverage:
    artifact_dirs: 16
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 46.5
    discoverability: 75.0
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Aura Vision Authentication
  slug: aura-vision-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Aura Vision Domain Security
  slug: aura-vision-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: aura-vision
tags:
- Company
- Retail Analytics
- Computer Vision
- Artificial Intelligence
- Footfall Counting
- In-Store Analytics
- Video Analytics
website: https://auravision.ai
---
