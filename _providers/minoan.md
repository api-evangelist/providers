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
  url: https://minoan.com/
- group: company
  title: ''
  type: Blog
  url: https://minoan.com/blog
- group: start
  title: ''
  type: SignUp
  url: https://minoan.com/join-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://minoan.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://minoan.com/privacy
- group: agent
  href: https://artifacts.apis.io/minoan/llms/minoan-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/minoan-llms.txt
- group: agent
  href: https://artifacts.apis.io/minoan/well-known/minoan-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/minoan-well-known.yml
- group: auth
  href: https://artifacts.apis.io/minoan/well-known/minoan-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/minoan-security.txt
- group: auth
  href: https://artifacts.apis.io/minoan/security/minoan-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/minoan-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://minoan.com/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/minoan/security/minoan-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/minoan-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/minoan/terms/minoan-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/minoan-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/minoan/privacy/minoan-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/minoan-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/minoan/eligibility/minoan-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/minoan-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/minoan/ai-preferences/minoan-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/minoan-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/minoan/data-license/minoan-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/minoan-data-license.yml
created: '2026-07-17'
description: Minoan is a hospitality procurement and shoppable-stays platform. Short-term-rental hosts, property managers, hotels, and interior designers source furniture, decor, and home goods at insider/trade pricing through Minoan's purchasing platform, and earn revenue share when guests buy the items they experienced during a stay. Founded to turn every hosted space into a shoppable showroom, Minoan connects properties to hundreds of home-and-lifestyle brands and handles sourcing, checkout, and fulfillment. Backed by Accel. As of this profile Minoan exposes no public developer API; this record captures its public web, security, and llms.txt surface.
image: https://storage.googleapis.com/minoan-images/minoan%20website%20redesign/hero_image.webp
layout: provider
modified: '2026-07-20'
name: Minoan
nav: Providers
network: true
overview: 'Minoan is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Hospitality, E-Commerce, and Procurement.


  Minoan''s developer surface includes engineering blog, signup flow, and 14 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 16.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.02
      facet: regulatory
      mean: 15.1
      score: 21.9
      weight: 0.15
    base: 15.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.16
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 16.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/minoan/minoan-2026-08-07T172956.png
security:
- kind: domain-security
  name: Minoan Domain Security
  slug: minoan-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Minoan Vulnerability Disclosure
  slug: minoan-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: minoan
tags:
- Company
- Consumer
- Hospitality
- E-Commerce
- Procurement
- Short-Term Rental
- Home Decor
- Retail
website: https://minoan.com/
---
