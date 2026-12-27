---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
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
    mcp_registry_listing: hosted
    mcp_server: verified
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Read-only remote MCP server (streamable HTTP, OAuth scope read) to search the Backlinks List with filters, read how to get a link from one site, and check what the account can read.
  name: Backlinks List MCP Server
  slug: backlinks-list-mcp
artifact_total: 6
common:
- group: operate
  href: https://artifacts.apis.io/backlinks-list-com/rate-limits/backlinks-list-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/backlinks-list-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/backlinks-list-com/plans/backlinks-list-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/backlinks-list-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/backlinks-list-com/llms/backlinks-list-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/backlinks-list-com-llms.txt
- group: build
  href: https://artifacts.apis.io/backlinks-list-com/mcp/backlinks-list-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/backlinks-list-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/backlinks-list-com/mcp/backlinks-list-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/backlinks-list-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/backlinks-list-com/well-known/backlinks-list-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/backlinks-list-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/backlinks-list-com/hosts/backlinks-list-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/backlinks-list-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/backlinks-list-com/vendors/backlinks-list-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/backlinks-list-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/backlinks-list-com/security/backlinks-list-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/backlinks-list-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://backlinks-list.com
- group: docs
  title: ''
  type: Documentation
  url: https://backlinks-list.com/connect
- group: agent
  title: ''
  type: AgentSkill
  url: https://backlinks-list.com/skill.md
- group: agent
  title: ''
  type: LLMsTxt
  url: https://backlinks-list.com/llms.txt
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/romainsimon/backlinks-skill
- group: company
  title: ''
  type: Blog
  url: https://backlinks-list.com/seo-guides
- group: commercial
  title: ''
  type: TermsOfService
  url: https://backlinks-list.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://backlinks-list.com/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://backlinks-list.com/mcp
  - status: 200
    url: https://backlinks-list.com
  reason: partner-login
  state: gated
created: '2026-12-17'
description: Backlinks List (backlinks-list.com) is a hand-checked list of sites where a website owner can get a backlink, with each site's Domain Rating (Ahrefs), link type (dofollow or nofollow), price, effort and an estimate of what the link is worth. It serves agents through an official read-only remote MCP server (streamable HTTP, OAuth with device flow) listed in the MCP Registry as com.backlinks-list/backlinks, and a published agent skill (skill.md) that picks sites, writes listings and tracks links. Free accounts read sample records; full access is a one-time membership.
image: https://backlinks-list.com/og/backlinks-list-v2.jpg
layout: provider
mcp_servers:
- description: Official remote, read-only MCP server for the Backlinks List curated list of backlink sites. Search the list with filters, read how to get a link from one site, and check what the signed-in account ca
  name: Backlinks List MCP Server
  slug: backlinks-list-mcp-server
modified: '2026-12-17'
name: Backlinks List
nav: Providers
network: true
overview: 'Backlinks List is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, SEO, Backlinks, Link Building, and MCP.


  Backlinks List''s developer surface includes documentation, engineering blog, and 15 more developer resources.'
plans:
- name: Backlinks List Plans Pricing
  plan_count: 2
  slug: backlinks-list-com-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 2
  name: Backlinks List Rate Limits
  slug: backlinks-list-com-rate-limits
score:
  band: emerging
  composite: 21.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.1
      facet: regulatory
      mean: 15.1
      score: 14.4
      weight: 0.15
    base: 21.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.01
  coverage:
    artifact_dirs: 10
    catalog_earned: 53.0
    catalog_earned_first_party: 16.0
    catalog_gap: 62.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 75.0
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.0
  provenance:
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Backlinks List Domain Security
  slug: backlinks-list-com-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: backlinks
  slug: backlinks-list-com-backlinks
  url: https://artifacts.apis.io/backlinks-list-com/skills/backlinks-list-com-backlinks.md
slug: backlinks-list-com
tags:
- Company
- SEO
- Backlinks
- Link Building
- MCP
- Agent Skills
- Marketing
website: https://backlinks-list.com
---
