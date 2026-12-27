---
access_model:
  confidence: low
  gated_conflict: 'x-api-posture: private but 1 published API entry'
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
api_count: 1
apis:
- description: Developer portal for Celebal Technologies offering AI and data solutions.
  name: Celebal Technologies API
  slug: celebal-technologies-api
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://celebaltech.com
- group: company
  title: ''
  type: Blog
  url: https://celebaltech.com/about-us/resources/blogs
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://celebaltech.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://celebaltech.com/terms-and-conditions
- group: auth
  href: https://artifacts.apis.io/celebaltech/security/celebaltech-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/celebaltech-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://dev.celebaltech.com/
- group: commercial
  href: https://artifacts.apis.io/celebaltech/terms/celebaltech-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/celebaltech-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/celebaltech/privacy/celebaltech-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/celebaltech-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/celebaltech/eligibility/celebaltech-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/celebaltech-eligibility.yml
created: '2026-07-17'
description: Celebal Technologies is an enterprise data and AI consulting and engineering firm founded in 2016 and headquartered in Jaipur, India, with delivery across 13 countries and more than 3,000 certified professionals. It partners with organizations on digital transformation across Data Engineering, Generative AI, Machine Learning, Data Science, cloud and database migration, SAP Extend & Innovate, app modernization, and enterprise cloud integration, building on Microsoft Azure, Databricks, AWS, and SAP. Proprietary products include Konverto AI, CT VMS, CT Passport, CT Vision, Eagle Eye IQ, PuFF, and Chronify, serving manufacturing, retail & CPG, oil & gas, energy, BFSI, healthcare, media & entertainment, public sector, ITES, and education. Surfaced as a portfolio company of Norwest Venture Partners; no public API or developer surface was found.
image: https://ctwebsite2025.blob.core.windows.net/media/celebalwebsite2025/assets_webp/common/images/ct-logo.webp
layout: provider
modified: '2026-07-18'
name: Celebal Technologies
nav: Providers
network: true
overview: 'Celebal Technologies is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consulting, Artificial Intelligence, Data Engineering, and Machine Learning.


  Celebal Technologies'' developer surface includes engineering blog, documentation, and 7 more developer resources.'
random_paper: 12
score:
  band: emerging
  composite: 12.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.18
      facet: regulatory
      mean: 17.9
      score: 10.0
      weight: 0.15
    base: 13.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.39
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 12.4
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/celebaltech/celebaltech-2026-07-25T204849.png
security:
- kind: domain-security
  name: Celebal Technologies Domain Security
  slug: celebaltech-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: celebaltech
tags:
- Company
- Consulting
- Artificial Intelligence
- Data Engineering
- Machine Learning
- Cloud
- Generative AI
- Databricks
- Microsoft Azure
- Data Science
- Data
website: https://celebaltech.com
---
