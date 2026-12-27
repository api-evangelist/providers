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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 10
common:
- group: other
  title: ''
  type: Research
  url: https://www.regeneron.com/science/genetics-center
- group: build
  title: ''
  type: GitHub
  url: https://github.com/rgcgithub
- group: build
  title: ''
  type: GitHub
  url: https://github.com/regeneron-mpds
- group: auth
  href: https://artifacts.apis.io/regeneron/security/regeneron-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/regeneron-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/regeneron-mpds
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/regeneron-pharmaceuticals
- group: company
  title: ''
  type: Website
  url: https://www.regeneron.com/
- group: company
  title: ''
  type: InvestorRelations
  url: https://investor.regeneron.com/
- group: start
  title: ''
  type: ClinicalTrials
  url: https://clinicaltrials.regeneron.com/
- group: company
  title: ''
  type: Careers
  url: https://careers.regeneron.com/
- group: other
  title: ''
  type: GeneticsCenter
  url: https://www.regeneron.com/science/regeneron-genetics-center
- group: design
  href: https://artifacts.apis.io/regeneron/vocabulary/regeneron-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/regeneron-vocabulary.yml
created: '2026-05-05'
description: Regeneron Pharmaceuticals is a leading biotechnology company that invents, develops, and commercializes life-transforming medicines, including EYLEA and EYLEA HD for ophthalmology, Dupixent in immunology (co-developed with Sanofi), Libtayo and Lynozyfic in oncology and hematology, and Praluent for cardiovascular disease. Regeneron does not publish a public developer API; its Regeneron Genetics Center collaborates on large-scale genomic research via the UK Biobank, DiscovEHR, and partner platforms rather than a self-hosted API.
features:
- description: EYLEA and EYLEA HD anti-VEGF therapies for retinal diseases
  name: Ophthalmology
- description: Dupixent for atopic dermatitis, asthma, and other IL-4/IL-13 indications
  name: Immunology
- description: Libtayo, Lynozyfic, and pipeline programs in oncology
  name: Oncology and Hematology
- description: Evkeeza, Veopoz, and other rare-disease therapies
  name: Rare Diseases
- description: Inmazeb antibody cocktail for Ebola
  name: Infectious Disease
- description: Regeneron Genetics Center sequencing collaborations including UK Biobank
  name: Genetics Research
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/regeneron.png
layout: provider
modified: '2026-05-16'
name: Regeneron
nav: Providers
network: true
overview: 'Regeneron is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Pharmaceuticals, Biotechnology, Healthcare, and Genomics.


  Regeneron''s developer surface includes GitHub presence and 11 more developer resources.'
random_paper: 5
score:
  band: minimal
  composite: 5.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 12.1
      score: 5.5
      weight: 0.15
    base: 6.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.91
  coverage:
    artifact_dirs: 6
    catalog_earned: 26.5
    catalog_earned_first_party: 0.0
    catalog_gap: 88.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 13.6
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 46.4
    operational_transparency: 4.8
  previous_composite: 5.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 5.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/regeneron/regeneron-2026-06-20T192817.png
security:
- kind: domain-security
  name: Regeneron Domain Security
  slug: regeneron-domain-security
  summary_line: TLSv1.3 · DMARC
slug: regeneron
tags:
- Pharmaceuticals
- Biotechnology
- Healthcare
- Genomics
use_cases:
- description: Patients and HCPs locate Regeneron-sponsored trials
  name: Clinical Trial Discovery
- description: HCPs access prescribing information for Regeneron medicines
  name: Drug Information
- description: Researchers partner with the Regeneron Genetics Center on large-cohort sequencing
  name: Genomic Discovery
website: https://www.regeneron.com/
---
