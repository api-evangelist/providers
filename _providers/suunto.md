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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: platform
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: GraphQL API providing access to Suunto data and services.
  name: Suunto GraphQL API
  slug: suunto-graphql-api
artifact_total: 3
common:
- group: auth
  title: ''
  type: Security
  url: https://www.suunto.com/Privacy-Policy/
- group: agent
  href: https://artifacts.apis.io/suunto/llms/suunto-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/suunto-llms.txt
- group: auth
  href: https://artifacts.apis.io/suunto/well-known/suunto-suunto-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/suunto-suunto-security.txt
- group: auth
  href: https://artifacts.apis.io/suunto/well-known/suunto-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/suunto-security.txt
- group: agent
  href: https://artifacts.apis.io/suunto/well-known/suunto-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/suunto-well-known.yml
- group: other
  href: https://artifacts.apis.io/suunto/hosts/suunto-hosts.yml
  title: ''
  type: Hosts
  url: hosts/suunto-hosts.yml
- group: other
  href: https://artifacts.apis.io/suunto/vendors/suunto-vendors.yml
  title: ''
  type: Vendors
  url: vendors/suunto-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.suunto.com/
- group: auth
  href: https://artifacts.apis.io/suunto/security/suunto-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/suunto-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/suunto/security/suunto-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/suunto-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.suunto.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.suunto.com/Support/User-guides/
- group: operate
  title: ''
  type: Support
  url: https://www.suunto.com/Support/Suunto-Webshop/
- group: company
  title: ''
  type: Blog
  url: https://www.suunto.com/News/?category=news
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.suunto.com/Terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.suunto.com/Privacy-Policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.suunto.com/Products/sports-watches/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.suunto.com/Support/User-guides/
- group: start
  title: ''
  type: SignUp
  url: https://www.suunto.com/Redirects/For-navigation/Contact-information/
- group: commercial
  href: https://artifacts.apis.io/suunto/terms/suunto-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/suunto-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/suunto/privacy/suunto-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/suunto-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/suunto/eligibility/suunto-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/suunto-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/suunto/ai-preferences/suunto-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/suunto-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/suunto/data-license/suunto-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/suunto-data-license.yml
coverage:
  checked: '2026-10-14'
  detail: GraphQL endpoint returned a schema unrelated to Suunto, preventing verification of ownership.
  evidence:
  - status: 200
    url: https://tactical.suunto.com/api/graphql
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-14'
description: Suunto is a Finnish company that designs and manufactures sports watches, dive computers, compasses and accessories for outdoor enthusiasts. Founded in 1936, Suunto combines precision engineering with modern technology to provide reliable tools for athletes, adventurers and professionals. Their product range includes GPS-enabled watches, dive computers, heart rate monitors, and navigation instruments, all built to withstand harsh environments and support performance tracking.
layout: provider
modified: '2026-10-14'
name: Suunto
nav: Providers
network: true
overview: 'Suunto is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Sports, Wearables, Outdoor, and Navigation.


  Suunto''s developer surface includes documentation, support, engineering blog, pricing, getting-started guide, signup flow, and 18 more developer resources.'
random_paper: 6
score:
  band: thin
  composite: 35.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.84
      facet: regulatory
      mean: 15.1
      score: 20.7
      weight: 0.15
    base: 34.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.4
  coverage:
    artifact_dirs: 16
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 34.1
    developer_ergonomics: 27.9
    discoverability: 71.4
    operational_transparency: 23.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - finland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 35.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/suunto/suunto-2026-11-03T144122.png
security:
- kind: domain-security
  name: Suunto Domain Security
  slug: suunto-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Suunto Vulnerability Disclosure
  slug: suunto-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: suunto
tags:
- Company
- Sports
- Wearables
- Outdoor
- Navigation
website: https://www.suunto.com
---
