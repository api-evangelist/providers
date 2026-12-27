---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: OAuth-protected Model Context Protocol resource advertised by the OAuth 2.0 protected-resource metadata at https://console.alphawatch.ai/.well-known/oauth-protected-resource (resource https://console.
  name: Alphawatch AI MCP Server
  slug: alphawatch-ai-mcp
artifact_total: 6
common:
- group: auth
  href: https://artifacts.apis.io/alphawatch-ai/authentication/alphawatch-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/alphawatch-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/alphawatch-ai/scopes/alphawatch-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/alphawatch-ai-scopes.yml
- group: agent
  href: https://artifacts.apis.io/alphawatch-ai/well-known/alphawatch-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/alphawatch-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/alphawatch-ai/hosts/alphawatch-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/alphawatch-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/alphawatch-ai/vendors/alphawatch-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/alphawatch-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/alphawatch-ai/security/alphawatch-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/alphawatch-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.alphawatch.ai/
- group: operate
  title: ''
  type: Contact
  url: https://www.alphawatch.ai/contact
- group: start
  title: ''
  type: Login
  url: https://app.alphawatch.ai/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.alphawatch.ai/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/alphawatch-ai
- group: other
  title: ''
  type: YCombinator
  url: https://www.ycombinator.com/companies/alphawatch-ai
created: '2026-12-09'
description: 'Alphawatch AI is a Y Combinator (W23) company founded in 2023 by Jackson Chen. It describes itself as a data layer for modern builders: it delivers structured data gathered from sources across the web, used to enrich leads, automate sourcing, monitor competitors and power products. It began as an AI research assistant for hedge funds and financial analysts. Its website at alphawatch.ai is a minimal JavaScript page with a contact form, a web app at app.alphawatch.ai that requires login, and a Vanta-hosted trust center. It publishes no public API documentation.'
image: https://www.alphawatch.ai/images/logo_only_bw.svg
layout: provider
modified: '2026-12-09'
name: Alphawatch AI
nav: Providers
network: true
overview: 'Alphawatch AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Data Enrichment, Web Data, and Financial Research.


  Alphawatch AI''s developer surface includes authentication and 11 more developer resources.'
plans:
- name: Alphawatch AI Plans Pricing
  plan_count: 0
  slug: alphawatch-ai-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 0
  name: Alphawatch AI Rate Limits
  slug: alphawatch-ai-rate-limits
scopes:
- name: Alphawatch AI Scopes
  scope_count: 5
  slug: alphawatch-ai-scopes
  summary_line: 5 scopes
score:
  band: emerging
  composite: 13.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.62
      facet: regulatory
      mean: 17.9
      score: 22.0
      weight: 0.15
    base: 12.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.17
  coverage:
    artifact_dirs: 12
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 68.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 22.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Alphawatch AI Authentication
  slug: alphawatch-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Alphawatch AI Domain Security
  slug: alphawatch-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: alphawatch-ai
tags:
- Company
- Artificial Intelligence
- Data Enrichment
- Web Data
- Financial Research
- Generative AI
- Y Combinator
website: https://www.alphawatch.ai/
---
