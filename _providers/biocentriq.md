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
- group: company
  title: ''
  type: BlogRSS
  url: https://madescientific.com/news/rss.xml
- group: other
  href: https://artifacts.apis.io/biocentriq/hosts/biocentriq-hosts.yml
  title: ''
  type: Hosts
  url: hosts/biocentriq-hosts.yml
- group: other
  href: https://artifacts.apis.io/biocentriq/vendors/biocentriq-vendors.yml
  title: ''
  type: Vendors
  url: vendors/biocentriq-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://madescientific.com/news
- group: auth
  href: https://artifacts.apis.io/biocentriq/security/biocentriq-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/biocentriq-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://madescientific.com/
- group: docs
  title: ''
  type: Documentation
  url: https://madescientific.com/about
- group: operate
  title: ''
  type: Contact
  url: https://madescientific.com/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://madescientific.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://madescientific.com/terms-of-use
coverage:
  checked: '2026-09-28'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract was discovered on the API host.
  evidence:
  - status: 0
    url: https://api.madescientific.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-09-28'
description: Made Scientific, formerly BioCentriq, is a global cell therapy contract development and manufacturing organization (CDMO) based in New Jersey and part of GC Corporation. It offers end‑to‑end services including process development, GMP manufacturing, aseptic fill‑finish, quality control, regulatory consulting, and workforce development, supporting autologous and allogeneic cell therapies. The company rebranded in 2025 to reflect its expanded capabilities and global reach, providing flexible partnership models for biotech innovators.
layout: provider
modified: '2026-10-06'
name: BioCentriq
nav: Providers
network: true
overview: 'BioCentriq is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Cell Therapy, CDMO, Biotechnology, Manufacturing, and USA.


  BioCentriq''s developer surface includes documentation and 9 more developer resources.'
random_paper: 32
score:
  band: minimal
  composite: 9.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 9.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.08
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
    developer_ergonomics: 9.3
    discoverability: 46.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 9.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/biocentriq/biocentriq-2026-10-11T102254.png
security:
- kind: domain-security
  name: BioCentriq Domain Security
  slug: biocentriq-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: biocentriq
tags:
- Cell Therapy
- CDMO
- Biotechnology
- Manufacturing
- USA
website: https://madescientific.com/
---
