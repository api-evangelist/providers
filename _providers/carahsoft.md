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
- description: Partner-only integration surface advertised through the Carahsoft Developer Center covering accounts, quotes, orders, invoices, price lists, purchase orders, and resource distribution. Access requires
  name: Carahsoft Partner API
  slug: partner-api
artifact_total: 2
common:
- group: company
  title: ''
  type: Blog
  url: https://www.carahsoft.com/News
- group: auth
  href: https://artifacts.apis.io/carahsoft/security/carahsoft-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/carahsoft-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/carahsoft
- group: company
  title: ''
  type: Website
  url: https://www.carahsoft.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.carahsoft.com
- group: docs
  title: ''
  type: Documentation
  url: https://developer.carahsoft.com/
- group: other
  title: ''
  type: Contract Vehicles
  url: https://www.carahsoft.com/contracts
- group: operate
  title: ''
  type: Contact
  url: https://www.carahsoft.com/contact
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/carahsoft
created: '2026-05-11'
description: Carahsoft Technology Corp. is a master government IT solutions aggregator and distributor that resells software, cloud, and cybersecurity products from hundreds of technology vendors to U.S. federal, state, local, defense, intelligence, healthcare, and education customers across 220+ government contract vehicles. Carahsoft operates a partner-facing Developer Center that exposes partner integrations for accounts, quotes, orders, invoices, price lists, purchase orders, and resources; the underlying API is gated behind a partner account and is not a public REST API.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/carahsoft.png
layout: provider
modified: '2026-10-06'
name: Carahsoft
nav: Providers
network: true
overview: 'Carahsoft is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Government IT, Public Sector, Reseller, Distributor, and Procurement.


  Carahsoft''s developer surface includes engineering blog, documentation, and 7 more developer resources.'
random_paper: 35
score:
  band: minimal
  composite: 9.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.34
      facet: regulatory
      mean: 13.3
      score: 4.4
      weight: 0.15
    base: 10.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.18
  coverage:
    artifact_dirs: 6
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 57.1
    operational_transparency: 4.8
  previous_composite: 9.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 4.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/carahsoft/carahsoft-2026-06-20T173947.png
security:
- kind: domain-security
  name: Carahsoft Domain Security
  slug: carahsoft-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: carahsoft
tags:
- Government IT
- Public Sector
- Reseller
- Distributor
- Procurement
- Contract Vehicles
- Federal
- State and Local
website: https://www.carahsoft.com
---
