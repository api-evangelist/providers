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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: quarter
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
  score: 7.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: MostExpensiveWatches Agentic Access
  operation_count: 1
  slug: mostexpensivewatches-net-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- description: Read-only JSON APIs for ultra‑luxury watch inventory, reference pages and auction lots.
  name: MostExpensiveWatches Public API
  slug: mostexpensivewatches-public-api
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/mostexpensivewatches-net/agentic-access/mostexpensivewatches-net-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mostexpensivewatches-net-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/mostexpensivewatches-net/rules/mostexpensivewatches-net-rules.yml
  title: ''
  type: Spectral
  url: rules/mostexpensivewatches-net-rules.yml
- group: build
  href: https://artifacts.apis.io/mostexpensivewatches-net/cli/mostexpensivewatches-net-cli.yml
  title: ''
  type: CLI
  url: cli/mostexpensivewatches-net-cli.yml
- group: auth
  title: ''
  type: Security
  url: https://mostexpensivewatches.net/contact
- group: design
  href: https://artifacts.apis.io/mostexpensivewatches-net/conformance/mostexpensivewatches-net-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mostexpensivewatches-net-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mostexpensivewatches-net/llms/mostexpensivewatches-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mostexpensivewatches-net-llms.txt
- group: agent
  href: https://artifacts.apis.io/mostexpensivewatches-net/mcp/mostexpensivewatches-net-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/mostexpensivewatches-net-mcp.yml
- group: auth
  href: https://artifacts.apis.io/mostexpensivewatches-net/well-known/mostexpensivewatches-net-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mostexpensivewatches-net-security.txt
- group: agent
  href: https://artifacts.apis.io/mostexpensivewatches-net/well-known/mostexpensivewatches-net-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mostexpensivewatches-net-well-known.yml
- group: other
  href: https://artifacts.apis.io/mostexpensivewatches-net/hosts/mostexpensivewatches-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mostexpensivewatches-net-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mostexpensivewatches.net/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mostexpensivewatches.net/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://mostexpensivewatches.net/news
- group: operate
  title: ''
  type: ChangeLog
  url: https://mostexpensivewatches.net/api/changelog
- group: company
  title: ''
  type: Blog
  url: https://mostexpensivewatches.net/blog
- group: docs
  title: ''
  type: APIReference
  url: https://mostexpensivewatches.net/developers
- group: auth
  href: https://artifacts.apis.io/mostexpensivewatches-net/security/mostexpensivewatches-net-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mostexpensivewatches-net-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mostexpensivewatches-net/security/mostexpensivewatches-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mostexpensivewatches-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mostexpensivewatches.net/
created: '2026-11-18'
description: MostExpensiveWatches provides an editorial reference and structured data platform for ultra‑luxury watches. It aggregates live inventory from vetted retailers, auction house comp data, market indexes, and offers an AI concierge, authentication academy, and a public API for developers, CLIs and AI agents to access watch data, pricing, and market insights.
image: https://mostexpensivewatches.net/og/home.png
layout: provider
mcp_servers:
- description: Remote MCP server at mostexpensivewatches.net.
  name: MostExpensiveWatches MCP Server
  slug: mostexpensivewatches-net-mcp-yml
modified: '2026-11-18'
name: MostExpensiveWatches
nav: Providers
network: true
overview: 'MostExpensiveWatches is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Luxury, Watches, and Data.


  The MostExpensiveWatches catalog on APIs.io includes 1 Spectral governance ruleset.


  MostExpensiveWatches'' developer surface includes CLI, changelog, engineering blog, API reference, and 15 more developer resources.'
random_paper: 37
rules:
- authorship: generated
  effective_rule_count: 56
  extends:
  - spectral:oas
  name: MostExpensiveWatches API Rules
  rule_count: 15
  severity_counts:
    error: 13
    hint: 0
    info: 1
    warn: 1
  slug: mostexpensivewatches-net-rules
score:
  band: emerging
  composite: 21.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.2
      facet: regulatory
      mean: 15.1
      score: 23.1
      weight: 0.15
    base: 20.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.43
  coverage:
    artifact_dirs: 14
    catalog_earned: 36.5
    catalog_earned_first_party: 0.0
    catalog_gap: 78.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 78.3
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.4
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: MostExpensiveWatches Domain Security
  slug: mostexpensivewatches-net-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: MostExpensiveWatches Vulnerability Disclosure
  slug: mostexpensivewatches-net-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: mostexpensivewatches-net
tags:
- Company
- Luxury
- Watches
- Data
website: https://mostexpensivewatches.net/
---
