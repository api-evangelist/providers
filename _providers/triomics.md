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
  href: https://artifacts.apis.io/triomics/security/triomics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/triomics-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/triomics/llms/triomics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/triomics-llms.txt
- group: company
  title: ''
  type: Website
  url: https://triomics.com/
- group: company
  title: ''
  type: Blog
  url: https://triomics.com/resources
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://triomics.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://triomics.com/terms-services
- group: operate
  title: ''
  type: Contact
  url: https://triomics.com/contact-us
- group: company
  title: ''
  type: Careers
  url: https://triomics.com/careers
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/triomics/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/Triomicsinc
- group: commercial
  href: https://artifacts.apis.io/triomics/terms/triomics-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/triomics-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/triomics/eligibility/triomics-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/triomics-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/triomics/ai-preferences/triomics-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/triomics-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/triomics/data-license/triomics-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/triomics-data-license.yml
created: '2026-07-17'
description: Triomics is an AI healthcare company focused on oncology workflows, using AI agents to transform unstructured electronic health records into structured, actionable datasets for cancer centers and life sciences organizations. Its products include PRISM (AI-powered clinical trial matching), Symphony (visit preparation), Harmony (registry data curation and abstraction), and OncoLLM, a language model that reads entire patient charts to answer oncology-specific questions. The platform ingests HL7, FHIR, CCDA, PDF, and image formats, integrates with Epic, OncoEMR, iKnowMed, and Cerner, and is approved on the Epic App Marketplace. Triomics is deployed at cancer centers including Memorial Sloan Kettering and Mount Sinai, and raised $22 million backed by Battery Ventures, Lightspeed, Nexus, Y Combinator, and Oncology Ventures. Triomics does not currently publish a public developer portal, API documentation, or client SDKs.
image: https://cdn.prod.website-files.com/69f0f90637c1de3207beb703/69f693d1a54c0760fccd467c_meta-image.jpg
layout: provider
modified: '2026-07-21'
name: Triomics
nav: Providers
network: true
overview: 'Triomics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Oncology, Healthcare, Artificial Intelligence, and Clinical Trials.


  Triomics'' developer surface includes engineering blog and 13 more developer resources.'
random_paper: 34
score:
  band: minimal
  composite: 11.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.59
      facet: regulatory
      mean: 12.1
      score: 8.2
      weight: 0.15
    base: 11.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.95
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
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 11.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/triomics/triomics-2026-09-02T164305.png
security:
- kind: domain-security
  name: Triomics Domain Security
  slug: triomics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: triomics
tags:
- Company
- Oncology
- Healthcare
- Artificial Intelligence
- Clinical Trials
- Electronic Health Records
- Life Sciences
- Cancer
website: https://triomics.com/
---
