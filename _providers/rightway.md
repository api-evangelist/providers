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
api_count: 1
apis:
- description: 'Undocumented private HTTP/JSON API at api.rightwayhealthcare.com that backs the Rightway member mobile apps (iOS/Android) and the member web app at member.rightwayhealthcare.com. The host is publicly '
  name: Rightway Member API
  slug: member-api
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/rightway/security/rightway-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rightway-domain-security.yml
- group: design
  href: https://artifacts.apis.io/rightway/conformance/rightway-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rightway-conformance.yml
- group: design
  href: https://artifacts.apis.io/rightway/lifecycle/rightway-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/rightway-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/rightway/llms/rightway-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rightway-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.rightwayhealthcare.com/
- group: company
  title: ''
  type: Blog
  url: https://www.rightwayhealthcare.com/resources/blog
- group: operate
  title: ''
  type: Support
  url: https://www.rightwayhealthcare.com/contact-us
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.rightwayhealthcare.com/members/get-help
- group: start
  title: ''
  type: Login
  url: https://member.rightwayhealthcare.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.rightwayhealthcare.com/terms-services
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rightwayhealthcare.com/privacy-policy
- group: auth
  title: ''
  type: Compliance
  url: https://www.rightwayhealthcare.com/compliance
- group: operate
  title: ''
  type: StatusPage
  url: https://status.rightwayhealthcare.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/roadmaphealthcare
- group: company
  title: ''
  type: Careers
  url: https://www.rightwayhealthcare.com/careers
- group: company
  title: ''
  type: Press
  url: https://www.rightwayhealthcare.com/press
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/rightway-healthcare
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/rightway_stock/
- group: commercial
  href: https://artifacts.apis.io/rightway/terms/rightway-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/rightway-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/rightway/privacy/rightway-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/rightway-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/rightway/eligibility/rightway-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/rightway-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/rightway/data-license/rightway-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/rightway-data-license.yml
created: '2026-08-02'
description: Rightway Healthcare is a New York-based healthcare navigation and pharmacy benefit management (PBM) company founded by Jordan Feldman and Dr. Theodore Feldman. It pairs a clinical care-navigation service — licensed pharmacists, nurses and care guides reachable by phone and in-app — with a fully transparent, 100% pass-through PBM that earns revenue from a single administrative fee rather than rebate spread. Rightway serves employers, health systems and public-sector plans covering roughly three million members, with named clients including Tyson Foods, TikTok and Zoom, and ships member-facing iOS, Android and web apps backed by a private mobile API. The company is HITRUST CSF certified and SOC 2 attested. It publishes no public developer program, API documentation or machine-readable API contract as of this profiling pass.
image: https://cdn.sanity.io/images/c67aqxu5/production/8ebd5e736e6fed503510282e4032d6a90c9041e5-2400x1260.png
layout: provider
modified: '2026-08-02'
name: Rightway
nav: Providers
network: true
overview: 'Rightway is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Pharmacy Benefits, PBM, and Care Navigation.


  Rightway''s developer surface includes engineering blog, support, and 20 more developer resources.'
random_paper: 39
score:
  band: emerging
  composite: 23.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.21
      facet: regulatory
      mean: 16.6
      score: 18.0
      weight: 0.15
    base: 22.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.12
  coverage:
    artifact_dirs: 13
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 75.0
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 23.1
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 18.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/rightway/rightway-2026-09-02T153819.png
security:
- kind: domain-security
  name: Rightway Domain Security
  slug: rightway-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: rightway
tags:
- Company
- Healthcare
- Pharmacy Benefits
- PBM
- Care Navigation
- Health Insurance
- Employee Benefits
- Digital Health
- HIPAA
website: https://www.rightwayhealthcare.com/
---
