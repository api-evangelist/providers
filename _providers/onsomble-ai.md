---
access_model:
  confidence: medium
  label: Paid (free trial)
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: false
agent_readiness:
  band: human-only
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
    error_semantics: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/onsomble-ai/plans/onsomble-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/onsomble-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/onsomble-ai/changelog/onsomble-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/onsomble-ai-changelog.yml
- group: auth
  href: https://artifacts.apis.io/onsomble-ai/authentication/onsomble-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/onsomble-ai-authentication.yml
- group: agent
  href: https://artifacts.apis.io/onsomble-ai/llms/onsomble-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/onsomble-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/onsomble-ai/a2a/onsomble-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/onsomble-ai-a2a.yml
- group: other
  href: https://artifacts.apis.io/onsomble-ai/hosts/onsomble-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/onsomble-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/onsomble-ai/vendors/onsomble-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/onsomble-ai-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://app.onsomble.ai/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.onsomble.ai/changelog
- group: auth
  href: https://artifacts.apis.io/onsomble-ai/security/onsomble-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/onsomble-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://onsomble.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.onsomble.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.onsomble.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.onsomble.ai/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.onsomble.ai/guide
- group: company
  title: ''
  type: Blog
  url: https://www.onsomble.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.onsomble.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.onsomble.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.onsomble.ai/privacy
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/onsomble/workspace/onsomble-api
coverage:
  checked: '2026-11-20'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract was found at the provider's API host.
  evidence:
  - status: 404
    url: https://api.onsomble.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-19'
description: Onsomble provides AI-driven brand perception and visibility tools, allowing businesses to track how their brand is described across AI platforms, compare competitor mentions, and analyze citations and sources. The platform offers prompt tracking, competitor analysis, regional insights, model comparisons, and actionable recommendations, with a free 30‑day trial and paid plans for unlimited scans.
image: https://www.onsomble.ai/opengraph-image?1b677f27dba95a0e
layout: provider
modified: '2026-11-19'
name: Onsomble
nav: Providers
network: true
overview: 'Onsomble is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Brands, Visibility, Analytics, and Marketing.


  Onsomble''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, engineering blog, pricing, and 13 more developer resources.'
plans:
- name: Onsomble Plans Pricing
  plan_count: 4
  slug: onsomble-ai-plans-pricing
random_paper: 30
score:
  band: thin
  composite: 30.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 30.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.45
  coverage:
    artifact_dirs: 14
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 53.5
    discoverability: 55.4
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Onsomble Authentication
  slug: onsomble-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Onsomble Domain Security
  slug: onsomble-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: onsomble-ai
tags:
- Artificial Intelligence
- Brands
- Visibility
- Analytics
- Marketing
website: https://onsomble.ai/
---
