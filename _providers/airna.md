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
  href: https://artifacts.apis.io/airna/security/airna-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/airna-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://airna.com/
- group: company
  title: ''
  type: Blog
  url: https://airna.com/news/
- group: company
  title: ''
  type: BlogRSS
  url: https://airna.com/feed/
- group: operate
  title: ''
  type: Contact
  url: https://airna.com/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://airna.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://airna.com/privacy-policy
- group: company
  title: ''
  type: Careers
  url: https://airna.com/join-us/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/airna-bio
- group: other
  title: ''
  type: InvestmentProfile
  url: https://forgeglobal.com/airna_stock/
- group: commercial
  href: https://artifacts.apis.io/airna/terms/airna-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/airna-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/airna/privacy/airna-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/airna-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/airna/eligibility/airna-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/airna-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/airna/ai-preferences/airna-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/airna-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/airna/data-license/airna-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/airna-data-license.yml
coverage:
  checked: '2026-08-06'
  detail: AIRNA is a clinical-stage RNA editing biotechnology company whose product is an oligonucleotide therapeutic (lead program AIR-001 for AATD), not software; airna.com is a WordPress marketing site with no developer, API or documentation section, and every contract-discovery path returned 404.
  evidence:
  - status: 404
    url: https://airna.com/openapi.json
  - status: 404
    url: https://airna.com/developers
  - status: 404
    url: https://airna.com/.well-known/agent-card.json
  - status: 404
    url: https://airna.com/.well-known/security.txt
  - status: 404
    url: https://airna.com/llms.txt
  - status: 401
    url: https://airna.com/wp-json/mcp/mcp-adapter-default-server
  reason: not-a-software-company
  state: none
created: '2026-08-06'
description: AIRNA Corporation is a clinical-stage biotechnology company developing precision RNA editing therapeutics based on ADAR (adenosine deaminase acting on RNA), a naturally occurring human protein the company redirects to convert adenosine to inosine at a targeted RNA site — changing protein function without permanently altering DNA. Its oligonucleotide medicines are designed for durable, reversible and repeatable dosing. The lead program, AIR-001, targets alpha-1 antitrypsin deficiency (AATD), alongside cardiometabolic RNA editing programs spanning rare genetic disorders and common conditions. Founded by scientific pioneers of ADAR editing, AIRNA operates from Cambridge, Massachusetts and Tübingen, Germany (AIRNA Bio Germany GmbH). AIRNA publishes no public API, developer portal, SDK, or machine-readable specification; therapeutics, not software, are the product.
image: https://airna.com/wp-content/uploads/2025/03/AIRNA-logo.png
layout: provider
modified: '2026-08-06'
name: AIRNA
nav: Providers
network: true
overview: 'AIRNA is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Therapeutics, RNA Editing, and Genetic Medicine.


  AIRNA''s developer surface includes engineering blog and 14 more developer resources.'
random_paper: 3
score:
  band: minimal
  composite: 11.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 11.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.02
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 11.0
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
screenshot: https://apis.io/screenshots/airna/airna-2026-08-07T161106.png
security:
- kind: domain-security
  name: AIRNA Domain Security
  slug: airna-domain-security
  summary_line: TLSv1.3 · DMARC
slug: airna
tags:
- Company
- Biotechnology
- Therapeutics
- RNA Editing
- Genetic Medicine
- Life Sciences
- Rare Disease
- Pharmaceuticals
website: https://airna.com/
---
