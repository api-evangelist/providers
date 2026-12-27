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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://getcabal.com
- group: company
  title: ''
  type: About
  url: https://getcabal.com/about
- group: company
  title: ''
  type: Blog
  url: https://getcabal.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://getcabal.com/pricing
- group: agent
  href: https://artifacts.apis.io/cabal/mcp/cabal-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cabal-mcp.yml
- group: agent
  href: https://artifacts.apis.io/cabal/llms/cabal-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cabal-llms.txt
- group: agent
  href: https://artifacts.apis.io/cabal/well-known/cabal-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cabal-well-known.yml
- group: auth
  href: https://artifacts.apis.io/cabal/well-known/cabal-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cabal-security.txt
- group: auth
  href: https://artifacts.apis.io/cabal/well-known/cabal-security.txt
  title: ''
  type: Security
  url: well-known/cabal-security.txt
- group: auth
  href: https://artifacts.apis.io/cabal/security/cabal-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cabal-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cabal/security/cabal-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cabal-domain-security.yml
created: '2026-07-17'
description: Cabal is an AI-powered relationship-intelligence and warm-introduction platform that turns an organization's professional relationships into warm introductions. It infers connections across millions of professional records without CSV uploads or calendar syncs, letting teams "ask who's connected to anyone." Cabal serves VC platform / deal-sourcing teams, sales organizations, and investor-relations and partnerships teams, and ships Cabal Mail for bulk personalized outreach (company updates, LP communications, strategic asks). The relationship graph is queryable through in-app chat, Claude and ChatGPT via the Model Context Protocol (MCP), a Slack bot, or an API. Backed by Craft Ventures. This profile was enriched by the API Evangelist pipeline from Cabal's public surface; the company advertises API and MCP access but does not publish a public OpenAPI spec or open developer reference (both are account-gated).
image: https://getcabal.com/cabal-og-v6.png
layout: provider
mcp_servers:
- description: 'Cabal publicly advertises a Model Context Protocol (MCP) integration as one of its access channels: "Query through chat, Claude, ChatGPT, Slack, or API." Agents (Claude, ChatGPT) can query Cabal''s rel'
  name: Cabal MCP Server
  slug: cabal
modified: '2026-07-18'
name: Cabal
nav: Providers
network: true
overview: 'Cabal is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Software-as-a-Service, Relationship Intelligence, Warm Introductions, and Venture Capital.


  Cabal''s developer surface includes engineering blog, pricing, and 9 more developer resources.'
random_paper: 19
score:
  band: minimal
  composite: 8.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.25
      facet: regulatory
      mean: 15.1
      score: 13.4
      weight: 0.15
    base: 8.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.64
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.0
    operational_transparency: 9.5
  previous_composite: 8.6
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cabal/cabal-2026-07-25T204200.png
security:
- kind: domain-security
  name: Cabal Domain Security
  slug: cabal-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Cabal Vulnerability Disclosure
  slug: cabal-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: cabal
tags:
- Company
- Software-as-a-Service
- Relationship Intelligence
- Warm Introductions
- Venture Capital
- Sales
- CRM
- MCP
- Artificial Intelligence
website: https://getcabal.com
---
