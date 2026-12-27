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
  url: https://arimagenomics.com/
- group: other
  title: ''
  type: ResearchSite
  url: https://discovery.arimagenomics.com/
- group: company
  title: ''
  type: Blog
  url: https://discovery.arimagenomics.com/resources/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://discovery.arimagenomics.com/feed/
- group: operate
  title: ''
  type: Support
  url: https://discovery.arimagenomics.com/faqs/
- group: operate
  title: ''
  type: ContactUs
  url: https://arimagenomics.com/contact
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ArimaGenomics
- group: commercial
  title: ''
  type: TermsOfService
  url: https://arimagenomics.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://arimagenomics.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/arima-genomics/security/arima-genomics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/arima-genomics-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/arima-genomics/llms/arima-genomics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/arima-genomics-llms.txt
- group: commercial
  href: https://artifacts.apis.io/arima-genomics/terms/arima-genomics-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/arima-genomics-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/arima-genomics/privacy/arima-genomics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/arima-genomics-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/arima-genomics/eligibility/arima-genomics-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/arima-genomics-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/arima-genomics/ai-preferences/arima-genomics-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/arima-genomics-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/arima-genomics/data-license/arima-genomics-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/arima-genomics-data-license.yml
coverage:
  checked: '2026-08-06'
  detail: Arima Genomics sells Hi-C reagent kits, lab services and the Aventa clinical tests; its "Documentation" library is wet-lab kit PDFs, its open-source output is command-line bioinformatics pipelines on GitHub, and every OpenAPI and /.well-known probe across arimagenomics.com, discovery.arimagenomics.com and courses.arimagenomics.com returned 404 while api./developer./docs.arimagenomics.com do not resolve.
  evidence:
  - status: 404
    url: https://arimagenomics.com/openapi.json
  - status: 404
    url: https://discovery.arimagenomics.com/openapi.json
  - status: 404
    url: https://arimagenomics.com/.well-known/agent-card.json
  - status: 200
    url: https://discovery.arimagenomics.com/documentation/
  - status: 200
    url: https://github.com/ArimaGenomics
  reason: no-developer-program
  state: none
created: '2026-08-06'
description: Arima Genomics is a San Diego based cancer diagnostics company built on Hi-C sequencing and 3D genome science. Founded in 2015 to study how DNA is organized in three dimensions, the company now develops clinical tests and technology platforms that detect cancer-driving structural alterations — noncanonical fusions, enhancer hijacking, extrachromosomal DNA (ecDNA) and complex rearrangements — from routine FFPE tumor tissue that conventional DNA and RNA profiling can leave unresolved. Its surface spans research products (Arima-HiC+, Arima High Coverage HiC, Promoter and Custom Capture HiC, HiC FFPE, Arima CiFi), lab services including Single Cell Methyl-3C and multi-omics, the Aventa FusionPlus and Aventa Lymphoma clinical tests, and biopharma partnership programs. Arima publishes open-source bioinformatics pipelines on GitHub (Arima-HiC mapping pipeline, Arima-CHiC, Arima-SV-Pipeline) but operates no public web API, developer portal or machine-readable specification.
image: http://static1.squarespace.com/static/69efef935d9d4c389c1f1e7a/t/6a06451aea5c316731756a9f/1778795802107/ArimaGenomics_Logo_FullColor_Large_150dpi.png?format=1500w
layout: provider
modified: '2026-08-06'
name: Arima Genomics
nav: Providers
network: true
overview: 'Arima Genomics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Genomics, Cancer Diagnostics, Life Sciences, and Sequencing.


  Arima Genomics'' developer surface includes engineering blog, support, and 14 more developer resources.'
random_paper: 20
score:
  band: emerging
  composite: 13.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 13.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.3
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 13.3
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
screenshot: https://apis.io/screenshots/arima-genomics/arima-genomics-2026-08-07T161705.png
security:
- kind: domain-security
  name: Arima Genomics Domain Security
  slug: arima-genomics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: arima-genomics
tags:
- Company
- Genomics
- Cancer Diagnostics
- Life Sciences
- Sequencing
- Bioinformatics
- Precision Medicine
- Biotechnology
website: https://arimagenomics.com/
---
