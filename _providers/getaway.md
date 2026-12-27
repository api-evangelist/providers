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
- group: auth
  title: ''
  type: Security
  url: https://hackerone.com/marriott?type=team&view_policy=true
- group: auth
  href: https://artifacts.apis.io/getaway/well-known/getaway-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/getaway-security.txt
- group: auth
  href: https://artifacts.apis.io/getaway/well-known/getaway-homes-and-villas-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/getaway-homes-and-villas-security.txt
- group: agent
  href: https://artifacts.apis.io/getaway/well-known/getaway-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getaway-well-known.yml
- group: other
  href: https://artifacts.apis.io/getaway/hosts/getaway-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/getaway-hosts.yml
- group: other
  href: https://artifacts.apis.io/getaway/vendors/getaway-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/getaway-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.marriott.com/about/terms-of-use.mi
- group: operate
  title: ''
  type: Support
  url: https://help.marriott.com/s/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.marriott.com/about/privacy.mi
- group: docs
  title: ''
  type: Documentation
  url: https://help.marriott.com/
- group: auth
  href: https://artifacts.apis.io/getaway/security/getaway-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/getaway-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/getaway/security/getaway-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getaway-domain-security.yml
- group: other
  title: Marriott International
  type: ParentCompany
  url: https://apis.io/providers/marriott-international/
- group: company
  title: ''
  type: Website
  url: https://www.marriott.com/brands/outdoor-collection/postcard-cabins.mi
coverage:
  checked: '2026-12-18'
  detail: Provider has no public developer portal, API documentation, or machine‑readable contract.
  evidence:
  - status: 200
    url: https://www.marriott.com/brands/outdoor-collection/postcard-cabins.mi
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: 'Getaway was a consumer hospitality startup that operated a network of minimalist tiny cabins ("Outposts") in nature within a couple hours'' drive of major US cities, letting people book short, disconnected nature escapes. Surfaced in the API Evangelist network as a portfolio company of cowboy-ventures (sector: consumer). The company was acquired by Marriott International and rebranded as "Postcard Cabins" under Marriott''s Outdoor Collection; the getaway.house domain now 301-redirects entirely to the Marriott Postcard Cabins brand page. Getaway operates a consumer booking website only and publishes no public developer portal, API, or documentation surface, so this profile carries identity metadata rather than API artifacts.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/getaway.png
layout: provider
modified: '2026-07-19'
name: Getaway
nav: Providers
network: true
overview: 'Getaway is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Hospitality, Travel, and Vacation Rentals.


  Getaway''s developer surface includes support, documentation, and 12 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 15.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.68
      facet: regulatory
      mean: 15.1
      score: 26.3
      weight: 0.15
    base: 13.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.01
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 58.9
    operational_transparency: 9.5
  previous_composite: 15.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/getaway/getaway-2026-07-25T215723.png
security:
- kind: domain-security
  name: Getaway Domain Security
  slug: getaway-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Getaway Vulnerability Disclosure
  slug: getaway-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: getaway
tags:
- Company
- Consumer
- Hospitality
- Travel
- Vacation Rentals
- Cabins
- Lodging
- Marriott
website: https://www.marriott.com/brands/outdoor-collection/postcard-cabins.mi
---
