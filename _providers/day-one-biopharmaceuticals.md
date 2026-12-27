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
- group: company
  title: ''
  type: BlogRSS
  url: https://www.dayonebio.com/feed/
- group: auth
  href: https://artifacts.apis.io/day-one-biopharmaceuticals/security/day-one-biopharmaceuticals-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/day-one-biopharmaceuticals-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/day-one-biopharmaceuticals/well-known/day-one-biopharmaceuticals-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/day-one-biopharmaceuticals-well-known.yml
- group: agent
  href: https://artifacts.apis.io/day-one-biopharmaceuticals/llms/day-one-biopharmaceuticals-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/day-one-biopharmaceuticals-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.dayonebio.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.dayonebio.com/privacy-notice
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.dayonebio.com/terms-of-use
- group: operate
  title: Contact Us
  type: Support
  url: https://www.dayonebio.com/our-company/contact-us/
- group: company
  title: ''
  type: Investors
  url: https://ir.dayonebio.com/
- group: commercial
  href: https://artifacts.apis.io/day-one-biopharmaceuticals/terms/day-one-biopharmaceuticals-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/day-one-biopharmaceuticals-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/day-one-biopharmaceuticals/privacy/day-one-biopharmaceuticals-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/day-one-biopharmaceuticals-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/day-one-biopharmaceuticals/eligibility/day-one-biopharmaceuticals-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/day-one-biopharmaceuticals-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/day-one-biopharmaceuticals/data-license/day-one-biopharmaceuticals-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/day-one-biopharmaceuticals-data-license.yml
created: '2026-07-17'
description: Day One Biopharmaceuticals is a commercial-stage biopharmaceutical company developing and commercializing targeted therapies for people of all ages living with life-threatening diseases, with an initial focus on pediatric and rare cancers. Its lead product OJEMDA (tovorafenib) is an FDA-approved treatment for relapsed or refractory pediatric low-grade glioma, and its pipeline includes DAY301 and the antibody-drug conjugate Emi-Le. Headquartered in Brisbane, California, the company was acquired by and is now part of the Servier Group as of March 2026. Day One was surfaced as a portfolio company of Canaan Partners and added to the API Evangelist network; it maintains a corporate and investor-relations web presence but publishes no public developer API, SDK, or programmatic surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/day-one-biopharmaceuticals.png
layout: provider
modified: '2026-10-06'
name: Day One Biopharmaceuticals
nav: Providers
network: true
overview: 'Day One Biopharmaceuticals is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biopharmaceutical, Oncology, Pediatric Cancer, and Rare Disease.


  Day One Biopharmaceuticals'' developer surface includes support and 12 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 11.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 12.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.93
  coverage:
    artifact_dirs: 12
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
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 11.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/day-one-biopharmaceuticals/day-one-biopharmaceuticals-2026-07-25T211437.png
security:
- kind: domain-security
  name: Day One Biopharmaceuticals Domain Security
  slug: day-one-biopharmaceuticals-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: day-one-biopharmaceuticals
tags:
- Company
- Biopharmaceutical
- Oncology
- Pediatric Cancer
- Rare Disease
- Pharmaceuticals
- Biotechnology
- Life Sciences
- Servier Group
website: https://www.dayonebio.com
---
