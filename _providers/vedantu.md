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
    error_semantics: documented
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
  score: 2.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://www.vedantu.com
- group: company
  title: ''
  type: Blog
  url: https://www.vedantu.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.vedantu.com/v/contacts
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.vedantu.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.vedantu.com/tnc
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Vedantu
- group: agent
  href: https://artifacts.apis.io/vedantu/llms/vedantu-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vedantu-llms.txt
- group: design
  href: https://artifacts.apis.io/vedantu/errors/vedantu-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/vedantu-error-codes.yml
- group: build
  href: https://artifacts.apis.io/vedantu/packages/vedantu-packages.yml
  title: ''
  type: Packages
  url: packages/vedantu-packages.yml
- group: auth
  href: https://artifacts.apis.io/vedantu/security/vedantu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vedantu-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/vedantu/terms/vedantu-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/vedantu-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/vedantu/privacy/vedantu-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/vedantu-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/vedantu/eligibility/vedantu-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/vedantu-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/vedantu/ai-preferences/vedantu-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/vedantu-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/vedantu/data-license/vedantu-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/vedantu-data-license.yml
created: '2026-07-17'
description: Vedantu is an Indian online-learning (edtech) company headquartered in Bangalore that delivers LIVE interactive classes, recorded courses, offline centres, and one-to-one tutoring for school students from Class 1 to 12 and competitive-exam aspirants, covering CBSE, ICSE, IGCSE and major State Boards plus JEE, NEET, CUET and Olympiad preparation, alongside a large free library of NCERT solutions, revision notes, sample papers and study material. Backed by Accel, Vedantu is consumer-facing and operates no public developer API today; its only published integration surface is a legacy External-Integration (EI) kit for institutes on GitHub, though it does publish an llms.txt for agents.
image: https://avatars.githubusercontent.com/u/4867113?v=4
layout: provider
modified: '2026-07-21'
name: Vedantu
nav: Providers
network: true
overview: 'Vedantu is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Media, Education, EdTech, and E-Learning.


  Vedantu''s developer surface includes engineering blog, support, and 13 more developer resources.'
random_paper: 39
score:
  band: minimal
  composite: 9.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.87
      facet: regulatory
      mean: 18.4
      score: 5.9
      weight: 0.15
    base: 11.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.91
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 9.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/vedantu/vedantu-2026-09-02T165554.png
security:
- kind: domain-security
  name: Vedantu Domain Security
  slug: vedantu-domain-security
  summary_line: TLSv1.3 · DMARC
slug: vedantu
tags:
- Company
- Media
- Education
- EdTech
- E-Learning
- Tutoring
- Test Preparation
- India
website: https://www.vedantu.com
---
