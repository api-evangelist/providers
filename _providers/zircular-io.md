---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
- group: commercial
  href: https://artifacts.apis.io/zircular-io/plans/zircular-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zircular-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/zircular-io/llms/zircular-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zircular-io-llms.txt
- group: other
  href: https://artifacts.apis.io/zircular-io/hosts/zircular-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/zircular-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/zircular-io/vendors/zircular-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/zircular-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://zircular.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://zircular.io/privacy
- group: auth
  href: https://artifacts.apis.io/zircular-io/security/zircular-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zircular-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://zircular.io/
- group: docs
  title: ''
  type: Documentation
  url: https://zircular.io/framework
- group: commercial
  title: ''
  type: Pricing
  url: https://zircular.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://zircular.io/login
- group: operate
  title: ''
  type: Support
  url: https://zircular.io/cases
created: '2026-11-29'
description: źlab is an applied research lab focused on evidence‑governed decision‑making for physical assets. It helps organizations prioritize actions across manufacturing, real‑estate, energy, data‑centers and healthcare by reading evidence, identifying the variables that truly drive outcomes, and recommending what to fund, defer or act on before capital moves. The lab’s first product provides a disciplined framework to ensure decisions are defensible and evidence‑backed, reducing risk and improving resource allocation across complex operations.
image: https://zircular.io/opengraph-image?cbab13cf9c5f3659
layout: provider
modified: '2026-11-29'
name: źlab
nav: Providers
network: true
overview: 'źlab is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Decision Governance, Evidence Standards, Energy Measurement, Critical Materials, and Rare Earth Separation.


  źlab''s developer surface includes documentation, pricing, signup flow, support, and 8 more developer resources.'
plans:
- name: źlab Plans Pricing
  plan_count: 1
  slug: zircular-io-plans-pricing
random_paper: 17
score:
  band: emerging
  composite: 18.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.9
      facet: regulatory
      mean: 13.2
      score: 7.2
      weight: 0.15
    base: 18.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.08
  coverage:
    artifact_dirs: 9
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 7.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: źlab Domain Security
  slug: zircular-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: zircular-io
tags:
- Decision Governance
- Evidence Standards
- Energy Measurement
- Critical Materials
- Rare Earth Separation
website: https://zircular.io/
---
