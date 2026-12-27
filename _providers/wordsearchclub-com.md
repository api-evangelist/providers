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
  score: 3.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: MCP (Machine Connection Protocol) documentation for WordSearchClub developers.
  name: WordSearchClub MCP
  slug: wordsearchclub-mcp
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/wordsearchclub-com/llms/wordsearchclub-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wordsearchclub-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/wordsearchclub-com/mcp/wordsearchclub-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/wordsearchclub-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/wordsearchclub-com/hosts/wordsearchclub-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/wordsearchclub-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/wordsearchclub-com/vendors/wordsearchclub-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/wordsearchclub-com-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wordsearchclub.com/privacy/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://wordsearchclub.com/developers/mcp/
- group: auth
  href: https://artifacts.apis.io/wordsearchclub-com/security/wordsearchclub-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wordsearchclub-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wordsearchclub.com/
coverage:
  checked: '2026-11-29'
  detail: Developer MCP docs are served as a JavaScript‑rendered single‑page app with no machine‑readable spec.
  evidence:
  - status: 200
    url: https://wordsearchclub.com/developers/mcp/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-28'
description: WordSearchClub is an independent word‑puzzle project offering free online word searches and printable copies. It provides a variety of themed puzzles ranging from challenging hard puzzles to large‑print collections, with instant online checking and the ability to store progress locally without an account. The site also features daily editions, downloadable PDFs, and a developer MCP portal.
image: https://wordsearchclub.com/brand/og-home.png
layout: provider
mcp_servers:
- description: Remote MCP server at wordsearchclub.com.
  name: WordSearchClub MCP Server
  slug: wordsearchclub-com-mcp-yml
modified: '2026-11-28'
name: WordSearchClub
nav: Providers
network: true
overview: WordSearchClub is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Word Puzzle, Free, Printable, Online Games, and Education.
random_paper: 20
score:
  band: minimal
  composite: 8.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.04
      facet: regulatory
      mean: 18.4
      score: 4.8
      weight: 0.15
    base: 10.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.19
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.2
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: WordSearchClub Domain Security
  slug: wordsearchclub-com-domain-security
  summary_line: TLSv1.3
slug: wordsearchclub-com
tags:
- Word Puzzle
- Free
- Printable
- Online Games
- Education
website: https://wordsearchclub.com/
---
