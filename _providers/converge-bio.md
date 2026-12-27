---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/converge-bio/security/converge-bio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/converge-bio-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/converge-bio/llms/converge-bio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/converge-bio-llms.txt
- group: company
  title: ''
  type: Website
  url: https://converge-bio.com/
- group: company
  title: ''
  type: Blog
  url: https://converge-bio.com/blog
- group: operate
  title: ''
  type: Support
  url: https://converge-bio.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://converge-bio.com/docs/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://converge-bio.com/docs/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ConvergeBio
- group: commercial
  href: https://artifacts.apis.io/converge-bio/terms/converge-bio-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/converge-bio-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/converge-bio/privacy/converge-bio-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/converge-bio-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/converge-bio/eligibility/converge-bio-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/converge-bio-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/converge-bio/data-license/converge-bio-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/converge-bio-data-license.yml
created: '2026-07-17'
description: Converge Bio is a generative-AI platform for life sciences that accelerates drug development across discovery, molecular design, and manufacturing. It trains Bio-LLM foundation models directly on biological languages (DNA, RNA, and protein sequences) and delivers them through the Converge Computational Lab, whose applications include ConvergeAB (AI antibody design across IgG/VHH/bispecific formats), ConvergeGEO (protein gene-expression optimization across CHO/HEK293/E. coli and other cell systems), ConvergeCELL (virtual cell simulation for target and biomarker discovery), and a Patent Extractor for mining antibody sequences. The platform is delivered to biotech and pharmaceutical customers under a Request Access engagement model; there is no public developer API, SDK, or self-serve documentation surface today. Backed by Bessemer Venture Partners ($25M Series A, January 2026); founded 2023.
image: https://framerusercontent.com/assets/3MosxeGKxrmsbR7VQX5B7ChJ5xg.png
layout: provider
modified: '2026-07-18'
name: Converge Bio
nav: Providers
network: true
overview: 'Converge Bio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Drug Discovery, Generative AI, and Biotechnology.


  Converge Bio''s developer surface includes engineering blog, support, and 10 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 13.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.46
      facet: regulatory
      mean: 12.1
      score: 9.0
      weight: 0.15
    base: 13.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.06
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
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 13.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/converge-bio/converge-bio-2026-07-25T210352.png
security:
- kind: domain-security
  name: Converge Bio Domain Security
  slug: converge-bio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: converge-bio
tags:
- Company
- Artificial Intelligence
- Drug Discovery
- Generative AI
- Biotechnology
- Pharmaceuticals
- Antibody Design
- Genomics
- Life Sciences
- Machine Learning
website: https://converge-bio.com/
---
