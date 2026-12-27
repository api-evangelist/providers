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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/bag-borrow-or-steal/hosts/bag-borrow-or-steal-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bag-borrow-or-steal-hosts.yml
- group: other
  href: https://artifacts.apis.io/bag-borrow-or-steal/vendors/bag-borrow-or-steal-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bag-borrow-or-steal-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bagborroworsteal.com/termsandconditions
- group: start
  title: ''
  type: SignUp
  url: https://www.bagborroworsteal.com/join/signUpForEmails
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bagborroworsteal.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.bagborroworsteal.com/press
- group: auth
  href: https://artifacts.apis.io/bag-borrow-or-steal/security/bag-borrow-or-steal-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bag-borrow-or-steal-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.bagborroworsteal.com
- group: commercial
  href: https://artifacts.apis.io/bag-borrow-or-steal/terms/bag-borrow-or-steal-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bag-borrow-or-steal-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bag-borrow-or-steal/privacy/bag-borrow-or-steal-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bag-borrow-or-steal-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bag-borrow-or-steal/eligibility/bag-borrow-or-steal-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bag-borrow-or-steal-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bag-borrow-or-steal/ai-preferences/bag-borrow-or-steal-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bag-borrow-or-steal-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bag-borrow-or-steal/data-license/bag-borrow-or-steal-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bag-borrow-or-steal-data-license.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://forgeglobal.com/bag-borrow-or-steal_stock/
  reason: no-developer-program
  state: none
created: '2026-09-27'
description: 'Bag Borrow or Steal is a company surfaced via the API Evangelist harvest backlog (source: secondary-market) and added to the network as a stub for full-pipeline profiling.'
image: https://www.bagborroworsteal.com/images/tiles/logo_bbos_square.gif
layout: provider
modified: '2026-09-27'
name: Bag Borrow or Steal
nav: Providers
network: true
overview: 'Bag Borrow or Steal is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Handbags, Rentals, Authentication, and Accessories.


  Bag Borrow or Steal''s developer surface includes signup flow and 12 more developer resources.'
random_paper: 22
score:
  band: minimal
  composite: 10.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 11.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.74
  coverage:
    artifact_dirs: 11
    catalog_earned: 17.0
    catalog_earned_first_party: 0.0
    catalog_gap: 98.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 32.1
    operational_transparency: 0.0
  previous_composite: 10.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bag-borrow-or-steal/bag-borrow-or-steal-2026-10-11T101445.png
security:
- kind: domain-security
  name: Bag Borrow or Steal Domain Security
  slug: bag-borrow-or-steal-domain-security
  summary_line: TLSv1.3
slug: bag-borrow-or-steal
tags:
- Handbags
- Rentals
- Authentication
- Accessories
website: https://www.bagborroworsteal.com
---
