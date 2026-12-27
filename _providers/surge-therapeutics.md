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
  href: https://artifacts.apis.io/surge-therapeutics/security/surge-therapeutics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/surge-therapeutics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://surgetx.com/
- group: company
  title: ''
  type: About
  url: https://surgetx.com/science/
- group: other
  title: ''
  type: Team
  url: https://surgetx.com/team/
- group: company
  title: ''
  type: News
  url: https://surgetx.com/news/
- group: operate
  title: ''
  type: Contact
  url: https://surgetx.com/contacts/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/surge-therapeutics
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/surge-therapeutics_stock/
coverage:
  checked: '2026-08-05'
  detail: SURGE Therapeutics is a clinical-stage oncology drug developer whose entire web presence is a five-page WordPress marketing site (home, science, news, team, contacts); the only machine-readable endpoint on surgetx.com is WordPress core's default /wp-json CMS route index, and api./developer./docs./portal.surgetx.com are all NXDOMAIN.
  evidence:
  - status: 404
    url: https://surgetx.com/openapi.json
  - status: 404
    url: https://surgetx.com/.well-known/agent-card.json
  - status: 404
    url: https://surgetx.com/.well-known/security.txt
  - status: 404
    url: https://surgetx.com/llms.txt
  - status: 404
    url: https://api.github.com/orgs/surgetx
  - status: 200
    url: https://surgetx.com/wp-json
  reason: not-a-software-company
  state: none
created: '2026-08-05'
description: SURGE Therapeutics is a clinical-stage biotechnology company based in Cambridge, Massachusetts, developing intraoperative cancer immunotherapy. Founded on research from Dr. Michael Goldberg's laboratory at Harvard Medical School, the company's SURGERx platform is an injectable, biodegradable hydrogel placed directly at the site of surgical tumor resection to provide extended, localized release of immunotherapy — addressing the surgery-induced inflammation that suppresses the immune system and allows residual disease to reawaken. Its lead program, SRG-514, completed Phase 1 dose escalation in breast cancer patients undergoing surgery and is being prepared for a registrational trial, with an additional IND cleared for a Phase 1/2a study in bladder cancer. SURGE has raised a $26M Series A and a $32M Series B. It is a therapeutics developer, not a software company, and publishes no developer program, API, or machine-readable interface.
image: https://surgetx.com/wp-content/uploads/2021/06/SURGE_No-Slogan-COLOUR-1024x279.png
layout: provider
modified: '2026-08-05'
name: SURGE Therapeutics
nav: Providers
network: true
overview: 'SURGE Therapeutics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Pharmaceuticals, Oncology, and Immunotherapy.


  SURGE Therapeutics'' developer surface includes product news and 7 more developer resources.'
random_paper: 12
score:
  band: minimal
  composite: 3.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.68
      facet: regulatory
      mean: 12.1
      score: 0.9
      weight: 0.15
    base: 5.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.32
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
    discoverability: 50.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 3.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 0.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/surge-therapeutics/surge-therapeutics-2026-09-02T161320.png
security:
- kind: domain-security
  name: SURGE Therapeutics Domain Security
  slug: surge-therapeutics-domain-security
  summary_line: TLSv1.3
slug: surge-therapeutics
tags:
- Company
- Biotechnology
- Pharmaceuticals
- Oncology
- Immunotherapy
- Drug Delivery
- Clinical Stage
- Health
- Life Sciences
website: https://surgetx.com/
---
