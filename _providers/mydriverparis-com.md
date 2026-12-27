---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: flavored
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 34.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: MyDriverParis Agentic Access
  operation_count: 3
  slug: mydriverparis-com-agentic-access
  summary_line: 3 operations · 2 acting
api_count: 1
apis:
- baseURL: https://www.mydriverparis.com/wp-json/mydriverparis/v1
  baseurl_source: declared
  description: 'REST endpoints on the MyDriverParis WordPress site that power the chauffeur booking flow: list vehicle classes and compute an exact quote. Protected by an X-API-Key header issued on request via contac'
  name: MyDriverParis Booking API
  slug: mydriverparis-booking-api
- description: Anonymous remote MCP server (streamable HTTP) for AI agents to get live quotes, create Stripe payment links for rides, book VIP Meet & Greet, resolve flights, trains and locations, and read service an
  name: MyDriverParis MCP Server
  slug: mydriverparis-mcp-server
artifact_total: 7
common:
- group: design
  href: https://artifacts.apis.io/mydriverparis-com/conventions/mydriverparis-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/mydriverparis-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/mydriverparis-com/conventions/mydriverparis-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mydriverparis-com-conventions.yml
- group: agent
  href: https://artifacts.apis.io/mydriverparis-com/agentic-access/mydriverparis-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mydriverparis-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/mydriverparis-com/rules/mydriverparis-com-rules.yml
  title: ''
  type: Spectral
  url: rules/mydriverparis-com-rules.yml
- group: design
  href: https://artifacts.apis.io/mydriverparis-com/conformance/mydriverparis-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mydriverparis-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mydriverparis-com/llms/mydriverparis-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mydriverparis-com-llms.txt
- group: other
  href: https://artifacts.apis.io/mydriverparis-com/a2a/mydriverparis-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/mydriverparis-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/mydriverparis-com/well-known/mydriverparis-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mydriverparis-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/mydriverparis-com/hosts/mydriverparis-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mydriverparis-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/mydriverparis-com/vendors/mydriverparis-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mydriverparis-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/mydriverparis-com/authentication/mydriverparis-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mydriverparis-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/mydriverparis-com/security/mydriverparis-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mydriverparis-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.mydriverparis.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.mydriverparis.com/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://www.mydriverparis.com/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mydriverparis.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mydriverparis.com/legal-notice/
- group: auth
  title: ''
  type: Authentication
  url: https://www.mydriverparis.com/auth.md
- group: agent
  title: ''
  type: LLMsTxt
  url: https://www.mydriverparis.com/llms.txt
created: '2026-12-11'
description: MyDriverParis is a premium private chauffeur service in Paris operating since 2012 with a Mercedes-Benz fleet, offering airport transfers, city-to-city rides, hourly disposition, private tours and VIP Meet & Greet across France and Europe. It publishes an anonymous remote MCP booking server for AI agents (quotes, Stripe payment links, Meet & Greet, flight and train lookup, policies), an OAuth-protected per-booking MCP endpoint, and a small X-API-Key REST API on its WordPress site that backs the MCP server.
image: https://www.mydriverparis.com/wp-content/uploads/2026/11/mydriverparis-private-chauffeur-paris-share.jpg
layout: provider
mcp_servers:
- description: Official remote MCP booking server for MyDriverParis (serverInfo mydriverparis 1.1.0, protocol 2025-03-26), advertised in https://www.mydriverparis.com/llms.txt and https://www.mydriverparis.com/.well
  name: MyDriverParis MCP Server
  slug: mydriverparis-mcp-server
modified: '2026-12-11'
name: MyDriverParis
nav: Providers
network: true
overview: 'MyDriverParis publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Booking API, and 1 more. Tagged areas include Company, Transportation, Chauffeur, Travel, and MCP.


  The MyDriverParis catalog on APIs.io includes 1 Spectral governance ruleset.


  MyDriverParis'' developer surface includes authentication, documentation, engineering blog, and 16 more developer resources.'
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 67
  extends:
  - spectral:oas
  name: MyDriverParis API Rules
  rule_count: 26
  severity_counts:
    error: 24
    hint: 0
    info: 1
    warn: 1
  slug: mydriverparis-com-rules
score:
  band: emerging
  composite: 22.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 22.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.02
  coverage:
    artifact_dirs: 17
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 13.1
    developer_ergonomics: 23.3
    discoverability: 85.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: MyDriverParis Authentication
  slug: mydriverparis-com-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: MyDriverParis Domain Security
  slug: mydriverparis-com-domain-security
  summary_line: TLSv1.2 · HSTS · DNSSEC · DMARC
slug: mydriverparis-com
tags:
- Company
- Transportation
- Chauffeur
- Travel
- MCP
- Booking
- Paris
website: https://www.mydriverparis.com
---
