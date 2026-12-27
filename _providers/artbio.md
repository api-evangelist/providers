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
  href: https://artifacts.apis.io/artbio/security/artbio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/artbio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://artbio.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://artbio.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://artbio.com/terms-of-service
- group: company
  title: ''
  type: News
  url: https://artbio.com/#news
- group: company
  title: ''
  type: Careers
  url: https://artbio.com/#careers
- group: operate
  title: ''
  type: Contact
  url: mailto:info@artbio.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/artbio-inc/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/artbio_inc
- group: other
  title: ''
  type: Technology
  url: https://artbio.com/our-approach
- group: start
  title: ''
  type: ClinicalTrials
  url: https://artbio.com/clinical-trials
- group: agent
  href: https://artifacts.apis.io/artbio/llms/artbio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/artbio-llms.txt
- group: commercial
  href: https://artifacts.apis.io/artbio/terms/artbio-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/artbio-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/artbio/privacy/artbio-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/artbio-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/artbio/eligibility/artbio-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/artbio-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/artbio/data-license/artbio-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/artbio-data-license.yml
coverage:
  checked: '2026-08-06'
  detail: ARTBIO is a clinical-stage radiopharmaceutical company whose product is a 212Pb alpha radioligand therapy and an isotope-manufacturing process, not software — artbio.com is a five-page corporate site (pipeline, approach, clinical trials, news, careers) that returns 404 for every spec, docs and .well-known path probed, and no api./docs./ developer./portal./app. subdomain resolves in DNS at all.
  evidence:
  - status: 404
    url: https://artbio.com/openapi.json
  - status: 404
    url: https://artbio.com/api-docs
  - status: 404
    url: https://artbio.com/docs
  - status: 404
    url: https://artbio.com/graphql
  - status: 404
    url: https://artbio.com/llms.txt
  - status: 404
    url: https://artbio.com/.well-known/agent-card.json
  - status: 404
    url: https://artbio.com/.well-known/agent.json
  - status: 404
    url: https://artbio.com/.well-known/security.txt
  - status: 0
    url: https://api.artbio.com/openapi.json
  - status: 0
    url: https://docs.artbio.com/
  reason: not-a-software-company
  state: none
created: '2026-08-06'
description: ARTBIO is a clinical-stage radiopharmaceutical company developing a new class of targeted Alpha Radioligand Therapies (ARTs) built on the lead-212 (212Pb) isotope. Founded in 2021 out of research at the University of Oslo and Norway's Radium Hospital by Roy Larsen and Oyvind Bruland - the scientific co-founders behind Xofigo - the company pairs a differentiated oncology pipeline with its proprietary AlphaDirect isotope-production technology, a first-of-its-kind 212Pb isolation method intended to enable distributed manufacturing and reliable supply of alpha radioligand therapies. Its lead program AB001 (212Pb-NG001) is in first-in-human Phase 1 trials in metastatic castration-resistant prostate cancer, with additional preclinical and discovery programs across breast, head and neck, lung, pancreatic and other solid tumors. ARTBIO operates from Cambridge, Massachusetts and Oslo, is backed by F-Prime Capital, Third Rock Ventures, Omega Funds, Sofinnova Partners, B Capital, ARE and
  QIA, and is privately held. It publishes no public API, developer portal, SDK or machine-readable specification - software is not its product.
image: https://artbio.com/icons/icon-512x512.png
layout: provider
modified: '2026-08-06'
name: ARTBIO
nav: Providers
network: true
overview: 'ARTBIO is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Pharmaceuticals, Radiopharmaceuticals, and Oncology.


  ARTBIO''s developer surface includes product news and 15 more developer resources.'
random_paper: 1
score:
  band: minimal
  composite: 10.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 10.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.23
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 0.0
    discoverability: 49.1
    operational_transparency: 0.0
  previous_composite: 10.2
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
screenshot: https://apis.io/screenshots/artbio/artbio-2026-08-07T161737.png
security:
- kind: domain-security
  name: ARTBIO Domain Security
  slug: artbio-domain-security
  summary_line: TLSv1.3 · HSTS
slug: artbio
tags:
- Company
- Biotechnology
- Pharmaceuticals
- Radiopharmaceuticals
- Oncology
- Clinical Trials
- Life Sciences
- Healthcare
website: https://artbio.com/
---
