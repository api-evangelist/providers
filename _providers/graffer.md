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
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://graffer.jp
- group: company
  title: ''
  type: About
  url: https://graffer.jp/about
- group: other
  title: ''
  type: Company
  url: https://graffer.jp/company
- group: company
  title: ''
  type: Blog
  url: https://graffer-aistudio.jp/blog
- group: operate
  title: ''
  type: Support
  url: https://form.run/@graffer-contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://graffer.jp/legal/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://graffer.jp/legal/account-policy
- group: auth
  title: ''
  type: Compliance
  url: https://graffer.jp/legal/isms-policy
- group: auth
  href: https://artifacts.apis.io/graffer/security/graffer-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/graffer-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/graffer/security/graffer-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/graffer-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/graffer/terms/graffer-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/graffer-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/graffer/privacy/graffer-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/graffer-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/graffer/compliance/graffer-compliance.yml
  title: ''
  type: Attestations
  url: compliance/graffer-compliance.yml
- group: other
  href: https://artifacts.apis.io/graffer/eligibility/graffer-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/graffer-eligibility.yml
created: '2026-07-17'
description: 'Graffer, Inc. (株式会社グラファー) is a Tokyo-based GovTech and generative-AI company founded in 2017 whose mission is to change behavior and society through the power of products. It operates two pillars: the Graffer Platform, a suite of digital-government services for municipalities and national agencies (Smart Application for online applications, Procedure Guide, Window Reservation, and Graffer Call AI voice guidance), adopted by 179+ Japanese municipalities including Fukuoka, Sapporo, Kyoto, and Oita; and Graffer AI Solution, a generative-AI adoption offering for enterprises (consulting, training, and the Graffer AI Studio product). Graffer also runs the citizen-facing お悩みハンドブック benefits-discovery service and the Govtech Trends media. In 2023 it entered a capital and business alliance with Change Holdings. Surfaced as a 500 Global portfolio company; no public developer API is currently published.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/graffer.png
layout: provider
modified: '2026-07-19'
name: Graffer
nav: Providers
network: true
overview: 'Graffer is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, GovTech, Government, Artificial Intelligence, and Generative AI.


  Graffer''s developer surface includes engineering blog, support, and 12 more developer resources.'
random_paper: 13
score:
  band: emerging
  composite: 15.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.0
      facet: regulatory
      mean: 13.3
      score: 13.3
      weight: 0.15
    base: 15.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.16
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 15.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/graffer/graffer-2026-07-25T220205.png
security:
- kind: domain-security
  name: Graffer Domain Security
  slug: graffer-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Graffer Trust Center
  slug: graffer-trust-center
  summary_line: ISO 27001, ISO 27017, Privacy Mark
slug: graffer
tags:
- Company
- GovTech
- Government
- Artificial Intelligence
- Generative AI
- Digital Government
- Japan
- Software-as-a-Service
website: https://graffer.jp
---
