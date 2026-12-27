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
  href: https://artifacts.apis.io/concordia-university-montr-al/llms/concordia-university-montr-al-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/concordia-university-montr-al-llms.txt
- group: other
  href: https://artifacts.apis.io/concordia-university-montr-al/hosts/concordia-university-montr-al-hosts.yml
  title: ''
  type: Hosts
  url: hosts/concordia-university-montr-al-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.concordia.ca/web/terms.html
- group: operate
  title: ''
  type: Support
  url: https://www.concordia.ca/students/otsenhakta/support/awards-bursaries.html
- group: start
  title: ''
  type: SignUp
  url: https://www.concordia.ca/about/shift/newsletter/2022/07/Register-LisePalmerWorkshop.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.concordia.ca/privacy.html
- group: company
  title: ''
  type: Newsroom
  url: https://www.concordia.ca/news/media-relations.html
- group: auth
  href: https://artifacts.apis.io/concordia-university-montr-al/security/concordia-university-montr-al-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/concordia-university-montr-al-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.concordia.ca
- group: commercial
  href: https://artifacts.apis.io/concordia-university-montr-al/terms/concordia-university-montr-al-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/concordia-university-montr-al-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/concordia-university-montr-al/privacy/concordia-university-montr-al-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/concordia-university-montr-al-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/concordia-university-montr-al/eligibility/concordia-university-montr-al-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/concordia-university-montr-al-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/concordia-university-montr-al/data-license/concordia-university-montr-al-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/concordia-university-montr-al-data-license.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.concordia.ca/research/cities-institute.html
  reason: no-developer-program
  state: none
created: '2026-10-23'
description: Concordia University Montréal is a public comprehensive university located in Montreal, Quebec, Canada. It offers a wide range of undergraduate, graduate and professional programs across four faculties, serving over 50,000 students. The university is known for its research initiatives, experiential learning, and community engagement, fostering innovation and interdisciplinary collaboration.
image: https://www.concordia.ca/content/concordia/en/research/cities-institute.social.png/1654029864448.jpg
layout: provider
modified: '2026-10-23'
name: Concordia University Montréal
nav: Providers
network: true
overview: 'Concordia University Montréal is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include University, Education, Canada, Montreal, and Higher Education.


  Concordia University Montréal''s developer surface includes support, signup flow, and 11 more developer resources.'
random_paper: 8
score:
  band: emerging
  composite: 13.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.15
      facet: regulatory
      mean: 18.4
      score: 10.7
      weight: 0.15
    base: 14.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.58
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/concordia-university-montr-al/concordia-university-montr-al-2026-11-03T125042.png
security:
- kind: domain-security
  name: Concordia University Montréal Domain Security
  slug: concordia-university-montr-al-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: concordia-university-montr-al
tags:
- University
- Education
- Canada
- Montreal
- Higher Education
- Company
website: https://www.concordia.ca
---
