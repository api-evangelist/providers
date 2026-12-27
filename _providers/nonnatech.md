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
  url: https://nonnatech.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nonnatech.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nonnatech.com/privacy-policy/
- group: operate
  title: ''
  type: Support
  url: https://nonnatech.com/about/contact-information/
- group: operate
  title: ''
  type: FAQ
  url: https://nonnatech.com/faqs/
- group: company
  title: ''
  type: Blog
  url: https://nonnatech.com/about/awards-and-news/
- group: company
  title: ''
  type: BlogRSS
  url: https://nonnatech.com/feed/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/nonnatech
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/nonnatech
- group: auth
  href: https://artifacts.apis.io/nonnatech/security/nonnatech-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nonnatech-domain-security.yml
- group: design
  href: https://artifacts.apis.io/nonnatech/conformance/nonnatech-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nonnatech-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/nonnatech/plans/nonnatech-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nonnatech-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/nonnatech/llms/nonnatech-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nonnatech-llms.txt
- group: commercial
  href: https://artifacts.apis.io/nonnatech/terms/nonnatech-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/nonnatech-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/nonnatech/privacy/nonnatech-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/nonnatech-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/nonnatech/eligibility/nonnatech-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/nonnatech-eligibility.yml
coverage:
  checked: '2026-08-15'
  detail: Nonnatech ships an end-user clinician dashboard at app.nonnatech.com and markets EHR integration as a delivered service, but the word "API" appears nowhere on its 22-page WordPress site and every contract-discovery path (/openapi.json, /swagger.json, /graphql, /mcp, /api-docs, /llms.txt and all seven /.well-known/ documents) returns 404 on both the marketing host and the dashboard host.
  evidence:
  - status: 404
    url: https://app.nonnatech.com/openapi.json
  - status: 404
    url: https://app.nonnatech.com/graphql
  - status: 404
    url: https://nonnatech.com/developers
  - status: 404
    url: https://nonnatech.com/.well-known/api-catalog
  - status: 200
    url: https://nonnatech.com/page-sitemap.xml
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: Nonnatech is a New York-based remote patient monitoring (RPM) and virtual health company that provides HIPAA-secured technology and clinical services for healthcare providers. Its platform integrates biometric sensors and passive home devices to deliver real-time analytics, chronic condition management, and population health programs across hospitals, health systems, physician practices, payers, ACOs, home care, long-term care, and senior living communities. Nonnatech offers turnkey device ordering, EHR data integration, and optional clinical monitoring, with no upfront costs to providers and roughly 30-day implementation. Nonnatech is a 500 Global portfolio company. It does not publish a public developer program, API documentation, or developer portal.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/nonnatech.png
layout: provider
modified: '2026-08-15'
name: Nonnatech
nav: Providers
network: true
overview: 'Nonnatech is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Remote Patient Monitoring, Digital Health, and Telehealth.


  Nonnatech''s developer surface includes support, FAQ, engineering blog, and 13 more developer resources.'
plans:
- name: Nonnatech Plans Pricing
  plan_count: 0
  slug: nonnatech-plans-pricing
random_paper: 38
score:
  band: emerging
  composite: 11.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.22
      facet: regulatory
      mean: 12.1
      score: 10.6
      weight: 0.15
    base: 11.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.54
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 11.5
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 10.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/nonnatech/nonnatech-2026-08-07T185449.png
security:
- kind: domain-security
  name: Nonnatech Domain Security
  slug: nonnatech-domain-security
  summary_line: TLSv1.3
slug: nonnatech
tags:
- Company
- Healthcare
- Remote Patient Monitoring
- Digital Health
- Telehealth
- HIPAA
- Population Health
- Chronic Care
website: https://nonnatech.com
---
