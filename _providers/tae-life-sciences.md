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
  href: https://artifacts.apis.io/tae-life-sciences/hosts/tae-life-sciences-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tae-life-sciences-hosts.yml
- group: other
  href: https://artifacts.apis.io/tae-life-sciences/vendors/tae-life-sciences-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/tae-life-sciences-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://taelifesciences.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://taelifesciences.com/company/news/
- group: company
  title: ''
  type: Blog
  url: https://taelifesciences.com/company/blog/
- group: auth
  href: https://artifacts.apis.io/tae-life-sciences/security/tae-life-sciences-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tae-life-sciences-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://taelifesciences.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://taelifesciences.com/
  - status: 200
    url: https://www.nasdaqprivatemarket.com/
  reason: no-developer-program
  state: none
created: '2026-12-22'
description: TAE Life Sciences is a biotechnology company focused on biologically‑targeted radiation therapy, developing novel Boron Neutron Capture Therapy (BNCT) treatments for difficult‑to‑treat cancers. The firm aims to provide both targeted boron drugs and neutron beam systems, advancing a paradigm shift in cancer care to improve patient outcomes.
layout: provider
modified: '2026-12-22'
name: TAE Life Sciences
nav: Providers
network: true
overview: 'TAE Life Sciences is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Cancer, Radiotherapy, and BNCT.


  TAE Life Sciences'' developer surface includes engineering blog and 6 more developer resources.'
random_paper: 25
score:
  band: minimal
  composite: 5.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 6.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.42
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 46.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: TAE Life Sciences Domain Security
  slug: tae-life-sciences-domain-security
  summary_line: TLSv1.3 · DMARC
slug: tae-life-sciences
tags:
- Company
- Biotechnology
- Cancer
- Radiotherapy
- BNCT
website: https://taelifesciences.com/
---
