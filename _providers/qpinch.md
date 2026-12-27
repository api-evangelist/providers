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
  href: https://artifacts.apis.io/qpinch/hosts/qpinch-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/qpinch-hosts.yml
- group: other
  href: https://artifacts.apis.io/qpinch/vendors/qpinch-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/qpinch-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://qpinch.com/terms-of-use?hsLang=en
- group: start
  title: ''
  type: SignUp
  url: https://qpinch.com/register-as-a-supplier
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://qpinch.com/privacy-policy?hsLang=en
- group: company
  title: ''
  type: Blog
  url: https://qpinch.com/blog
- group: auth
  href: https://artifacts.apis.io/qpinch/security/qpinch-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/qpinch-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://qpinch.com
coverage:
  checked: '2026-12-20'
  detail: Qpinch provides hardware and energy solutions without a public API.
  evidence:
  - status: 200
    url: https://qpinch.com
  reason: not-a-software-company
  state: none
created: '2026-12-20'
description: Qpinch provides carbon‑neutral energy solutions by converting waste heat from industrial processes into usable heat without electricity consumption. Their patented QHT (Qpinch Heat Transformer) technology enables refineries, petrochemical plants, food‑and‑beverage manufacturers, and other heavy‑industry sectors to lower emissions and operating costs. The company offers simulation tools for business‑case analysis and promotes sustainable practices across the energy value chain.
image: https://qpinch.com/hubfs/QHT%20Header-1.jpg
layout: provider
modified: '2026-12-20'
name: Qpinch
nav: Providers
network: true
overview: 'Qpinch is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Sustainability, Industrial, and Heat Recovery.


  Qpinch''s developer surface includes signup flow, engineering blog, and 6 more developer resources.'
random_paper: 3
score:
  band: minimal
  composite: 10.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 13.2
      score: 8.1
      weight: 0.15
    base: 10.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.06
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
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
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Qpinch Domain Security
  slug: qpinch-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: qpinch
tags:
- Company
- Energy
- Sustainability
- Industrial
- Heat Recovery
website: https://qpinch.com
---
