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
  href: https://artifacts.apis.io/truebinding/security/truebinding-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/truebinding-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.truebinding.com/
- group: operate
  title: ''
  type: Support
  url: https://www.truebinding.com/general-inquiry-page
- group: company
  title: ''
  type: Blog
  url: https://www.truebinding.com/column
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.truebinding.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.truebinding.com/term-and-condition
- group: agent
  href: https://artifacts.apis.io/truebinding/llms/truebinding-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/truebinding-llms.txt
- group: commercial
  href: https://artifacts.apis.io/truebinding/terms/truebinding-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/truebinding-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/truebinding/privacy/truebinding-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/truebinding-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/truebinding/eligibility/truebinding-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/truebinding-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/truebinding/data-license/truebinding-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/truebinding-data-license.yml
coverage:
  checked: '2026-08-30'
  detail: TrueBinding is a clinical-stage antibody biotherapeutics company and cGMP CDMO whose only web presence is a 67-page Squarespace marketing and patient-access site - api., docs. and developer. truebinding.com do not resolve at all, and every OpenAPI, GraphQL, MCP and A2A discovery path probed on www.truebinding.com returned 404.
  evidence:
  - status: 404
    url: https://www.truebinding.com/openapi.json
  - status: 404
    url: https://www.truebinding.com/.well-known/agent-card.json
  - status: 0
    url: https://api.truebinding.com/
  - status: 200
    url: https://www.truebinding.com/services-overview
  reason: not-a-software-company
  state: none
created: '2026-08-30'
description: TrueBinding, Inc. is a clinical-stage biotherapeutic company founded in 2016 and headquartered at 4701 Patrick Henry Drive, Santa Clara, California. It develops humanized monoclonal antibodies against Galectin-3 to resolve chronic inflammation ("inflammaging"), led by TB006, which has completed Phase 1b/2a work in Alzheimer's disease and holds an FDA IND clearance for a Phase 2A trial in Parkinson's disease, with additional research programs across ALS, glioblastoma, autism spectrum, stroke, metabolic disease and oncology. Alongside its own pipeline the company sells contract development and manufacturing (CDMO) services from its Santa Clara facility - antibody discovery, cell-line and process development, cGMP monoclonal antibody and media/buffer manufacturing, vivarium and toxicology studies, histology and imaging, clinical drug product logistics, and cGMP training and audit preparation. TrueBinding ships no software product and publishes no public API, SDK, developer portal
  or machine-readable API contract; its web presence is a Squarespace marketing and patient-access site.
image: https://images.squarespace-cdn.com/content/6118e5173909f118e816918e/6f42f3e6-5cbc-4557-960f-86f82b6cd3cd/Logo_Final_OL_082121-01.png?format=2500w&content-type=image%2Fpng
layout: provider
modified: '2026-08-30'
name: TrueBinding
nav: Providers
network: true
overview: 'TrueBinding is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Pharmaceuticals, Life Sciences, and Clinical Trials.


  TrueBinding''s developer surface includes support, engineering blog, and 9 more developer resources.'
random_paper: 19
score:
  band: emerging
  composite: 12.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 12.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.39
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 12.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/truebinding/truebinding-2026-09-02T164338.png
security:
- kind: domain-security
  name: TrueBinding Domain Security
  slug: truebinding-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: truebinding
tags:
- Company
- Biotechnology
- Pharmaceuticals
- Life Sciences
- Clinical Trials
- Drug Discovery
- Monoclonal Antibodies
- Neurodegenerative Disease
- CDMO
- Contract Manufacturing
- Healthcare
website: https://www.truebinding.com/
---
