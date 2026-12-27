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
  href: https://artifacts.apis.io/lincotek/hosts/lincotek-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lincotek-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lincotek.com/group/privacy-policy-on-subscription-to-newsletter/
- group: company
  title: ''
  type: Newsroom
  url: https://www.lincotek.com/group/news/
- group: company
  title: ''
  type: Blog
  url: https://www.lincotek.com/medical/blog/
- group: auth
  href: https://artifacts.apis.io/lincotek/security/lincotek-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lincotek-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.lincotek.com/
coverage:
  checked: '2026-12-06'
  detail: Lincotek provides industrial coating services and does not expose a software API.
  evidence:
  - status: 200
    url: https://www.lincotek.com/
  reason: not-a-software-company
  state: none
created: '2026-12-05'
description: Lincotek is a global solution provider delivering fully integrated services for the medical, aerospace, energy sectors, and manufacturing industrial coating equipment. Founded in Italy in 1973, the group operates across Europe, North America and Asia‑Pacific with 18 facilities and over 1,800 employees. It offers surface‑solutions, medical devices, and equipment divisions, and holds ISO/IEC 27001 certification and FDA 510(k) clearances for its products.
image: https://www.lincotek.com/wp-content/uploads/2025/01/Divisioni.png
layout: provider
modified: '2026-12-05'
name: Lincotek
nav: Providers
network: true
overview: 'Lincotek is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Medical, Aerospace, Energy, Industrial Coating Equipment, and 3D Printing.


  Lincotek''s developer surface includes engineering blog and 5 more developer resources.'
random_paper: 17
score:
  band: minimal
  composite: 6.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.09
      facet: regulatory
      mean: 13.2
      score: 5.9
      weight: 0.15
    base: 7.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.07
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lincotek/lincotek-2026-12-08T224747.png
security:
- kind: domain-security
  name: Lincotek Domain Security
  slug: lincotek-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: lincotek
tags:
- Medical
- Aerospace
- Energy
- Industrial Coating Equipment
- 3D Printing
- Surface Solutions
website: https://www.lincotek.com/
---
