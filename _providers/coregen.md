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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/coregen/security/coregen-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coregen-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/coregen/llms/coregen-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/coregen-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.coregen.com/
- group: company
  title: ''
  type: About
  url: https://www.coregen.com/about
- group: other
  title: The Science
  type: Science
  url: https://www.coregen.com/thescience
- group: other
  title: Preclinical Studies
  type: Research
  url: https://www.coregen.com/preclinicalstudies
- group: other
  title: Pipeline
  type: Product
  url: https://www.coregen.com/pipeline
- group: other
  title: ''
  type: Publications
  url: https://www.coregen.com/publications
- group: other
  title: Leadership
  type: Team
  url: https://www.coregen.com/leadership
- group: company
  title: News
  type: Newsroom
  url: https://www.coregen.com/news
- group: company
  title: ''
  type: Careers
  url: https://www.coregen.com/careers
- group: operate
  title: ''
  type: Contact
  url: https://www.coregen.com/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.coregen.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.coregen.com/terms-and-conditions
- group: other
  title: Forge Global
  type: SecondaryMarket
  url: https://forgeglobal.com/coregen_stock/
- group: commercial
  href: https://artifacts.apis.io/coregen/terms/coregen-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/coregen-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/coregen/privacy/coregen-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/coregen-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/coregen/eligibility/coregen-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/coregen-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/coregen/data-license/coregen-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/coregen-data-license.yml
coverage:
  checked: '2026-08-11'
  detail: CoRegen is a clinical-stage cancer cell-therapy company, not a software company — coregen.com is a nine-page Wix marketing and science site (about, the science, preclinical studies, pipeline, publications, leadership, news, careers, contact) where /developers, /docs, /api, /graphql, /mcp, /openapi.json and /llms.txt all return a real 404 (verified against a control path that also 404s), every /.well-known/* path returns a hard Wix HTTP 400 error page, and no developer subdomain (api./docs./developer./mcp.coregen.com) resolves in DNS.
  evidence:
  - status: 200
    url: https://www.coregen.com/
  - status: 404
    url: https://www.coregen.com/developers
  - status: 400
    url: https://www.coregen.com/openapi.json
  - status: 404
    url: https://www.coregen.com/llms.txt
  - status: 404
    url: https://www.coregen.com/api
  - status: 400
    url: https://www.coregen.com/.well-known/agent-card.json
  - status: 400
    url: https://www.coregen.com/.well-known/security.txt
  - status: 404
    url: https://www.coregen.com/definitely-not-a-real-path-abc123xyz
  reason: not-a-software-company
  state: none
created: '2026-08-11'
description: 'CoRegen, Inc. (CoRegen Science) is a clinical-stage biopharmaceutical company in Houston, Texas developing adoptive cell therapies for aggressive solid tumors. Its platform, licensed exclusively from the O''Malley Lab at Baylor College of Medicine, uses CRISPR gene editing to knock out the SRC-3 steroid receptor coactivator gene in regulatory T (Treg) cells, reprogramming them from immunosuppressors into tumor-killing effectors. The lead program, CRG-150, received FDA IND clearance for a first-in-human Phase 1/2a trial in advanced solid tumors, and the underlying science won the 2023 Cozzarelli Prize. CoRegen is a therapeutics organization, not a software company: it publishes a nine-page marketing and science site (about, the science, preclinical studies, pipeline, publications, leadership, news, careers, contact) and no developer program, API, SDK, or machine-readable specification of any kind.'
image: https://static.wixstatic.com/media/6bbba7_0128eda3793342649faba3890102b461~mv2.png
layout: provider
modified: '2026-08-11'
name: CoRegen
nav: Providers
network: true
overview: CoRegen is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Life Sciences, Oncology, and Cell Therapy.
random_paper: 19
score:
  band: minimal
  composite: 10.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 10.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.32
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
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  previous_composite: 10.3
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
screenshot: https://apis.io/screenshots/coregen/coregen-2026-09-02T145141.png
security:
- kind: domain-security
  name: CoRegen Domain Security
  slug: coregen-domain-security
  summary_line: TLSv1.3 · HSTS
slug: coregen
tags:
- Company
- Biotechnology
- Life Sciences
- Oncology
- Cell Therapy
- Immunotherapy
- Gene Editing
- Pharmaceuticals
- Clinical Stage
website: https://www.coregen.com/
---
