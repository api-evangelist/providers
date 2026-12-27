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
- description: API reference for Megaprobiomedical's platform, as described on the developer documentation page.
  name: Megaprobiomedical API
  slug: megaprobiomedical-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/megaprobiomedical/hosts/megaprobiomedical-hosts.yml
  title: ''
  type: Hosts
  url: hosts/megaprobiomedical-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.megaprobio.com/news/news-2026.html
- group: auth
  href: https://artifacts.apis.io/megaprobiomedical/security/megaprobiomedical-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/megaprobiomedical-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.megaprobio.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.megaprobio.com/en/
- group: operate
  title: ''
  type: Contact
  url: https://www.megaprobio.com/investor-area/contact.html
coverage:
  checked: '2026-12-17'
  detail: Documentation pages are JavaScript‑rendered and no machine‑readable OpenAPI, AsyncAPI, GraphQL, or gRPC contracts were discovered.
  evidence:
  - status: 200
    url: https://www.megaprobio.com/en/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-16'
description: Megaprobiomedical, also known as MegaPro Bio, is a Taiwanese biomedical company specializing in nanomedicine. It focuses on developing nano‑iron drug candidates for iron‑deficiency anemia, nano‑iron MRI contrast agents for liver imaging, and nanocarrier platforms for cell‑based therapies such as RegenTrace™. The firm leverages nanotechnology to create precision regenerative medicine solutions and aims to advance pre‑clinical and early clinical trials. Its corporate site provides detailed product pipelines, technology platforms, corporate governance, and investor information.
layout: provider
modified: '2026-12-16'
name: Megaprobiomedical
nav: Providers
network: true
overview: 'Megaprobiomedical is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biomedical, Nanomedicine, Taiwan, and Healthcare.


  Megaprobiomedical''s developer surface includes documentation and 5 more developer resources.'
random_paper: 20
score:
  band: minimal
  composite: 5.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.48
      facet: regulatory
      mean: 12.1
      score: 2.2
      weight: 0.15
    base: 7.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.92
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 9.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - taiwan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Megaprobiomedical Domain Security
  slug: megaprobiomedical-domain-security
  summary_line: TLSv1.2 · HSTS
slug: megaprobiomedical
tags:
- Company
- Biomedical
- Nanomedicine
- Taiwan
- Healthcare
website: https://www.megaprobio.com
---
