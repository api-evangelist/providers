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
    markdown_negotiation: true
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 9.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Read-only remote MCP server over Streamable HTTP at andrewwilkinson.io/mcp, requiring no key. Tools search and fetch site pages as Markdown, return Andrew Wilkinson's profile, products and their MCP e
  name: Andrew Wilkinson MCP Server
  slug: andrewwilkinson-io-mcp-server
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/andrewwilkinson-io/llms/andrewwilkinson-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/andrewwilkinson-io-llms.txt
- group: build
  href: https://artifacts.apis.io/andrewwilkinson-io/mcp/andrewwilkinson-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/andrewwilkinson-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/andrewwilkinson-io/well-known/andrewwilkinson-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/andrewwilkinson-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/andrewwilkinson-io/hosts/andrewwilkinson-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/andrewwilkinson-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/andrewwilkinson-io/vendors/andrewwilkinson-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/andrewwilkinson-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/andrewwilkinson-io/packages/andrewwilkinson-io-packages.yml
  title: ''
  type: SDKs
  url: packages/andrewwilkinson-io-packages.yml
- group: build
  href: https://artifacts.apis.io/andrewwilkinson-io/packages/andrewwilkinson-io-packages.yml
  title: ''
  type: Packages
  url: packages/andrewwilkinson-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/andrewwilkinson-io/security/andrewwilkinson-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/andrewwilkinson-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://andrewwilkinson.io/
- group: company
  title: ''
  type: Blog
  url: https://andrewwilkinson.io/articles/
- group: company
  title: ''
  type: BlogRSS
  url: https://andrewwilkinson.io/articles/feed.xml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ADWilkinson
- group: docs
  title: ''
  type: Documentation
  url: https://andrewwilkinson.io/agents/
- group: other
  title: ''
  type: APICatalog
  url: https://andrewwilkinson.io/.well-known/api-catalog
- group: operate
  title: ''
  type: ChangeLog
  url: https://andrewwilkinson.io/ships/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/in/andrew-d-wilkinson/
- group: other
  title: ''
  type: X
  url: https://x.com/andrewwilkinson
created: '2026-12-24'
description: Andrew Wilkinson is a London-based software engineer who founded Galleon Labs and works as a Senior Product Engineer at Peer (ZKP2P). His site andrewwilkinson.io publishes a read-only, unauthenticated remote MCP server (Streamable HTTP) that lets AI agents search and fetch his essays, profile, products and their own MCP endpoints, astack coding-agent skills, product metrics and a dated ship log, alongside an llms.txt, an MCP server card and an RFC 9727 api-catalog. He also publishes open-source agent skills (astack, crypto-defi-skills) and the HyperGrok trading desk.
image: https://andrewwilkinson.io/og.png?v=swell
layout: provider
mcp_servers:
- description: Remote MCP server at andrewwilkinson.io over streamable HTTP; 8 tools listed.
  name: Andrew Wilkinson MCP Server
  slug: io-andrewwilkinson-site
modified: '2026-12-24'
name: Andrew Wilkinson
nav: Providers
network: true
overview: 'Andrew Wilkinson is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, MCP, AI Agents, Agent Skills, and Personal Site.


  Andrew Wilkinson''s developer surface includes engineering blog, documentation, changelog, and 14 more developer resources.'
plans:
- name: Andrew Wilkinson Plans Pricing
  plan_count: 0
  slug: andrewwilkinson-io-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 0
  name: Andrew Wilkinson Rate Limits
  slug: andrewwilkinson-io-rate-limits
score:
  band: emerging
  composite: 12.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 14.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.59
  coverage:
    artifact_dirs: 11
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 85.0
    operational_transparency: 19.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Andrew Wilkinson Domain Security
  slug: andrewwilkinson-io-domain-security
  summary_line: TLSv1.3 · HSTS
slug: andrewwilkinson-io
tags:
- Company
- MCP
- AI Agents
- Agent Skills
- Personal Site
- Cryptocurrency
- Developer Tools
website: https://andrewwilkinson.io/
---
