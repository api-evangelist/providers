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
- group: auth
  href: https://artifacts.apis.io/novo-nordisk/security/novo-nordisk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/novo-nordisk-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/novo-nordisk
- group: company
  title: ''
  type: Website
  url: https://www.novonordisk.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/novonordisk-research
- group: start
  title: ''
  type: PartnerPortal
  url: https://digitalpartnerships.novonordisk.com/
created: '2026-05-05'
description: Novo Nordisk A/S is a Danish multinational pharmaceutical company headquartered in Bagsværd, Denmark, and the world leader in diabetes care. The company also develops treatments for obesity, rare blood disorders, and growth-hormone therapy, including its widely known GLP-1 medicines Ozempic, Wegovy, and Rybelsus. Novo Nordisk does not publish a public commercial developer API. The company maintains a research GitHub organization (novonordisk-research) that releases open-source scientific computing libraries and an SDK for the Waters Empower Web API (OptiHPLCHandler) used in pharmaceutical analytical chemistry workflows.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/novo-nordisk.png
layout: provider
modified: '2026-05-16'
name: Novo Nordisk
nav: Providers
network: true
overview: Novo Nordisk is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Pharmaceuticals, Healthcare, Biotechnology, Diabetes, and Obesity.
random_paper: 17
score:
  band: minimal
  composite: 4.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 12.1
      score: 2.7
      weight: 0.15
    base: 5.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.03
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - denmark
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 4.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 2.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/novo-nordisk/novo-nordisk-2026-06-20T190437.png
security:
- kind: domain-security
  name: Novo Nordisk Domain Security
  slug: novo-nordisk-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: novo-nordisk
tags:
- Pharmaceuticals
- Healthcare
- Biotechnology
- Diabetes
- Obesity
- Open Source Research
website: https://www.novonordisk.com/
---
