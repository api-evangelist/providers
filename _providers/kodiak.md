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
- group: other
  href: https://artifacts.apis.io/kodiak/hosts/kodiak-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kodiak-hosts.yml
- group: other
  href: https://artifacts.apis.io/kodiak/vendors/kodiak-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kodiak-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://kodiak.ai/
- group: company
  title: ''
  type: About
  url: https://kodiak.ai/company
- group: company
  title: ''
  type: Blog
  url: https://kodiak.ai/news
- group: company
  title: ''
  type: BlogRSS
  url: https://kodiak.ai/feed.xml
- group: operate
  title: ''
  type: Contact
  url: https://kodiak.ai/contact
- group: operate
  title: ''
  type: Support
  url: https://support.kodiak.ai/support/home
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kodiak.ai/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kodiak.ai/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/KodiakRobotics
- group: company
  title: ''
  type: Careers
  url: https://kodiak.ai/careers
- group: company
  title: ''
  type: Investors
  url: https://investors.kodiak.ai/
- group: agent
  href: https://artifacts.apis.io/kodiak/llms/kodiak-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kodiak-llms.txt
- group: agent
  href: https://artifacts.apis.io/kodiak/well-known/kodiak-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kodiak-well-known.yml
- group: auth
  href: https://artifacts.apis.io/kodiak/security/kodiak-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kodiak-domain-security.yml
- group: company
  title: ''
  type: InvestorRelations
  url: https://kodiak.ai/investors
- group: other
  title: ''
  type: Media
  url: https://kodiak.ai/media
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/kodiakai
- group: company
  title: ''
  type: Twitter
  url: https://x.com/KodiakRobotics
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UCRG0KWUWZF3Kq-nPZ8Td56A
- group: commercial
  href: https://artifacts.apis.io/kodiak/terms/kodiak-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/kodiak-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/kodiak/privacy/kodiak-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kodiak-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/kodiak/eligibility/kodiak-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/kodiak-eligibility.yml
coverage:
  checked: '2026-10-20'
  detail: Kodiak AI sells an autonomous trucking driver to fleet partners; kodiak.ai publishes no API docs or spec, api.kodiak.ai does not resolve, and support.kodiak.ai is a customer help desk.
  evidence:
  - status: 404
    url: https://kodiak.ai/openapi.json
  - status: 200
    url: https://kodiak.ai/llms.txt
  - status: 401
    url: https://support.kodiak.ai/mcp
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: Kodiak AI, Inc. (formerly Kodiak Robotics) is a Mountain View, California company building the Kodiak Driver, an AI-powered ground autonomy system for driverless trucking and defense vehicles. Founded in April 2018 by Don Burnette, Kodiak develops a purpose-built autonomous driving stack — sensor pods, 4D radar, sparse maps, and fallback systems — that integrates into third-party driving platforms rather than shipping a vehicle of its own. The company runs commercial driverless freight lanes in Texas, Oklahoma, Ohio and Indiana with partners including Atlas Energy Solutions, Maersk, Martin Brower, Roehl Transport, JB Hunt and Werner, and it adapts the same driver to defense and industrial missions with General Dynamics Land Systems, Textron Systems and the US Army. Kodiak raised a $125M Series B in 2021 with Lightspeed Venture Partners, Battery Ventures, CRV, SIP Global Partners and others participating, and became a public company through a business combination with Ares Acquisition
  Corporation II. Kodiak publishes a corporate web presence, a news/RSS feed and an llms.txt for agents, but does not currently operate a public developer program, API, or SDK surface.
image: https://images.prismic.io/kodiak/970b4048-fba9-4aed-b149-719ba24de0f1_preview.png
layout: provider
modified: '2026-10-20'
name: Kodiak AI
nav: Providers
network: true
overview: 'Kodiak AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Autonomous Vehicles, Robotics, Artificial Intelligence, and Trucking.


  Kodiak AI''s developer surface includes engineering blog, support, YouTube channel, and 21 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 12.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.61
      facet: regulatory
      mean: 15.1
      score: 11.0
      weight: 0.15
    base: 13.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.49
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
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 12.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kodiak/kodiak-2026-08-07T171305.png
security:
- kind: domain-security
  name: Kodiak AI Domain Security
  slug: kodiak-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: kodiak
tags:
- Company
- Autonomous Vehicles
- Robotics
- Artificial Intelligence
- Trucking
- Freight
- Logistics
- Transportation
- Defense
- Physical AI
website: https://kodiak.ai/
---
