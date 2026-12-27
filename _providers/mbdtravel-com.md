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
    agent_skills: verified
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
  score: 4.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/mbdtravel-com/security/mbdtravel-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/mbdtravel-com-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/mbdtravel-com/llms/mbdtravel-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mbdtravel-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/mbdtravel-com/well-known/mbdtravel-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mbdtravel-com-security.txt
- group: agent
  href: https://artifacts.apis.io/mbdtravel-com/well-known/mbdtravel-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mbdtravel-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/mbdtravel-com/hosts/mbdtravel-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mbdtravel-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/mbdtravel-com/vendors/mbdtravel-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mbdtravel-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mbdtravel.com/en/terms
- group: start
  title: ''
  type: SignUp
  url: https://mbdtravel.com/en/register-your-business
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mbdtravel.com/en/privacy
- group: other
  title: ''
  type: Leadership
  url: https://mbdtravel.com/en/leadership
- group: company
  title: ''
  type: Blog
  url: https://mbdtravel.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/MBDTravel
- group: auth
  href: https://artifacts.apis.io/mbdtravel-com/security/mbdtravel-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mbdtravel-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mbdtravel-com/security/mbdtravel-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mbdtravel-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mbdtravel.com/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/mbdtravel/mbd-travel-claude-plugin
coverage:
  checked: '2026-11-18'
  detail: No public API documentation or machine‑readable contract was found for MBD Travel.
  evidence:
  - status: 404
    url: https://api.mbdtravel.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-11-18'
description: MBD Travel is a licensed travel agency based in Dubai, offering curated tours, experiences, and visa solutions across the region and beyond. The company creates journeys for travelers, providing tours in over 88 countries, hotel bookings, and personalized travel services, aiming to make travel seamless, enjoyable, and unforgettable.
image: https://mbdtravel.com/assets/brand/mbd_paylasim_1200x630.7988576297f0.png
layout: provider
modified: '2026-11-18'
name: MBD Travel
nav: Providers
network: true
overview: 'MBD Travel is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Travel, Tourism, United Arab Emirates, Tours, and Visa.


  MBD Travel''s developer surface includes signup flow, engineering blog, and 14 more developer resources.'
random_paper: 5
score:
  band: emerging
  composite: 16.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.02
      facet: regulatory
      mean: 15.1
      score: 21.9
      weight: 0.15
    base: 15.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.93
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 8.6
    discoverability: 67.9
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-arab-emirates
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.9
  provenance:
    mcp: unknown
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
screenshot: https://apis.io/screenshots/mbdtravel-com/mbdtravel-com-2026-12-08T230410.png
security:
- kind: domain-security
  name: MBD Travel Domain Security
  slug: mbdtravel-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: MBD Travel Vulnerability Disclosure
  slug: mbdtravel-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: mbdtravel-com
tags:
- Travel
- Tourism
- United Arab Emirates
- Tours
- Visa
website: https://mbdtravel.com/
---
