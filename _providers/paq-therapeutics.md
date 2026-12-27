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
- group: agent
  href: https://artifacts.apis.io/paq-therapeutics/llms/paq-therapeutics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/paq-therapeutics-llms.txt
- group: auth
  href: https://artifacts.apis.io/paq-therapeutics/security/paq-therapeutics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/paq-therapeutics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.paqtx.com/
- group: company
  title: ''
  type: Blog
  url: https://www.paqtx.com/news-archive/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.paqtx.com/feed/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.paqtx.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.paqtx.com/terms-and-conditions/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/paq-therapeutics
- group: commercial
  href: https://artifacts.apis.io/paq-therapeutics/terms/paq-therapeutics-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/paq-therapeutics-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/paq-therapeutics/privacy/paq-therapeutics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/paq-therapeutics-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/paq-therapeutics/eligibility/paq-therapeutics-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/paq-therapeutics-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/paq-therapeutics/data-license/paq-therapeutics-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/paq-therapeutics-data-license.yml
coverage:
  checked: '2026-08-26'
  detail: PAQ Therapeutics is a clinical-stage drug developer whose entire public surface is a four-page WordPress marketing site — no api., developer., developers., docs. or portal. subdomain resolves in DNS for paqtx.com, and every contract-discovery path on www.paqtx.com (/openapi.json, /swagger.json, /graphql, /api-docs, /llms.txt, every /.well-known/*) returns 404.
  evidence:
  - status: 404
    url: https://www.paqtx.com/openapi.json
  - status: 404
    url: https://www.paqtx.com/.well-known/agent-card.json
  - status: 404
    url: https://www.paqtx.com/llms.txt
  - status: 0
    url: https://api.paqtx.com/
  - status: 200
    url: https://www.paqtx.com/
  reason: not-a-software-company
  state: none
created: '2026-08-26'
description: 'PAQ Therapeutics is a clinical-stage biotechnology company headquartered at 100 Summit Drive, Burlington, Massachusetts, developing targeted protein degradation (TPD) medicines for KRAS-driven cancers. Rather than inhibiting the KRAS oncoprotein, PAQ''s autophagy-based degrader chemistry recruits the cell''s own natural degradation machinery to remove the protein outright, an approach the company applies to the KRAS mutations found in roughly a quarter of human tumors, most notably lung, colorectal and pancreatic cancer. Its lead program, PT0511, is a pan-KRAS degrader that dosed its first patient in a Phase 1 trial in January 2026. The company was co-founded by Nan Ji (Chief Executive Officer) and Huaixiang Hao (Head of Research), with Andrew Krivoshik as Chief Medical Officer. PAQ Therapeutics is a therapeutics developer, not a software vendor: it operates a four-page corporate WordPress site and publishes no API, SDK, developer portal or machine-readable contract of any
  kind.'
image: https://www.paqtx.com/wp-content/uploads/2023/03/paq-therapeutics.jpg
layout: provider
modified: '2026-08-26'
name: PAQ Therapeutics
nav: Providers
network: true
overview: 'PAQ Therapeutics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Pharmaceuticals, Oncology, and Therapeutics.


  PAQ Therapeutics'' developer surface includes engineering blog and 11 more developer resources.'
random_paper: 24
score:
  band: minimal
  composite: 10.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.78
      facet: regulatory
      mean: 12.1
      score: 6.9
      weight: 0.15
    base: 11.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.46
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 10.5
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
screenshot: https://apis.io/screenshots/paq-therapeutics/paq-therapeutics-2026-09-02T150908.png
security:
- kind: domain-security
  name: PAQ Therapeutics Domain Security
  slug: paq-therapeutics-domain-security
  summary_line: TLSv1.3
slug: paq-therapeutics
tags:
- Company
- Biotechnology
- Pharmaceuticals
- Oncology
- Therapeutics
- Drug Discovery
- Targeted Protein Degradation
- Life Sciences
- Clinical Stage
- Massachusetts
website: https://www.paqtx.com/
---
