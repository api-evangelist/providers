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
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/liquid-energy/llms/liquid-energy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/liquid-energy-llms.txt
- group: other
  href: https://artifacts.apis.io/liquid-energy/hosts/liquid-energy-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/liquid-energy-hosts.yml
- group: other
  href: https://artifacts.apis.io/liquid-energy/vendors/liquid-energy-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/liquid-energy-vendors.yml
- group: auth
  href: https://artifacts.apis.io/liquid-energy/security/liquid-energy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/liquid-energy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.liquidenergy.world
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.liquidenergy.world/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.liquidenergy.world/privacy.html
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/11097415/
- group: other
  title: ''
  type: X
  url: https://x.com/_liquidenergy
- group: other
  title: ''
  type: Email
  url: mailto:saj@liquidenergy.world
created: '2026-12-23'
description: 'Liquid Energy (Liquid Energy Canada Inc., Kitchener, Ontario) is a Y Combinator-backed company that builds NanoDC (Nano Datacentres): factory-built, off-grid AI compute units that carry their own solar power and storage, unfold on site and sell AI inference to companies of every size, sending tokens out over satellite. Solar in, tokens out. The company publishes no public API, developer documentation, pricing or product specifications; contact is by email for inference capacity, hosting or partnership.'
image: https://www.liquidenergy.world/og-image.jpg
layout: provider
modified: '2026-12-23'
name: Liquid Energy
nav: Providers
network: true
overview: Liquid Energy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Inference, Data Center, Solar Energy, and Off-Grid Compute.
plans:
- name: Liquid Energy Plans Pricing
  plan_count: 0
  slug: liquid-energy-plans-pricing
random_paper: 23
score:
  band: minimal
  composite: 8.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.96
      facet: regulatory
      mean: 13.2
      score: 6.8
      weight: 0.15
    base: 8.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.98
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 6.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Liquid Energy Domain Security
  slug: liquid-energy-domain-security
  summary_line: TLSv1.3 · HSTS
slug: liquid-energy
tags:
- Company
- Inference
- Data Center
- Solar Energy
- Off-Grid Compute
- Artificial Intelligence
- Y Combinator
website: https://www.liquidenergy.world
---
