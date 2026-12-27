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
- description: SOAP WSDL service for issue tracking, sourced from Bitcliq GitHub repository fishackathon2016.
  name: Bitcliq Issues Service
  slug: bitcliq-issues-service
artifact_total: 2
common:
- group: company
  title: ''
  type: Blog
  url: https://www.bitcliq.com/en/news/
- group: other
  href: https://artifacts.apis.io/bitcliq/wsdl/bitcliq-issues.wsdl
  title: ''
  type: WSDL
  url: wsdl/bitcliq-issues.wsdl
- group: other
  href: https://artifacts.apis.io/bitcliq/hosts/bitcliq-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bitcliq-hosts.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Bitcliq
- group: auth
  href: https://artifacts.apis.io/bitcliq/security/bitcliq-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bitcliq-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.bitcliq.com
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://equityzen.com/company/bitcliq
  reason: no-developer-program
  state: none
created: '2026-09-28'
description: Bitcliq Technologies is a Portuguese software company that develops innovative digital solutions for the transport, fisheries and agri‑food industries. Their platform enables smarter food chains through real‑time data integration, traceability, and operational management for fleets and packaging. Bitcliq offers products such as Big Eye Smart Fishing and Lota Digital, serving national and international clients with cloud‑based services.
layout: provider
modified: '2026-10-06'
name: Bitcliq
nav: Providers
network: true
overview: 'Bitcliq is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Software, Agrifood, Fisheries, and Transport.


  Bitcliq''s developer surface includes engineering blog and 5 more developer resources.'
random_paper: 24
score:
  band: minimal
  composite: 4.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 6.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.34
  coverage:
    artifact_dirs: 10
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 53.6
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - portugal
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 4.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bitcliq/bitcliq-2026-10-11T102415.png
security:
- kind: domain-security
  name: Bitcliq Domain Security
  slug: bitcliq-domain-security
  summary_line: TLSv1.2 · DMARC
slug: bitcliq
tags:
- Company
- Software
- Agrifood
- Fisheries
- Transport
website: https://www.bitcliq.com
---
