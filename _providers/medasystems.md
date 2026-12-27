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
api_count: 1
apis:
- description: API for MedaSystems platform, documented at developer portal.
  name: MedaSystems API
  slug: medasystems-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/medasystems/well-known/medasystems-get-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/medasystems-get-security.txt
- group: agent
  href: https://artifacts.apis.io/medasystems/well-known/medasystems-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/medasystems-well-known.yml
- group: other
  href: https://artifacts.apis.io/medasystems/hosts/medasystems-hosts.yml
  title: ''
  type: Hosts
  url: hosts/medasystems-hosts.yml
- group: other
  href: https://artifacts.apis.io/medasystems/vendors/medasystems-vendors.yml
  title: ''
  type: Vendors
  url: vendors/medasystems-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://medasystems.com/terms
- group: auth
  title: ''
  type: Security
  url: https://medasystems.com/news/category/Security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://medasystems.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://medasystems.com/news
- group: company
  title: ''
  type: Blog
  url: https://medasystems.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://dev.medasystems.com/
- group: auth
  href: https://artifacts.apis.io/medasystems/security/medasystems-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/medasystems-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/medasystems/security/medasystems-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/medasystems-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://medasystems.com/
coverage:
  checked: '2026-12-16'
  detail: Developer portal at https://dev.medasystems.com/ returns HTML shells for /openapi.json and other spec URLs, providing no machine‑readable contract.
  evidence:
  - status: 200
    url: https://dev.medasystems.com/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-15'
description: MedaSystems provides a cloud‑based platform that automates expanded access, post‑trial access, and investigator‑initiated study workflows for pharmaceutical manufacturers and CROs. Founded in 2021 in Silicon Valley, the company connects physicians, sponsors, and regulators to streamline pre‑approval medicine requests, capture real‑world data, and ensure compliance across 78 countries. The platform supports over 190,000 interactions, serving 900 healthcare institutions worldwide, and is backed by investors such as Young Sohn of Veeva Systems and Nina Capital.
image: http://static1.squarespace.com/static/6af778f5671a2c2525dddad7/t/6af77946671a2c2525ddf814/1617160715094/Group+24.png?format=1500w
layout: provider
modified: '2026-12-15'
name: MedaSystems
nav: Providers
network: true
overview: 'MedaSystems is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Biotechnology, Clinical Trials, and Software-as-a-Service.


  MedaSystems'' developer surface includes engineering blog, documentation, and 11 more developer resources.'
random_paper: 39
score:
  band: emerging
  composite: 15.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.64
      facet: regulatory
      mean: 12.1
      score: 16.4
      weight: 0.15
    base: 15.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.84
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 69.6
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 16.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: MedaSystems Domain Security
  slug: medasystems-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: MedaSystems Trust Center
  slug: medasystems-trust-center
  summary_line: trust center published
slug: medasystems
tags:
- Company
- Healthcare
- Biotechnology
- Clinical Trials
- Software-as-a-Service
website: https://medasystems.com/
---
