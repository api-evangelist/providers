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
- group: start
  title: ''
  type: SignUp
  url: https://eridan.io/sign-up-for-updates/
- group: company
  title: ''
  type: Blog
  url: https://eridan.io/blog/
- group: other
  href: https://artifacts.apis.io/eridan/hosts/eridan-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/eridan-hosts.yml
- group: other
  href: https://artifacts.apis.io/eridan/vendors/eridan-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/eridan-vendors.yml
- group: auth
  href: https://artifacts.apis.io/eridan/security/eridan-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eridan-domain-security.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://eridan.io/privacy/
- group: docs
  title: ''
  type: Documentation
  url: https://eridan.io/technology/
- group: operate
  title: ''
  type: Support
  url: https://eridan.io/contact-us/
- group: company
  title: ''
  type: Website
  url: https://eridan.io/
coverage:
  checked: '2026-12-21'
  detail: Attempted to fetch OpenAPI spec at https://api.eridan.io/openapi.json but received no response (HTTP 000)
  evidence:
  - status: '000'
    url: https://api.eridan.io/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-01'
description: Eridan is a provider of world’s first all‑digital, polar‑modulation based radio solutions that enable private 5G networks. Their fully digital radio units, featuring the proprietary Ultra‑Clean Signal™ technology, are engineered for AI‑driven, high‑demand applications, delivering up to five times less power consumption than legacy systems while providing breakthrough spectral efficiency and coverage. Based in Sunnyvale, CA, Eridan focuses on reducing operational expenditures and accelerating ROI for enterprises deploying private 5G, offering radios, solutions, and technology services to simplify deployment and operation.
image: https://eridan.io/wp-content/uploads/2026/05/ultra-clean-signal_wht.svg
layout: provider
modified: '2026-12-01'
name: Eridan
nav: Providers
network: true
overview: 'Eridan is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Telecommunications, Radio, Private 5G, and Artificial Intelligence.


  Eridan''s developer surface includes signup flow, engineering blog, documentation, support, and 5 more developer resources.'
random_paper: 27
score:
  band: minimal
  composite: 9.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.34
      facet: regulatory
      mean: 20.4
      score: 4.8
      weight: 0.15
    base: 11.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.56
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 8.7
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 0.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Eridan Domain Security
  slug: eridan-domain-security
  summary_line: TLSv1.3 · DMARC
slug: eridan
tags:
- Company
- Telecommunications
- Radio
- Private 5G
- Artificial Intelligence
website: https://eridan.io/
---
