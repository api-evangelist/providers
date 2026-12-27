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
  href: https://artifacts.apis.io/adc-therapeutics/security/adc-therapeutics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/adc-therapeutics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.adctherapeutics.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.adctherapeutics.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.adctherapeutics.com/legal-notice/
- group: operate
  title: ''
  type: Contact
  url: https://www.adctherapeutics.com/about-adc-therapeutics/contact/
- group: company
  title: ''
  type: InvestorRelations
  url: https://ir.adctherapeutics.com/overview
- group: company
  title: ''
  type: Careers
  url: https://www.adctherapeutics.com/culture-careers/culture/
- group: company
  title: ''
  type: About
  url: https://www.adctherapeutics.com/about-adc-therapeutics/leadership/
- group: agent
  href: https://artifacts.apis.io/adc-therapeutics/llms/adc-therapeutics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/adc-therapeutics-llms.txt
- group: commercial
  href: https://artifacts.apis.io/adc-therapeutics/terms/adc-therapeutics-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/adc-therapeutics-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/adc-therapeutics/privacy/adc-therapeutics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/adc-therapeutics-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/adc-therapeutics/data-license/adc-therapeutics-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/adc-therapeutics-data-license.yml
coverage:
  checked: '2026-09-07'
  detail: 'ADC Therapeutics is an oncology drug developer whose product is ZYNLONTA, not software: its WordPress corporate site serves no /developers, /api or /llms.txt path, its Q4-hosted investor site answers every unknown path with a 200 HTML soft-404, no npm/PyPI package carries its name, and no /.well-known/ discovery document exists on any of its five hosts.'
  evidence:
  - status: 404
    url: https://www.adctherapeutics.com/developers
  - status: 404
    url: https://www.adctherapeutics.com/openapi.json
  - status: 404
    url: https://www.adctherapeutics.com/llms.txt
  - status: 404
    url: https://www.adctherapeutics.com/.well-known/agent-card.json
  - status: 404
    url: https://api.github.com/orgs/adctherapeutics
  reason: not-a-software-company
  state: none
created: '2026-09-07'
description: 'ADC Therapeutics SA (NYSE: ADCT) is a commercial-stage biotechnology company headquartered at the Biopôle in Lausanne, Switzerland, with US operations in New Jersey, that discovers and develops antibody drug conjugates (ADCs) for hematologic malignancies and solid tumors. Its approved product ZYNLONTA (loncastuximab tesirine-lpyl) is a CD19-directed ADC for relapsed or refractory diffuse large B-cell lymphoma, and the company is expanding it into earlier lines through the LOTIS-5 Phase 3 and LOTIS-7 Phase 1b trials alongside a preclinical and clinical ADC pipeline. It is a therapeutics developer, not a software vendor: a 2026-09-07 probe of every host it operates found no developer portal, no public API, no SDK and no machine-readable contract.'
image: https://www.adctherapeutics.com/wp-content/uploads/2026/03/adc-logo.png
layout: provider
modified: '2026-09-07'
name: ADC Therapeutics
nav: Providers
network: true
overview: ADC Therapeutics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Pharmaceuticals, Oncology, and Life Sciences.
random_paper: 38
score:
  band: minimal
  composite: 9.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.78
      facet: regulatory
      mean: 12.1
      score: 6.9
      weight: 0.15
    base: 10.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.58
  coverage:
    artifact_dirs: 10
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
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 9.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/adc-therapeutics/adc-therapeutics-2026-10-11T092748.png
security:
- kind: domain-security
  name: ADC Therapeutics Domain Security
  slug: adc-therapeutics-domain-security
  summary_line: TLSv1.3 · DMARC
slug: adc-therapeutics
tags:
- Company
- Biotechnology
- Pharmaceuticals
- Oncology
- Life Sciences
- Healthcare
- Clinical Trials
- Antibody-Drug Conjugates
website: https://www.adctherapeutics.com/
---
