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
  href: https://artifacts.apis.io/medibillsaver-com/hosts/medibillsaver-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/medibillsaver-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/medibillsaver-com/vendors/medibillsaver-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/medibillsaver-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/medibillsaver-com/security/medibillsaver-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/medibillsaver-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.medibillsaver.com/
- group: company
  title: ''
  type: Blog
  url: https://lootcastpuff.com/medibill-saver-joy-over-profit/
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/DGOnlineCode/medibill-saver-open-data
coverage:
  checked: '2026-11-18'
  detail: The service shut down in September 2026 and no API documentation or contracts are available.
  evidence:
  - status: 200
    url: https://www.medibillsaver.com/
  reason: defunct
  state: none
created: '2026-11-18'
description: MediBill Saver was a service that checked medical bills against public federal price data and drafted dispute letters for consumers. It operated from April to September 2026 before shutting down. The site now provides a free template letter for requesting itemized statements under HIPAA regulations, and includes background information about its closure.
layout: provider
modified: '2026-11-18'
name: MediBill Saver
nav: Providers
network: true
overview: 'MediBill Saver is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Healthcare, Billing, Consumer, HIPAA, and Closed.


  MediBill Saver''s developer surface includes engineering blog and 5 more developer resources.'
random_paper: 23
score:
  band: minimal
  composite: 3.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.54
      facet: regulatory
      mean: 12.1
      score: 1.8
      weight: 0.15
    base: 5.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.78
  coverage:
    artifact_dirs: 9
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 1.2
    discoverability: 44.6
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 3.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/medibillsaver-com/medibillsaver-com-2026-12-08T230545.png
security:
- kind: domain-security
  name: MediBill Saver Domain Security
  slug: medibillsaver-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: medibillsaver-com
tags:
- Healthcare
- Billing
- Consumer
- HIPAA
- Closed
website: https://www.medibillsaver.com/
---
