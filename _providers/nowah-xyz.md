---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
- description: Destination and topic guides from Nowah.
  name: Nowah Travel Guides API
  slug: nowah-travel-guides-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/nowah-xyz/plans/nowah-xyz-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nowah-xyz-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/nowah-xyz/security/nowah-xyz-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/nowah-xyz-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/nowah-xyz/conformance/nowah-xyz-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nowah-xyz-conformance.yml
- group: agent
  href: https://artifacts.apis.io/nowah-xyz/llms/nowah-xyz-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nowah-xyz-llms.txt
- group: auth
  href: https://artifacts.apis.io/nowah-xyz/well-known/nowah-xyz-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/nowah-xyz-security.txt
- group: agent
  href: https://artifacts.apis.io/nowah-xyz/well-known/nowah-xyz-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nowah-xyz-well-known.yml
- group: other
  href: https://artifacts.apis.io/nowah-xyz/hosts/nowah-xyz-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nowah-xyz-hosts.yml
- group: other
  href: https://artifacts.apis.io/nowah-xyz/vendors/nowah-xyz-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nowah-xyz-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://nowah.xyz/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://nowah.xyz/press
- group: company
  title: ''
  type: Blog
  url: https://nowah.xyz/blog
- group: auth
  href: https://artifacts.apis.io/nowah-xyz/security/nowah-xyz-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/nowah-xyz-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/nowah-xyz/security/nowah-xyz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nowah-xyz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nowah.xyz/
- group: docs
  title: ''
  type: Documentation
  url: https://nowah.xyz/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nowah.xyz/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nowah.xyz/terms
created: '2026-11-19'
description: Nowah is an AI-powered travel assistant that simplifies flight, hotel, and eSIM bookings through conversational interactions. Founded in 2025, the remote team aims to democratize personalized travel planning, reduce the time spent comparing options, and provide a unified platform for itineraries, payments, and travel tools. The service offers real‑time fare searches, AI‑driven recommendations, and integrated eSIM mobile data, all accessible via web and mobile apps for iOS and Android. Nowah’s mission is to make travel planning as easy as texting a friend, eliminating the need for multiple tabs and generic booking sites.
image: https://nowah.xyz/opengraph-image
layout: provider
modified: '2026-11-19'
name: Nowah
nav: Providers
network: true
overview: 'Nowah is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Travel, Artificial Intelligence, Booking, eSIM, and Mobile.


  Nowah''s developer surface includes pricing, engineering blog, documentation, and 14 more developer resources.'
plans:
- name: Nowah Plans Pricing
  plan_count: 3
  slug: nowah-xyz-plans-pricing
random_paper: 29
score:
  band: emerging
  composite: 25.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.44
      facet: regulatory
      mean: 15.1
      score: 24.7
      weight: 0.15
    base: 23.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.08
  coverage:
    artifact_dirs: 11
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 76.8
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.1
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Nowah Domain Security
  slug: nowah-xyz-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Nowah Vulnerability Disclosure
  slug: nowah-xyz-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: nowah-xyz
tags:
- Travel
- Artificial Intelligence
- Booking
- eSIM
- Mobile
website: https://nowah.xyz/
---
