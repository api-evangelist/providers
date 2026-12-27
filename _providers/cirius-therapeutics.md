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
  href: https://artifacts.apis.io/cirius-therapeutics/security/cirius-therapeutics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cirius-therapeutics-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/cirius-therapeutics/llms/cirius-therapeutics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cirius-therapeutics-llms.txt
- group: company
  title: ''
  type: Website
  url: https://ciriustx.com/
- group: company
  title: ''
  type: News
  url: https://ciriustx.com/news
- group: operate
  title: ''
  type: Contact
  url: https://ciriustx.com/contact
- group: other
  title: ''
  type: Team
  url: https://ciriustx.com/team
- group: other
  title: ''
  type: Science
  url: https://ciriustx.com/science
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/cirius-therapeutics_stock/
coverage:
  checked: '2026-08-09'
  detail: Cirius Therapeutics is a clinical-stage pharmaceutical company whose entire web presence is a five-page GoDaddy-built marketing site (Home/Team/Science/News/Contact) about the MPC inhibitor azemiglitazone — there is no developer section, no API host, no GitHub organization, and every contract-discovery path on ciriustx.com returned a hard 404.
  evidence:
  - status: 200
    url: https://ciriustx.com/
  - status: 200
    url: https://ciriustx.com/llms.txt
  - status: 404
    url: https://ciriustx.com/openapi.json
  - status: 404
    url: https://ciriustx.com/.well-known/agent-card.json
  - status: 404
    url: https://ciriustx.com/.well-known/security.txt
  - status: 404
    url: https://api.github.com/orgs/cirius-therapeutics
  reason: not-a-software-company
  state: none
created: '2026-08-09'
description: Cirius Therapeutics, Inc. is a privately held clinical-stage pharmaceutical company based in Grand Rapids, Michigan, developing oral therapies for chronic metabolic diseases driven by insulin resistance, including Type 2 Diabetes, Type 1 Diabetes, obesity and gestational diabetes. Its lead candidate, azemiglitazone (CIR-0602K / MSDC-0602K), is a next-generation insulin sensitizer that inhibits the mitochondrial pyruvate carrier (MPC) to re-balance mitochondrial metabolism, improve glycemic control, preserve lean muscle mass and shift visceral fat to subcutaneous and brown adipose tissue, including in combination with GLP-1 receptor agonists such as tirzepatide. The company publishes a corporate marketing website only; it operates no developer program, public API, or machine-readable API contract.
image: https://img1.wsimg.com/isteam/ip/40701c08-78b4-429c-9131-4a2e35286e89/Cirius_1420x1200_Full-baa8525.jpg
layout: provider
modified: '2026-08-09'
name: Cirius Therapeutics
nav: Providers
network: true
overview: 'Cirius Therapeutics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Pharmaceuticals, Biotechnology, Life Sciences, and Healthcare.


  Cirius Therapeutics'' developer surface includes product news and 7 more developer resources.'
random_paper: 37
score:
  band: minimal
  composite: 4.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 12.1
      score: 2.7
      weight: 0.15
    base: 5.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.3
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
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 4.3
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
screenshot: https://apis.io/screenshots/cirius-therapeutics/cirius-therapeutics-2026-09-02T145038.png
security:
- kind: domain-security
  name: Cirius Therapeutics Domain Security
  slug: cirius-therapeutics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cirius-therapeutics
tags:
- Company
- Pharmaceuticals
- Biotechnology
- Life Sciences
- Healthcare
- Clinical Trials
- Metabolic Disease
- Diabetes
website: https://ciriustx.com/
---
