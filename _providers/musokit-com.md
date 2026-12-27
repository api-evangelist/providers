---
access_model:
  confidence: low
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/musokit-com/llms/musokit-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/musokit-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/musokit-com/mcp/musokit-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/musokit-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/musokit-com/hosts/musokit-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/musokit-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/musokit-com/vendors/musokit-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/musokit-com-vendors.yml
- group: company
  title: ''
  type: Blog
  url: https://musokit.com/blog/
- group: auth
  href: https://artifacts.apis.io/musokit-com/security/musokit-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/musokit-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://musokit.com/
- group: company
  title: ''
  type: About
  url: https://musokit.com/about
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://musokit.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://musokit.com/terms
- group: operate
  title: ''
  type: Contact
  url: https://musokit.com/contact
- group: operate
  title: ''
  type: Support
  url: https://musokit.com/support
coverage:
  checked: '2026-11-19'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found despite probing known hosts.
  evidence:
  - status: 404
    url: https://musokit.com/openapi.json
  - status: 404
    url: https://api.musokit.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-18'
description: MusoKit provides a free collection of browser‑based music tools for musicians, producers, and students. All tools run entirely in the browser with no accounts, downloads, or paywalls. Features include a tuner, metronome, drum machine, chord finder, scale explorer, and more, offering over 15 tools and 400+ reference pages.
image: https://musokit.com/og-images/homepage.png
layout: provider
mcp_servers:
- description: Remote MCP server at musokit.com.
  name: MusoKit MCP Server
  slug: musokit-com-mcp-yml
modified: '2026-11-18'
name: MusoKit
nav: Providers
network: true
overview: 'MusoKit is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Music Tools, Tuner, Metronome, Drum Machine, and Music Theory.


  MusoKit''s developer surface includes engineering blog, support, and 10 more developer resources.'
random_paper: 24
score:
  band: minimal
  composite: 9.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 10.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.64
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 7.0
    discoverability: 58.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.6
  provenance:
    mcp: first-party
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
security:
- kind: domain-security
  name: MusoKit Domain Security
  slug: musokit-com-domain-security
  summary_line: TLSv1.3
slug: musokit-com
tags:
- Music Tools
- Tuner
- Metronome
- Drum Machine
- Music Theory
- Producers
- Musicians
website: https://musokit.com/
---
