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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-11-28'
api_count: 1
apis:
- description: Public procurement data API (access gated behind payment/authentication)
  name: TenderGap API
  slug: tendergap-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/tendergap-com/hosts/tendergap-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tendergap-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/tendergap-com/security/tendergap-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tendergap-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tendergap.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tendergap.com/impressum/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tendergap.com/impressum/privacy
- group: other
  title: ''
  type: CancellationPolicy
  url: https://tendergap.com/impressum/cancellation
- group: docs
  title: ''
  type: APIReference
  url: https://tendergap.com/v1/feeds/
created: '2026-11-26'
description: TenderGap provides a data platform that aggregates and visualizes public procurement and tender information across multiple European countries. It offers searchable competitor maps, company records, and price feeds, updating daily with dated and stamped data. Users can access sector‑specific insights without needing to register, paying via card for on‑demand reports. The service emphasizes transparency in public contracts, helping consultants, suppliers, and analysts understand who wins bids and why.
layout: provider
modified: '2026-11-26'
name: TenderGap
nav: Providers
network: true
overview: 'TenderGap is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Procurement, Data, Analytics, Europe, and Transparency.


  TenderGap''s developer surface includes API reference and 6 more developer resources.'
random_paper: 18
score:
  band: minimal
  composite: 9.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    base: 10.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.8
  coverage:
    artifact_dirs: 9
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 6.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.1
    discoverability: 60.7
    operational_transparency: 0.0
  previous_composite: 3.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: TenderGap Domain Security
  slug: tendergap-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: tendergap-com
tags:
- Procurement
- Data
- Analytics
- Europe
- Transparency
- Competitions
website: https://tendergap.com/
---
