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
  href: https://artifacts.apis.io/4d-molecular-therapeutics-4dmt/security/4d-molecular-therapeutics-4dmt-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/4d-molecular-therapeutics-4dmt-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://4dmoleculartherapeutics.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://4dmoleculartherapeutics.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://4dmoleculartherapeutics.com/privacy-notice/
- group: agent
  href: https://artifacts.apis.io/4d-molecular-therapeutics-4dmt/llms/4d-molecular-therapeutics-4dmt-llms.txt
  title: llms.txt (site-wide SEO index, not an API index)
  type: LLMsTxt
  url: llms/4d-molecular-therapeutics-4dmt-llms.txt
- group: commercial
  href: https://artifacts.apis.io/4d-molecular-therapeutics-4dmt/terms/4d-molecular-therapeutics-4dmt-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/4d-molecular-therapeutics-4dmt-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/4d-molecular-therapeutics-4dmt/eligibility/4d-molecular-therapeutics-4dmt-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/4d-molecular-therapeutics-4dmt-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/4d-molecular-therapeutics-4dmt/ai-preferences/4d-molecular-therapeutics-4dmt-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/4d-molecular-therapeutics-4dmt-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/4d-molecular-therapeutics-4dmt/data-license/4d-molecular-therapeutics-4dmt-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/4d-molecular-therapeutics-4dmt-data-license.yml
coverage:
  checked: '2026-09-05'
  detail: '4DMT is a clinical-stage gene therapy developer whose product is a drug, not software: its entire public site is 18 WordPress marketing pages (about, pipeline, technology, patients, careers, investors, contact) with no developer, docs, or API section anywhere in its sitemap, and the only machine-readable JSON on the domain is the CMS-default WordPress REST API at /wp-json, which is Automattic''s contract running under 4DMT''s name rather than an API 4DMT designed, documented, or offers to anyone.'
  evidence:
  - status: 404
    url: https://4dmoleculartherapeutics.com/openapi.json
  - status: 404
    url: https://4dmoleculartherapeutics.com/.well-known/agent-card.json
  - status: 200
    url: https://4dmoleculartherapeutics.com/page-sitemap.xml
  - status: 200
    url: https://4dmoleculartherapeutics.com/wp-json
  - status: 200
    url: https://4dmoleculartherapeutics.com/llms.txt
  reason: not-a-software-company
  state: none
created: '2026-09-05'
description: '4D Molecular Therapeutics (4DMT) is a late-stage clinical biotechnology company headquartered in Emeryville, California, developing genetic medicines for large-market diseases. The company uses a proprietary directed-evolution platform it calls Therapeutic Vector Evolution to invent customized, proprietary adeno-associated virus (AAV) gene delivery vectors that carry therapeutic payloads to specific tissue types. Its pipeline targets retinal and pulmonary disease, led by 4D-150 for wet age-related macular degeneration and diabetic macular edema, and 4D-710 for cystic fibrosis lung disease. 4DMT is a therapeutics developer rather than a software vendor: it publishes no public API, developer portal, SDK, or machine-readable API contract of any kind.'
image: https://4dmoleculartherapeutics.com/wp-content/uploads/4dmt-fb-card-scaled.jpg
layout: provider
modified: '2026-09-05'
name: 4D Molecular Therapeutics (4DMT)
nav: Providers
network: true
overview: 4D Molecular Therapeutics (4DMT) is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Gene Therapy, Genetic Medicine, and Life Sciences.
random_paper: 5
score:
  band: minimal
  composite: 10.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 11.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.44
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 10.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/4d-molecular-therapeutics-4dmt/4d-molecular-therapeutics-4dmt-2026-10-11T092109.png
security:
- kind: domain-security
  name: 4D Molecular Therapeutics (4DMT) Domain Security
  slug: 4d-molecular-therapeutics-4dmt-domain-security
  summary_line: TLSv1.3 · DMARC
slug: 4d-molecular-therapeutics-4dmt
tags:
- Company
- Biotechnology
- Gene Therapy
- Genetic Medicine
- Life Sciences
- Pharmaceuticals
- Clinical Trials
- Ophthalmology
website: https://4dmoleculartherapeutics.com/
---
