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
  href: https://artifacts.apis.io/korro-bio/security/korro-bio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/korro-bio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://korrobio.com/
- group: company
  title: ''
  type: InvestorRelations
  url: https://ir.korrobio.com/
- group: company
  title: ''
  type: Careers
  url: https://korrobio.com/careers/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://korrobio.com/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://korrobio.com/privacy-policy/
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/korro-bio_stock/
- group: commercial
  href: https://artifacts.apis.io/korro-bio/terms/korro-bio-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/korro-bio-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/korro-bio/privacy/korro-bio-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/korro-bio-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/korro-bio/eligibility/korro-bio-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/korro-bio-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/korro-bio/data-license/korro-bio-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/korro-bio-data-license.yml
coverage:
  checked: '2026-08-23'
  detail: 'Korro Bio is a clinical-stage RNA-editing biopharmaceutical company (Nasdaq: KRRO) whose product is a drug pipeline, not software — there is no developer program, no API, no SDK on npm or PyPI and no GitHub organization; korrobio.com is a WordPress marketing site that answers every path, including the root, with a SiteGround robot-challenge (HTTP 202), and api./dev./docs./developer./mcp. are wildcard DNS to the same address rather than real hosts.'
  evidence:
  - status: 202
    url: https://korrobio.com/
  - status: 202
    url: https://korrobio.com/openapi.json
  - status: 404
    url: https://ir.korrobio.com/.well-known/security.txt
  - status: 404
    url: https://ir.korrobio.com/llms.txt
  - status: 200
    url: https://ir.korrobio.com/
  - status: 200
    url: https://api.github.com/search/users?q=korro+bio
  reason: not-a-software-company
  state: none
created: '2026-08-23'
description: 'Korro Bio, Inc. (Nasdaq: KRRO) is a Cambridge, Massachusetts clinical-stage biopharmaceutical company developing a new class of genetic medicines based on programmable RNA editing. Its proprietary OPERA (Oligonucleotide Promoted Editing of RNA) platform pairs data-driven oligonucleotide design and machine-learning optimization with linker chemistry and tissue-directed delivery to recruit the body''s own ADAR enzymes and make a precise, transient single-base edit to a native mRNA transcript — editing RNA rather than DNA so the change is tunable and reversible. The company was created and incubated by Atlas Venture with New Enterprise Associates in October 2019, raised a $91.5M Series A and a $116M Series B, and became public in 2023 through a merger with Frequency Therapeutics alongside a $117M private placement. Its pipeline targets liver and central nervous system indications and includes KRRO-110 (the REWRITE Phase 1/2a study in alpha-1 antitrypsin deficiency), KRRO-111 and
  KRRO-121, which holds EMA orphan drug designation for urea cycle disorders. Korro Bio sells therapeutics, not software: it operates no developer program, publishes no API, SDK or machine-readable specification, and maintains no public source-code organization.'
layout: provider
modified: '2026-08-23'
name: Korro Bio
nav: Providers
network: true
overview: Korro Bio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Pharmaceuticals, RNA Editing, and Genetic Medicine.
random_paper: 36
score:
  band: minimal
  composite: 5.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.68
      facet: regulatory
      mean: 12.1
      score: 0.9
      weight: 0.15
    base: 7.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.34
  coverage:
    artifact_dirs: 9
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  previous_composite: 5.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 0.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/korro-bio/korro-bio-2026-09-02T150137.png
security:
- kind: domain-security
  name: Korro Bio Domain Security
  slug: korro-bio-domain-security
  summary_line: TLSv1.3 · DMARC
slug: korro-bio
tags:
- Company
- Biotechnology
- Pharmaceuticals
- RNA Editing
- Genetic Medicine
- Drug Discovery
- Life Sciences
- Clinical Trials
- Rare Disease
- Research
website: https://korrobio.com/
---
