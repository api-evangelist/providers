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
  href: https://artifacts.apis.io/alumis/security/alumis-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/alumis-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.alumis.com/
- group: company
  title: ''
  type: About
  url: https://www.alumis.com/about/
- group: company
  title: ''
  type: Careers
  url: https://www.alumis.com/careers/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.alumis.com/privacy-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/alumis-co/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/_Alumis
- group: company
  title: ''
  type: InvestorRelations
  url: https://investors.alumis.com/
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/alumis_stock/
- group: other
  href: https://artifacts.apis.io/alumis/privacy/alumis-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/alumis-privacy-policy.yml
coverage:
  checked: '2026-08-06'
  detail: Alumis is a clinical-stage biopharmaceutical company whose product is oral TYK2/IGF-1R drug candidates, not software; its site has only about/science/pipeline/patients/careers sections and every developer-shaped path (/developers, /api, /docs, /openapi.json, /graphql, /llms.txt, /.well-known/*) returns a hard 404, and the only "alumis" GitHub org is an unrelated Scandinavian TypeScript/C# shop.
  evidence:
  - status: 404
    url: https://www.alumis.com/developers
  - status: 404
    url: https://www.alumis.com/openapi.json
  - status: 404
    url: https://www.alumis.com/.well-known/agent-card.json
  - status: 404
    url: https://www.alumis.com/llms.txt
  - status: 200
    url: https://www.alumis.com/
  reason: not-a-software-company
  state: none
created: '2026-08-06'
description: 'Alumis Inc. (NASDAQ: ALMS) is a clinical-stage biopharmaceutical company headquartered at 280 East Grand Avenue, South San Francisco, California, developing oral therapies for immune-mediated diseases. Incorporated in 2021 as Esker Therapeutics and renamed Alumis in January 2022, its pipeline is led by envudeucitinib, an oral allosteric TYK2 inhibitor in Phase 3 for moderate-to-severe plaque psoriasis and systemic lupus erythematosus; A-005, a CNS-penetrant TYK2 inhibitor for neuroinflammatory and neurodegenerative disease; and lonigutamab, a subcutaneously delivered anti-IGF-1R antibody for thyroid eye disease. Alumis describes a proprietary precision data-analytics platform that integrates genetic, genomic, proteomic, biological and clinical insight, but it is an internal therapeutic-development capability and is not exposed publicly. The company publishes no developer portal, API documentation, SDKs or machine-readable specifications.'
image: https://www.alumis.com/themes/default/images/logo.svg
layout: provider
modified: '2026-08-06'
name: Alumis
nav: Providers
network: true
overview: Alumis is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Pharmaceuticals, Life Sciences, and Healthcare.
random_paper: 11
score:
  band: minimal
  composite: 6.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.96
      facet: regulatory
      mean: 12.1
      score: 5.7
      weight: 0.15
    base: 7.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.42
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 6.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/alumis/alumis-2026-08-07T161254.png
security:
- kind: domain-security
  name: Alumis Domain Security
  slug: alumis-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: alumis
tags:
- Company
- Biotechnology
- Pharmaceuticals
- Life Sciences
- Healthcare
- Immunology
- Drug Development
- Clinical Trials
website: https://www.alumis.com/
---
