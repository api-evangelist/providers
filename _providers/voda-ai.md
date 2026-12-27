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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public website provides product information but no machine‑readable API specification was found.
  name: VODA.ai API
  slug: vodaai-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/voda-ai/llms/voda-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/voda-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/voda-ai/well-known/voda-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/voda-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/voda-ai/hosts/voda-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/voda-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/voda-ai/vendors/voda-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/voda-ai-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://voda.ai/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://voda.ai/pricing/
- group: other
  title: ''
  type: Leadership
  url: https://voda.ai/management/
- group: company
  title: ''
  type: Blog
  url: https://voda.ai/blog/
- group: auth
  href: https://artifacts.apis.io/voda-ai/security/voda-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/voda-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://voda.ai
created: '2026-12-24'
description: VODA.ai provides AI‑driven decision support software for water utilities, helping them predict pipe and meter risks, prioritize capital investments, protect revenue, and improve operational planning. The platform offers risk analytics, asset management tools, and a conversational Advisor to guide water professionals in making defensible infrastructure decisions.
image: https://voda.ai/wp-content/uploads/2026/05/VODA.ai-logo-for-social-share.jpg
layout: provider
modified: '2026-12-24'
name: VODA.ai
nav: Providers
network: true
overview: 'VODA.ai is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Water, Artificial Intelligence, Decision Support, Utilities, and Asset Management.


  VODA.ai''s developer surface includes pricing, engineering blog, and 8 more developer resources.'
random_paper: 33
score:
  band: minimal
  composite: 10.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.28
      facet: regulatory
      mean: 13.2
      score: 4.7
      weight: 0.15
    base: 11.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.27
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 76.8
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 4.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: VODA.ai Domain Security
  slug: voda-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: voda-ai
tags:
- Water
- Artificial Intelligence
- Decision Support
- Utilities
- Asset Management
- Company
website: https://voda.ai
---
