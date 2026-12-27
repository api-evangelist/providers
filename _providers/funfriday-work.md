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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: platform
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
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
  score: 28.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: MCP endpoint for AI assistants to start games and check results.
  name: Fun Friday MCP
  slug: fun-friday-mcp
artifact_total: 4
common:
- group: design
  href: https://artifacts.apis.io/funfriday-work/conformance/funfriday-work-conformance.yml
  title: ''
  type: Conformance
  url: conformance/funfriday-work-conformance.yml
- group: agent
  href: https://artifacts.apis.io/funfriday-work/llms/funfriday-work-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/funfriday-work-llms.txt
- group: agent
  href: https://artifacts.apis.io/funfriday-work/mcp/funfriday-work-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/funfriday-work-mcp.yml
- group: auth
  href: https://artifacts.apis.io/funfriday-work/well-known/funfriday-work-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/funfriday-work-security.txt
- group: auth
  href: https://artifacts.apis.io/funfriday-work/well-known/funfriday-work-funfriday-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/funfriday-work-funfriday-security.txt
- group: agent
  href: https://artifacts.apis.io/funfriday-work/well-known/funfriday-work-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/funfriday-work-well-known.yml
- group: other
  href: https://artifacts.apis.io/funfriday-work/hosts/funfriday-work-hosts.yml
  title: ''
  type: Hosts
  url: hosts/funfriday-work-hosts.yml
- group: other
  href: https://artifacts.apis.io/funfriday-work/vendors/funfriday-work-vendors.yml
  title: ''
  type: Vendors
  url: vendors/funfriday-work-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.funfriday.work/terms
- group: auth
  title: ''
  type: Security
  url: https://www.funfriday.work/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.funfriday.work/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.funfriday.work/pricing
- group: start
  title: ''
  type: Login
  url: https://www.funfriday.work/sign-in
- group: docs
  title: ''
  type: Documentation
  url: https://www.funfriday.work/docs/mcp
- group: company
  title: ''
  type: Blog
  url: https://www.funfriday.work/blog
- group: auth
  href: https://artifacts.apis.io/funfriday-work/security/funfriday-work-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/funfriday-work-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/funfriday-work/security/funfriday-work-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/funfriday-work-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.funfriday.work/
coverage:
  checked: '2026-11-09'
  detail: Documentation is available in HTML/markdown but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract is published.
  evidence:
  - status: 200
    url: https://www.funfriday.work/docs/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-08'
description: Fun Friday provides free online team‑building games for remote and hybrid teams. Users join a room code to play trivia, drawing, guessing and other interactive activities that run directly in the browser with no downloads. The platform offers over twenty‑three activity types, seasonal events, and customizable settings for icebreakers, happy hours, and virtual happy‑hour games, helping teams stay engaged and connected across distances.
image: https://www.funfriday.work/opengraph-image
layout: provider
mcp_servers:
- description: Remote MCP server at www.funfriday.work.
  name: Fun Friday MCP Server
  slug: funfriday-work-mcp-yml
modified: '2026-11-08'
name: Fun Friday
nav: Providers
network: true
overview: 'Fun Friday is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Team Building, Remote Work, Online Games, Icebreaker, and Virtual Events.


  Fun Friday''s developer surface includes pricing, documentation, engineering blog, and 15 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 22.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.88
      facet: regulatory
      mean: 15.1
      score: 27.6
      weight: 0.15
    base: 20.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.52
  coverage:
    artifact_dirs: 12
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 76.7
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.5
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/funfriday-work/funfriday-work-2026-12-08T211053.png
security:
- kind: domain-security
  name: Fun Friday Domain Security
  slug: funfriday-work-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Fun Friday Vulnerability Disclosure
  slug: funfriday-work-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: funfriday-work
tags:
- Team Building
- Remote Work
- Online Games
- Icebreaker
- Virtual Events
website: https://www.funfriday.work/
---
