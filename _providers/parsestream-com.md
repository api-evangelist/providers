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
  href: https://artifacts.apis.io/parsestream-com/llms/parsestream-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/parsestream-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/parsestream-com/mcp/parsestream-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/parsestream-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/parsestream-com/hosts/parsestream-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/parsestream-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/parsestream-com/vendors/parsestream-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/parsestream-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://parsestream.com/terms-of-use
- group: operate
  title: ''
  type: Support
  url: https://parsestream.com/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://parsestream.com/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://parsestream.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://parsestream.com/guides/find-leads-on-x
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/parsestream
- group: auth
  href: https://artifacts.apis.io/parsestream-com/security/parsestream-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/parsestream-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://parsestream.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: null
    url: https://parsestream.com/mcp
  - status: 200
    url: https://parsestream.com/
  reason: no-developer-program
  state: none
created: '2026-11-20'
description: ParseStream provides a service that monitors keywords on Reddit, Quora, LinkedIn, X and Hacker News and generates suggested replies for brands and marketers. Users add keywords, receive real‑time email alerts when mentions occur, and can copy draft responses to engage directly in the conversation. The platform also tracks competitor mentions and captures leads from intent‑based queries.
image: https://parsestream.com/main-og.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.parsestream.com requiring an API key.
  name: ParseStream MCP Server
  slug: parsestream-com-mcp-yml
modified: '2026-11-20'
name: ParseStream
nav: Providers
network: true
overview: 'ParseStream is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Social Listening, Lead Generation, Conversation Marketing, AI Reply Generation, and Brand Monitoring.


  ParseStream''s developer surface includes support, documentation, and 10 more developer resources.'
random_paper: 35
score:
  band: emerging
  composite: 13.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 14.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.8
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 58.3
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.8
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
  name: ParseStream Domain Security
  slug: parsestream-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: parsestream-com
tags:
- Social Listening
- Lead Generation
- Conversation Marketing
- AI Reply Generation
- Brand Monitoring
website: https://parsestream.com/
---
