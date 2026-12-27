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
  href: https://artifacts.apis.io/broadpeak/hosts/broadpeak-hosts.yml
  title: ''
  type: Hosts
  url: hosts/broadpeak-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://broadpeak.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://broadpeak.com/terms-of-use
- group: operate
  title: ''
  type: Contact
  url: https://broadpeak.com/contact
coverage:
  checked: '2026-11-30'
  detail: BroadPeak Investment Group provides private equity services and does not expose a software API.
  evidence:
  - status: 200
    url: https://broadpeak.com
  reason: not-a-software-company
  state: none
created: '2026-11-29'
description: Broadpeak Investment Group is a private equity and family office investment firm that partners with founder‑led and family‑owned businesses globally. With over 50 years of combined entrepreneurial and investment expertise, Broadpeak provides capital, operational support, and a long‑term horizon across sectors such as franchise retail, real estate, technology, supply chain, and mobility. The firm seeks both controlling and minority equity positions, offering hands‑on partnership to help scale companies worldwide.
layout: provider
modified: '2026-11-29'
name: Broadpeak
nav: Providers
network: true
overview: Broadpeak is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Private Equity, Investment, Founder Led, and Global.
random_paper: 17
score:
  band: minimal
  composite: 7.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.53
      facet: regulatory
      mean: 15.1
      score: 11.6
      weight: 0.15
    base: 7.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.34
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - global
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: no_resolvable_host
  previous_composite: 7.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Broadpeak Domain Security
  slug: broadpeak-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: broadpeak
tags:
- Company
- Private Equity
- Investment
- Founder Led
- Global
---
