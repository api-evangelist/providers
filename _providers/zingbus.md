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
- group: agent
  href: https://artifacts.apis.io/zingbus/llms/zingbus-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zingbus-llms.txt
- group: other
  href: https://artifacts.apis.io/zingbus/hosts/zingbus-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/zingbus-hosts.yml
- group: company
  title: ''
  type: Website
  url: https://www.zingbus.com/
- group: auth
  href: https://artifacts.apis.io/zingbus/security/zingbus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zingbus-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://www.zingbus.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://www.zingbus.com/help
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.zingbus.com/tnc
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.zingbus.com/policies
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.zingbus.com/policies
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/zingbus
coverage:
  checked: '2026-12-24'
  detail: 'zingbus is a consumer bus-ticketing site and app: its llms.txt, homepage navigation, help, operator and policy pages name no API, docs or partner integration program, /developers and /api return 404, api.zingbus.com does not resolve, and no GitHub org or npm/PyPI package exists.'
  evidence:
  - status: 200
    url: https://www.zingbus.com/
  - status: 200
    url: https://www.zingbus.com/llms.txt
  - status: 404
    url: https://www.zingbus.com/developers
  - status: 404
    url: https://www.zingbus.com/api
  - status: 200
    url: https://www.zingbus.com/operator
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: zingbus is an Indian premium inter-city bus travel platform operated by Gozing Technology Private Limited (Gurugram, Haryana), backed by Y Combinator. It sells AC and non-AC Volvo, sleeper and multi-axle bus tickets online and through its iOS and Android apps, with live bus tracking, zingbus Lounges at departure hubs, the ZingPrime membership, zingbus Maxx luxury sleepers and zing Electric shared cabs for last-mile pickup, and it partners with private bus operators. It publishes no public developer program, API documentation or machine-readable API contract.
image: https://d1flzashw70bti.cloudfront.net/next-gen/images/zingbus-og-1200x630_1789553782009.webp
layout: provider
modified: '2026-12-24'
name: zingbus
nav: Providers
network: true
overview: 'zingbus is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Transportation, Travel, Bus Booking, and Mobility.


  zingbus'' developer surface includes engineering blog, support, and 8 more developer resources.'
random_paper: 10
score:
  band: minimal
  composite: 9.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.44
      facet: regulatory
      mean: 15.1
      score: 12.2
      weight: 0.15
    base: 10.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.91
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: zingbus Domain Security
  slug: zingbus-domain-security
  summary_line: TLSv1.3
slug: zingbus
tags:
- Company
- Transportation
- Travel
- Bus Booking
- Mobility
- India
- Consumer
website: https://www.zingbus.com/
---
