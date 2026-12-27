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
- group: commercial
  title: MIT
  type: License
  url: https://github.com/immunitastx/monkeybread/blob/main/LICENSE
- group: company
  title: ''
  type: Website
  url: https://www.immunitastx.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.immunitastx.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.immunitastx.com/terms-and-conditions
- group: operate
  title: ''
  type: Support
  url: https://www.immunitastx.com/home#contact
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/immunitastx
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/immunitas/
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/immunitastx/monkeybread
- group: build
  href: https://artifacts.apis.io/immunitas-therapeutics/packages/immunitas-therapeutics-packages.yml
  title: ''
  type: Packages
  url: packages/immunitas-therapeutics-packages.yml
- group: auth
  href: https://artifacts.apis.io/immunitas-therapeutics/security/immunitas-therapeutics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/immunitas-therapeutics-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/immunitas-therapeutics/llms/immunitas-therapeutics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/immunitas-therapeutics-llms.txt
- group: commercial
  href: https://artifacts.apis.io/immunitas-therapeutics/terms/immunitas-therapeutics-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/immunitas-therapeutics-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/immunitas-therapeutics/privacy/immunitas-therapeutics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/immunitas-therapeutics-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/immunitas-therapeutics/data-license/immunitas-therapeutics-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/immunitas-therapeutics-data-license.yml
coverage:
  checked: '2026-08-23'
  detail: Immunitas Therapeutics is a clinical-stage antibody drug developer (IMT-009, anti-CD161) whose entire public web presence is a four-page Squarespace marketing site — its own sitemap.xml lists only /home, /privacy-policy, /terms-and-conditions and /rdday, with no developer, docs or API page anywhere — so the only machine-readable software it publishes is the MIT-licensed monkeybread Python package for spatial-transcriptomics analysis, which calls no Immunitas service.
  evidence:
  - status: 200
    url: https://www.immunitastx.com/sitemap.xml
  - status: 404
    url: https://www.immunitastx.com/openapi.json
  - status: 404
    url: https://www.immunitastx.com/.well-known/agent-card.json
  - status: 404
    url: https://www.immunitastx.com/llms.txt
  - status: 200
    url: https://pypi.org/pypi/monkeybread/json
  reason: not-a-software-company
  state: none
created: '2026-08-23'
description: Immunitas Therapeutics is a Boston, Massachusetts clinical-stage biotechnology company that discovers and develops novel antibody therapeutics for patients with cancer and autoimmune disease. It was founded by cancer-research and therapeutic-antibody scientists from Dana-Farber Cancer Institute, Mass General Cancer Center, the Broad Institute and MIT, whose single-cell analysis drug-discovery platform identified CD161 as a T-cell target. The lead program, IMT-009, is an anti-CD161 antibody in a Phase 1/2a study in solid tumors and hematological malignancies; a second, preclinical anti-CD161 program (IMT-380) for chronic inflammatory disease was licensed to Boehringer Ingelheim in May 2026. Immunitas publishes no public API, developer portal or machine-readable API contract. Its only public software is open source research tooling from the immunitastx GitHub organization, notably the MIT-licensed Python package monkeybread for analyzing cellular niches in single-cell spatial
  transcriptomics data.
image: https://static1.squarespace.com/static/6164da62fcac550608373bab/t/6182f75661dfa17d0caa4ec2/1635972950201/immunitas_logo.png?format=1500w
layout: provider
modified: '2026-08-23'
name: Immunitas Therapeutics
nav: Providers
network: true
overview: 'Immunitas Therapeutics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Therapeutics, Oncology, and Immunology.


  Immunitas Therapeutics'' developer surface includes support and 13 more developer resources.'
random_paper: 5
score:
  band: emerging
  composite: 12.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 12.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.0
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
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 12.0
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
screenshot: https://apis.io/screenshots/immunitas-therapeutics/immunitas-therapeutics-2026-09-02T145838.png
security:
- kind: domain-security
  name: Immunitas Therapeutics Domain Security
  slug: immunitas-therapeutics-domain-security
  summary_line: TLSv1.3 · HSTS
slug: immunitas-therapeutics
tags:
- Company
- Biotechnology
- Therapeutics
- Oncology
- Immunology
- Autoimmune Disease
- Single Cell Analysis
- Spatial Transcriptomics
- Bioinformatics
- Open Source
- Life Sciences
website: https://www.immunitastx.com/
---
