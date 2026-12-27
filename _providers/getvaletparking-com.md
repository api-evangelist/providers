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
    mcp_registry_listing: hosted
    mcp_server: documented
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 7.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public read-only MCP server backed by the GetValetParking.com directory of US valet parking operators. Discover operators by coordinates or city slug, filter by 9 service types, and fetch full operato
  name: Get Valet Parking MCP
  slug: get-valet-parking-mcp
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/getvaletparking-com/security/getvaletparking-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/getvaletparking-com-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/getvaletparking-com/llms/getvaletparking-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getvaletparking-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/getvaletparking-com/mcp/getvaletparking-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/getvaletparking-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/getvaletparking-com/well-known/getvaletparking-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/getvaletparking-com-security.txt
- group: agent
  href: https://artifacts.apis.io/getvaletparking-com/well-known/getvaletparking-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getvaletparking-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/getvaletparking-com/hosts/getvaletparking-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getvaletparking-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/getvaletparking-com/vendors/getvaletparking-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getvaletparking-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getvaletparking.com/terms/
- group: operate
  title: ''
  type: Support
  url: https://getvaletparking.com/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getvaletparking.com/privacy/
- group: start
  title: ''
  type: Login
  url: https://backend.getvaletparking.com/admin/login
- group: docs
  title: ''
  type: Documentation
  url: https://getvaletparking.com/mcp/docs
- group: company
  title: ''
  type: Blog
  url: https://getvaletparking.com/blog/
- group: auth
  href: https://artifacts.apis.io/getvaletparking-com/security/getvaletparking-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/getvaletparking-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/getvaletparking-com/security/getvaletparking-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getvaletparking-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getvaletparking.com/
created: '2026-11-10'
description: Get Valet Parking is an online platform that connects users with vetted valet parking companies across the United States. It offers a searchable directory, cost calculator, and booking tools for events, hotels, restaurants, and venues, helping customers compare services, pricing, and availability to secure reliable valet services.
image: https://getvaletparking.com/og-default.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.getvaletparking.com.
  name: Get Valet Parking MCP Server
  slug: getvaletparking-com-mcp-yml
modified: '2026-11-10'
name: Get Valet Parking
nav: Providers
network: true
overview: 'Get Valet Parking is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Valet, Parking, Directory, Booking, and Services.


  Get Valet Parking''s developer surface includes support, documentation, engineering blog, and 13 more developer resources.'
random_paper: 12
score:
  band: emerging
  composite: 19.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.84
      facet: regulatory
      mean: 15.1
      score: 20.7
      weight: 0.15
    base: 18.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.38
  coverage:
    artifact_dirs: 11
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 85.0
    operational_transparency: 9.5
  previous_composite: 19.4
  provenance:
    mcp: first-party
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
screenshot: https://apis.io/screenshots/getvaletparking-com/getvaletparking-com-2026-12-08T212233.png
security:
- kind: domain-security
  name: Get Valet Parking Domain Security
  slug: getvaletparking-com-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Get Valet Parking Vulnerability Disclosure
  slug: getvaletparking-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: getvaletparking-com
tags:
- Valet
- Parking
- Directory
- Booking
- Services
website: https://getvaletparking.com/
---
