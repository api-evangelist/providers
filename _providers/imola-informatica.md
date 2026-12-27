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
  href: https://artifacts.apis.io/imola-informatica/hosts/imola-informatica-hosts.yml
  title: ''
  type: Hosts
  url: hosts/imola-informatica-hosts.yml
- group: build
  href: https://artifacts.apis.io/imola-informatica/packages/imola-informatica-packages.yml
  title: ''
  type: SDKs
  url: packages/imola-informatica-packages.yml
- group: build
  href: https://artifacts.apis.io/imola-informatica/packages/imola-informatica-packages.yml
  title: ''
  type: Packages
  url: packages/imola-informatica-packages.yml
- group: auth
  href: https://artifacts.apis.io/imola-informatica/security/imola-informatica-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/imola-informatica-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://imolainformatica.it/
- group: company
  title: ''
  type: Blog
  url: https://blog.imolainformatica.it/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://blog.imolainformatica.it/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://imolainformatica.it/note-legali/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/imolainformatica
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/imola-informatica
coverage:
  checked: '2026-11-24'
  detail: Imola Informatica is an IT consultancy whose site and blog describe consulting services only; no API, docs host or contract exists, the advertised proxy.imolainformatica.it/mcp answers 403 to anonymous and control requests alike, and the GitHub org holds only forks and Maven tooling.
  evidence:
  - status: 200
    url: https://blog.imolainformatica.it/
  - status: 403
    url: https://proxy.imolainformatica.it/mcp
  - status: 403
    url: https://imolainformatica.it/openapi.json
  reason: no-developer-program
  state: none
created: '2026-11-24'
description: Imola Informatica is an Italian IT consulting company (Imola, Emilia-Romagna) working on enterprise software architecture, DevOps, Internal Developer Platforms, Infrastructure as Code, Architecture as Code and API management for large organizations, and publishes its practice through the Imola Informatica blog and talks such as apidays Paris 2026. It does not operate a public developer program or API of its own.
layout: provider
modified: '2026-11-24'
name: Imola Informatica
nav: Providers
network: true
overview: 'Imola Informatica is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consulting, DevOps, Software Architecture, and API Management.


  Imola Informatica''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 20
score:
  band: minimal
  composite: 9.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 10.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.68
  coverage:
    artifact_dirs: 9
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
    discoverability: 44.6
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - italy
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - italy-southern-europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/imola-informatica/imola-informatica-2026-12-08T220206.png
security:
- kind: domain-security
  name: Imola Informatica Domain Security
  slug: imola-informatica-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: imola-informatica
tags:
- Company
- Consulting
- DevOps
- Software Architecture
- API Management
- Italy
website: https://imolainformatica.it/
---
