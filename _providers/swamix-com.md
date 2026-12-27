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
  href: https://artifacts.apis.io/swamix-com/hosts/swamix-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/swamix-com-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://swamix.com/privacy
- group: auth
  href: https://artifacts.apis.io/swamix-com/security/swamix-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/swamix-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://swamix.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://swamix.com/
- group: company
  title: ''
  type: Blog
  url: https://swamix.com/blog/
coverage:
  checked: '2026-11-25'
  detail: No machine‑readable API specification (OpenAPI/AsyncAPI/GraphQL) was found on the provider's API host.
  evidence:
  - status: 308
    url: http://api.swamix.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-25'
description: Swamix Global AI Solutions provides AI context‑compression and optimization services for multi‑turn agentic workflows. Their platform reduces token usage, improves cache hit rates, and lowers API costs for teams using Claude, OpenAI, and other large models. They offer subscription tiers from $69/month to enterprise caps, with a 30% managed fee on AI spend, and provide free MIT‑licensed audit tools.
image: https://swamix.com/materials/social-preview.webp
layout: provider
modified: '2026-11-25'
name: Swamix Global AI Solutions
nav: Providers
network: true
overview: 'Swamix Global AI Solutions is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Context Compression, Optimization, Subscription, and Enterprise.


  Swamix Global AI Solutions'' developer surface includes pricing, engineering blog, and 4 more developer resources.'
random_paper: 29
score:
  band: minimal
  composite: 7.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.59
      facet: regulatory
      mean: 15.1
      score: 4.5
      weight: 0.15
    base: 8.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.09
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Swamix Global AI Solutions Domain Security
  slug: swamix-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: swamix-com
tags:
- Artificial Intelligence
- Context Compression
- Optimization
- Subscription
- Enterprise
website: https://swamix.com/
---
