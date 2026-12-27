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
api_count: 1
apis:
- description: PosylAI provides an AI‑agent email‑marketing service API (not publicly documented).
  name: PosylAI API
  slug: posylai-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/posylai-ru/llms/posylai-ru-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/posylai-ru-llms.txt
- group: agent
  href: https://artifacts.apis.io/posylai-ru/mcp/posylai-ru-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/posylai-ru-mcp.yml
- group: other
  href: https://artifacts.apis.io/posylai-ru/hosts/posylai-ru-hosts.yml
  title: ''
  type: Hosts
  url: hosts/posylai-ru-hosts.yml
- group: auth
  href: https://artifacts.apis.io/posylai-ru/security/posylai-ru-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/posylai-ru-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://posylai.ru/
- group: docs
  title: ''
  type: APIReference
  url: https://posylai.ru/mcp/
- group: company
  title: ''
  type: Blog
  url: https://posylai.ru/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://posylai.ru/privacy.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://posylai.ru/terms.html
coverage:
  checked: '2026-11-21'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable spec found on api.posylai.ru despite probing common spec paths.
  evidence:
  - status: 0
    url: https://api.posylai.ru/openapi.json
  - status: 0
    url: https://api.posylai.ru/openapi.yaml
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-21'
description: PosylAI provides an AI‑agent email‑marketing service that automatically extracts a website’s branding (colors, fonts, images) and generates ready‑to‑send HTML email templates. Users submit a site URL and a brief brief, and the platform creates a master template, offers optional sending, and tracks delivery metrics. The service is built by Alexander Lezgin, a CRM‑marketing specialist, and operates as an individual entrepreneur (IP Lezgin Alexander Nikolaevich) based in Moscow.
image: https://posylai.ru/media/demo-poster.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.posylai.ru requiring an API key.
  name: PosylAI MCP Server
  slug: posylai-ru-mcp-yml
modified: '2026-11-21'
name: PosylAI
nav: Providers
network: true
overview: 'PosylAI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Email Marketing, AI Agents, Automation, Russian, and Software-as-a-Service.


  PosylAI''s developer surface includes API reference, engineering blog, and 7 more developer resources.'
random_paper: 5
score:
  band: minimal
  composite: 10.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.15
      facet: regulatory
      mean: 15.1
      score: 7.4
      weight: 0.15
    base: 11.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.78
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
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
  previous_composite: 10.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PosylAI Domain Security
  slug: posylai-ru-domain-security
  summary_line: TLSv1.3
slug: posylai-ru
tags:
- Email Marketing
- AI Agents
- Automation
- Russian
- Software-as-a-Service
website: https://posylai.ru/
---
