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
    agent_skills: documented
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
  score: 1.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Guides and resources for hoteliers covering website design, personalization, and meeting business growth.
  name: Guides
  slug: guides
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/the-hotels-network/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.thehotelsnetwork.com/
- group: agent
  href: https://artifacts.apis.io/the-hotels-network/llms/the-hotels-network-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/the-hotels-network-llms.txt
- group: auth
  href: https://artifacts.apis.io/the-hotels-network/well-known/the-hotels-network-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/the-hotels-network-support-security.txt
- group: agent
  href: https://artifacts.apis.io/the-hotels-network/well-known/the-hotels-network-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/the-hotels-network-well-known.yml
- group: other
  href: https://artifacts.apis.io/the-hotels-network/hosts/the-hotels-network-hosts.yml
  title: ''
  type: Hosts
  url: hosts/the-hotels-network-hosts.yml
- group: other
  href: https://artifacts.apis.io/the-hotels-network/vendors/the-hotels-network-vendors.yml
  title: ''
  type: Vendors
  url: vendors/the-hotels-network-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://support.thehotelsnetwork.com/en/
- group: commercial
  title: ''
  type: Pricing
  url: https://thehotelsnetwork.com/en/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://thehotelsnetwork.com/en/press
- group: start
  title: ''
  type: Login
  url: https://thehotelsnetwork.com/en/login
- group: company
  title: ''
  type: Blog
  url: https://blog.thehotelsnetwork.com
- group: auth
  href: https://artifacts.apis.io/the-hotels-network/security/the-hotels-network-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/the-hotels-network-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/the-hotels-network/security/the-hotels-network-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/the-hotels-network-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://thehotelsnetwork.com/
- group: docs
  title: ''
  type: Documentation
  url: https://thehotelsnetwork.com/en/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://thehotelsnetwork.com/en/docs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://thehotelsnetwork.com/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://thehotelsnetwork.com/en/privacy
coverage:
  checked: '2026-11-16'
  detail: The provider's documentation pages contain guides but no discoverable OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL specifications.
  evidence:
  - status: 200
    url: https://info.thehotelsnetwork.com/guides
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-16'
description: The Hotels Network (THN) is an AI‑powered direct booking growth platform serving over 20,000 hotels across 100+ countries. It provides website personalization, predictive analytics, and autonomous optimization to help hotels increase direct bookings and reduce OTA dependency. THN has won the HotelTechAward for Best Direct Booking Tool for four consecutive years (2023‑2026).
layout: provider
modified: '2026-11-16'
name: The Hotels Network
nav: Providers
network: true
overview: 'The Hotels Network is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Hotel Tech, Artificial Intelligence, Direct Booking, Hospitality, and Software-as-a-Service.


  The Hotels Network''s developer surface includes support, pricing, engineering blog, documentation, and 15 more developer resources.'
random_paper: 4
score:
  band: emerging
  composite: 15.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.18
      facet: regulatory
      mean: 15.1
      score: 7.2
      weight: 0.15
    base: 16.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.13
  coverage:
    artifact_dirs: 11
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 13.3
    discoverability: 73.2
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.1
  provenance:
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: The Hotels Network Domain Security
  slug: the-hotels-network-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: The Hotels Network Trust Center
  slug: the-hotels-network-trust-center
  summary_line: SOC 2, GDPR
slug: the-hotels-network
tags:
- Hotel Tech
- Artificial Intelligence
- Direct Booking
- Hospitality
- Software-as-a-Service
website: https://thehotelsnetwork.com/
---
