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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/worldly-pro/hosts/worldly-pro-hosts.yml
  title: ''
  type: Hosts
  url: hosts/worldly-pro-hosts.yml
- group: other
  href: https://artifacts.apis.io/worldly-pro/vendors/worldly-pro-vendors.yml
  title: ''
  type: Vendors
  url: vendors/worldly-pro-vendors.yml
- group: auth
  href: https://artifacts.apis.io/worldly-pro/security/worldly-pro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/worldly-pro-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://worldly.pro/
- group: docs
  title: ''
  type: Documentation
  url: https://worldly.pro/guides/
- group: docs
  title: ''
  type: APIReference
  url: https://worldly.pro/calculators/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://worldly.pro/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://worldly.pro/terms/
coverage:
  checked: '2026-11-29'
  detail: Documentation pages are JavaScript-rendered shells with no machine‑readable specs
  evidence:
  - status: 200
    url: https://worldly.pro/guides/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-28'
description: Klar provides free, bilingual financial and business calculators that help users understand personal finance decisions, business costs, taxes, and employment calculations. The site offers clear, transparent tools and editorial guides, emphasizing accuracy, openness, and no hidden assumptions.
layout: provider
modified: '2026-11-28'
name: Klar
nav: Providers
network: true
overview: 'Klar is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Calculators, Transparency, and Personal Finance.


  Klar''s developer surface includes documentation, API reference, and 6 more developer resources.'
random_paper: 3
score:
  band: minimal
  composite: 9.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 10.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.24
  coverage:
    artifact_dirs: 7
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 35.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Klar Domain Security
  slug: worldly-pro-domain-security
  summary_line: TLSv1.3 · DMARC
slug: worldly-pro
tags:
- Finance
- Calculators
- Transparency
- Personal Finance
website: https://worldly.pro/
---
