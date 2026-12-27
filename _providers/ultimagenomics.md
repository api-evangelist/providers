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
  url: https://www.ultimagenomics.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Ultimagen
- group: docs
  title: Analysis and Bioinformatics
  type: Documentation
  url: https://www.ultimagenomics.com/products/analysis-and-bioinformatics/
- group: start
  title: Get Started with Ultima Bioinformatics
  type: GettingStarted
  url: https://www.ultimagenomics.com/products/Start-BioInformatics/
- group: operate
  title: Technical Support
  type: Support
  url: https://www.ultimagenomics.com/products/speak-with-ultima-technical-support/
- group: company
  title: News
  type: Blog
  url: https://www.ultimagenomics.com/news/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ultimagenomics.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ultimagenomics.com/terms-of-use/
- group: auth
  href: https://artifacts.apis.io/ultimagenomics/security/ultimagenomics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ultimagenomics-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/ultimagenomics/llms/ultimagenomics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ultimagenomics-llms.txt
- group: commercial
  href: https://artifacts.apis.io/ultimagenomics/terms/ultimagenomics-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ultimagenomics-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ultimagenomics/privacy/ultimagenomics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ultimagenomics-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ultimagenomics/eligibility/ultimagenomics-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ultimagenomics-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ultimagenomics/ai-preferences/ultimagenomics-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ultimagenomics-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/ultimagenomics/data-license/ultimagenomics-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ultimagenomics-data-license.yml
created: '2026-07-17'
description: 'Ultima Genomics develops high-throughput, low-cost DNA sequencing platforms built on a novel semiconductor-inspired architecture, aimed at driving the cost of a genome dramatically down to unlock population-scale genomics. Its systems support germline and somatic (oncology/MRD) sequencing, single-cell and spatial workflows, methylation/epigenomics, and proteomics, and integrate with an open ecosystem of third-party library-prep providers (10x Genomics, Olink). Rather than a public REST API, Ultima exposes its developer surface as open-source bioinformatics tooling and analysis pipelines: a large GitHub organization (Ultimagen) of UG-adapted variant callers and genomics utilities (GATK, Picard, STAR forks, ugbio-utils) and AWS HealthOmics WDL workflows for running cost-effective secondary analysis in the cloud.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ultimagenomics.png
layout: provider
modified: '2026-08-08'
name: Ultimagenomics
nav: Providers
network: true
overview: 'Ultimagenomics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Genomics, DNA Sequencing, Bioinformatics, and Life Sciences.


  Ultimagenomics'' developer surface includes documentation, getting-started guide, support, engineering blog, and 11 more developer resources.'
random_paper: 25
score:
  band: emerging
  composite: 17.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 18.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.61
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
    developer_ergonomics: 27.9
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 17.6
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
screenshot: https://apis.io/screenshots/ultimagenomics/ultimagenomics-2026-09-02T164758.png
security:
- kind: domain-security
  name: Ultimagenomics Domain Security
  slug: ultimagenomics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ultimagenomics
tags:
- Company
- Genomics
- DNA Sequencing
- Bioinformatics
- Life Sciences
- Healthcare
- Single Cell
- Oncology
website: https://www.ultimagenomics.com/
---
