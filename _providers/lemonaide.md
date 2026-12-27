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
  href: https://artifacts.apis.io/lemonaide/security/lemonaide-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lemonaide-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lemonaide.co.th/
- group: company
  title: ''
  type: Blog
  url: https://lemonaide.co.th/news/
- group: operate
  title: ''
  type: Support
  url: https://lemonaide.co.th/join-us/
- group: start
  title: ''
  type: SignUp
  url: https://lemonaide.co.th/join-us/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lemonaide.co.th/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lemonaide.co.th/privacy-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/lemonaidegroup
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/Lemonaidethailand/
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/lemonaide_official/
- group: design
  href: https://artifacts.apis.io/lemonaide/conformance/lemonaide-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lemonaide-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lemonaide/llms/lemonaide-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lemonaide-llms.txt
- group: commercial
  href: https://artifacts.apis.io/lemonaide/terms/lemonaide-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/lemonaide-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/lemonaide/privacy/lemonaide-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/lemonaide-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/lemonaide/eligibility/lemonaide-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/lemonaide-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/lemonaide/data-license/lemonaide-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/lemonaide-data-license.yml
created: '2026-07-17'
description: Lemonaide is a Bangkok-headquartered B2B used-car and insurtech platform operating across Southeast Asia, positioning itself as a technology and services layer that reduces asymmetric information in the automotive market. The company sells software to used-car dealerships and insurers, including a Dealer Management System, a Dealer CRM with microtargeting, and a Digital Escrow settlement product, alongside operated services such as after-sales BPO, warranty third-party administration, 24-hour digital roadside assistance, vehicle inspection, and repair-workshop audit assessment. Lemonaide states that more than 2,000 dealers use its platform and names Carro, Carsome, and Toyota Sure among its partners. It is backed by 500 Global. As of this enrichment pass Lemonaide publishes no public developer portal, API documentation, or machine-readable API surface.
image: https://lemonaide.co.th/wp-content/uploads/2024/04/lemonaide-logo.png
layout: provider
modified: '2026-07-19'
name: Lemonaide
nav: Providers
network: true
overview: 'Lemonaide is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Automotive, Used Cars, Insurance, and Insurtech.


  Lemonaide''s developer surface includes engineering blog, support, signup flow, and 13 more developer resources.'
random_paper: 22
score:
  band: minimal
  composite: 10.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.07
      facet: regulatory
      mean: 16.6
      score: 9.5
      weight: 0.15
    base: 11.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.92
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - thailand
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 10.9
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 9.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lemonaide/lemonaide-2026-07-25T224847.png
security:
- kind: domain-security
  name: Lemonaide Domain Security
  slug: lemonaide-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: lemonaide
tags:
- Company
- Automotive
- Used Cars
- Insurance
- Insurtech
- Dealer Management
- Software-as-a-Service
- Southeast Asia
- Thailand
- Escrow
website: https://lemonaide.co.th/
---
