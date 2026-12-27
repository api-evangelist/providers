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
  href: https://artifacts.apis.io/minutesofai-com/llms/minutesofai-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/minutesofai-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/minutesofai-com/mcp/minutesofai-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/minutesofai-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/minutesofai-com/hosts/minutesofai-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/minutesofai-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/minutesofai-com/vendors/minutesofai-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/minutesofai-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://minutesofai.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://minutesofai.com/legal/privacy
- group: start
  title: ''
  type: DeveloperPortal
  url: https://minutesofai.com/developers
- group: operate
  title: ''
  type: ChangeLog
  url: https://minutesofai.com/model-tracker/releases
- group: auth
  href: https://artifacts.apis.io/minutesofai-com/security/minutesofai-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/minutesofai-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://minutesofai.com/
coverage:
  checked: '2026-11-18'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract discovered despite probing API and docs hosts.
  evidence:
  - status: 404
    url: https://minutesofai.com/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-18'
description: Minutes of AI is a media and analytics platform that aggregates, curates, and presents real‑time news, model tracking, and insights about artificial intelligence developments worldwide. It offers newsletters, live coverage, and a searchable archive of AI‑related stories, helping professionals stay informed about industry trends, regulatory changes, and emerging technologies.
image: https://minutesofai.com/og-default.png
layout: provider
mcp_servers:
- description: Remote MCP server at minutesofai.com.
  name: Minutes of AI MCP Server
  slug: minutesofai-com-mcp-yml
modified: '2026-11-18'
name: Minutes of AI
nav: Providers
network: true
overview: 'Minutes of AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Media, News, Analytics, and Real-Time.


  Minutes of AI''s developer surface includes changelog and 9 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 12.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 12.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.18
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 9.3
    discoverability: 58.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.2
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Minutes of AI Domain Security
  slug: minutesofai-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: minutesofai-com
tags:
- Artificial Intelligence
- Media
- News
- Analytics
- Real-Time
website: https://minutesofai.com/
---
