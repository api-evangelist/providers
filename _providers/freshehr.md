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
  type: Website
  url: https://freshehr.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://freshehr.com/privacy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/freshehr
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/10361651/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/freshehr
- group: build
  href: https://artifacts.apis.io/freshehr/packages/freshehr-packages.yml
  title: ''
  type: Packages
  url: packages/freshehr-packages.yml
- group: agent
  href: https://artifacts.apis.io/freshehr/llms/freshehr-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/freshehr-llms.txt
- group: auth
  href: https://artifacts.apis.io/freshehr/security/freshehr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/freshehr-domain-security.yml
- group: other
  href: https://artifacts.apis.io/freshehr/privacy/freshehr-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/freshehr-privacy-policy.yml
coverage:
  checked: '2026-09-02'
  detail: freshEHR is an openEHR/HL7 FHIR consultancy that sells modelling, training and implementation expertise rather than software — freshehr.com is a five-section brochure site whose only technical link is a training page, and every contract and /.well-known path probed on freshehr.com and freshehr.github.io returned 404 while api./docs./training./app.freshehr.com do not resolve in DNS.
  evidence:
  - status: 200
    url: https://freshehr.com/
  - status: 404
    url: https://freshehr.com/openapi.json
  - status: 404
    url: https://freshehr.com/.well-known/api-catalog
  - status: 404
    url: https://freshehr.com/.well-known/agent-card.json
  - status: 404
    url: https://freshehr.github.io/openapi.json
  - status: <no DNS>
    url: https://api.freshehr.com/
  reason: no-developer-program
  state: none
created: '2026-09-02'
description: 'freshEHR Clinical Informatics Ltd is a UK open-standards health and social care informatics consultancy, founded in 2014 by Dr Ian McNicoll and registered in England as company 08989238. It provides openEHR and HL7 FHIR expertise rather than a software product: openEHR strategy, analysis, design and governance of clinical models (archetypes and templates), curation, terminology and data mapping across SNOMED CT, dm+d and ICD, data exchange work across HL7 V2, HL7 CDA and HL7 FHIR, plus specialist training and mentoring in clinical modelling. Its work spans NHS England, NHS Education for Scotland, Digital Health and Care Wales, HSE Ireland, One London, CatSalut in Catalonia, the Jamaican Ministry of Health and Wellness, and Karolinska University Hospital. freshEHR operates no API of its own — no developer portal, no public API reference, and no machine-readable contract on any host it controls, verified 2026-09-02.'
image: https://freshehr.com/assets/img/freshehr-logo-2.png
layout: provider
modified: '2026-09-02'
name: freshEHR
nav: Providers
network: true
overview: freshEHR is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consulting, Health, Healthcare, and Clinical Informatics.
random_paper: 15
score:
  band: minimal
  composite: 6.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 12.1
      score: 3.9
      weight: 0.15
    base: 8.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.77
  coverage:
    artifact_dirs: 8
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
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 6.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 3.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/freshehr/freshehr-2026-10-11T104700.png
security:
- kind: domain-security
  name: freshEHR Domain Security
  slug: freshehr-domain-security
  summary_line: TLSv1.3 · DMARC
slug: freshehr
tags:
- Company
- Consulting
- Health
- Healthcare
- Clinical Informatics
- Electronic Health Records
- openEHR
- FHIR
- SNOMED CT
- Interoperability
- Standards
- Training
- United Kingdom
website: https://freshehr.com/
---
