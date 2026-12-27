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
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 28.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Trip1 provides hotel search and booking APIs. Documentation is at the Getting Started page.
  name: Trip1 API
  slug: trip1-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/trip1-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/trip1-com/conformance/trip1-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/trip1-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/trip1-com/llms/trip1-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trip1-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/trip1-com/mcp/trip1-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/trip1-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/trip1-com/well-known/trip1-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/trip1-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/trip1-com/hosts/trip1-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/trip1-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/trip1-com/vendors/trip1-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/trip1-com-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trip1.com/help/trust
- group: commercial
  title: ''
  type: TermsOfService
  url: https://trip1.com/terms-and-conditions
- group: operate
  title: ''
  type: Support
  url: https://trip1.com/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://trip1.com/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://trip1.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://trip1.com/help/getting-started/about-trip1/what-is-trip1
- group: auth
  href: https://artifacts.apis.io/trip1-com/security/trip1-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trip1-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://trip1.com/
created: '2026-11-27'
description: Trip1 is an online travel booking platform that allows users to search and book hotels worldwide, offering payment options with cryptocurrency. The service highlights over 3 million hotels across more than 190 countries, providing features such as curated collections, travel guides, events, and a blog. Trip1 emphasizes transparent pricing, flexible payment methods, and a support channel reachable via email or help center.
image: https://trip1.com/og-image?title=Book+Hotels+Online&subtitle=Pay+with+Crypto&image=https%3A%2F%2Fcdn.sanity.io%2Fimages%2Fcuzfgtex%2Fproduction%2F42fe1148cfe717b0145be4d0c1fed8063e6dd44c-1080x718.jpg%3Frect%3D0%2C76%2C1080%2C567%26w%3D1200%26h%3D630%26fm%3Djpg
layout: provider
mcp_servers:
- description: Remote MCP server at trip1.com.
  name: Trip1 MCP Server
  slug: trip1-com-mcp-yml
modified: '2026-11-27'
name: Trip1
nav: Providers
network: true
overview: 'Trip1 is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Travel, Booking, Cryptocurrency, Hotels, and Online.


  Trip1''s developer surface includes support, engineering blog, getting-started guide, and 12 more developer resources.'
random_paper: 20
score:
  band: emerging
  composite: 21.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.58
      facet: regulatory
      mean: 15.1
      score: 25.6
      weight: 0.15
    base: 19.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.09
  coverage:
    artifact_dirs: 12
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 24.9
    discoverability: 76.7
    operational_transparency: 0.0
  previous_composite: 21.1
  provenance:
    conformance: first-party
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Trip1 Domain Security
  slug: trip1-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: trip1-com
tags:
- Travel
- Booking
- Cryptocurrency
- Hotels
- Online
website: https://trip1.com/
---
