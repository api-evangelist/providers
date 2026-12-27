---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/bolo-ai/hosts/bolo-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bolo-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/bolo-ai/vendors/bolo-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bolo-ai-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.bolo.ai/
- group: auth
  href: https://artifacts.apis.io/bolo-ai/security/bolo-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bolo-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bolo.ai
- group: company
  title: ''
  type: Blog
  url: https://bolo.ai/blog
- group: docs
  title: ''
  type: Documentation
  url: https://bolo.ai/about-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bolo.ai/privacy-policy
- group: other
  href: https://artifacts.apis.io/bolo-ai/privacy/bolo-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bolo-ai-privacy-policy.yml
coverage:
  checked: '2026-10-02'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found at api.bolo.ai or bolo.ai.
  evidence:
  - status: 0
    url: https://api.bolo.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-02'
description: Bolo.ai provides a context layer that enables agentic AI to work effectively in heavy industry. By embedding directly into existing industrial software and workflows, Bolo captures operational data and institutional knowledge, ensuring AI models have reliable, domain‑specific context. This platform helps preserve expertise, improve safety, and accelerate decision‑making across sectors such as energy, manufacturing, and infrastructure.
layout: provider
modified: '2026-10-02'
name: Bolo.ai
nav: Providers
network: true
overview: 'Bolo.ai is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Industrial, Data, and Context.


  Bolo.ai''s developer surface includes engineering blog, documentation, and 7 more developer resources.'
random_paper: 35
score:
  band: minimal
  composite: 10.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.63
      facet: regulatory
      mean: 15.1
      score: 10.9
      weight: 0.15
    base: 10.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.97
  coverage:
    artifact_dirs: 10
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 44.6
    operational_transparency: 0.0
  previous_composite: 10.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bolo-ai/bolo-ai-2026-11-03T122141.png
security:
- kind: domain-security
  name: Bolo.ai Domain Security
  slug: bolo-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: bolo-ai
tags:
- Company
- Artificial Intelligence
- Industrial
- Data
- Context
website: https://bolo.ai
---
