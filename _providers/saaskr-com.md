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
  href: https://artifacts.apis.io/saaskr-com/llms/saaskr-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/saaskr-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/saaskr-com/mcp/saaskr-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/saaskr-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/saaskr-com/hosts/saaskr-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/saaskr-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/saaskr-com/vendors/saaskr-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/saaskr-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://saaskr.com/terms
- group: operate
  title: ''
  type: Support
  url: https://saaskr.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://saaskr.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://saaskr.com/category/media
- group: company
  title: ''
  type: Blog
  url: https://saaskr.com/blog
- group: auth
  href: https://artifacts.apis.io/saaskr-com/security/saaskr-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/saaskr-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://saaskr.com/
coverage:
  checked: '2026-11-23'
  detail: The provider's main site is a JavaScript‑rendered single‑page app with no machine‑readable API spec.
  evidence:
  - status: 200
    url: https://saaskr.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-23'
description: Saaskr operates a Korean SaaS directory that aggregates over 3,200 SaaS products across categories like AI, productivity, and finance. It uses AI to automatically verify and update service listings, providing detailed information such as APIs, pricing, and tax invoicing. The platform also offers an MCP server for AI agents to query SaaS data and supplies markdown and llms.txt files for each service.
image: https://saaskr.com/opengraph-image?2e83381d2aeeaade
layout: provider
mcp_servers:
- description: Remote MCP server at saaskr.com.
  name: Saaskr MCP Server
  slug: saaskr-com-mcp-yml
modified: '2026-11-23'
name: Saaskr
nav: Providers
network: true
overview: 'Saaskr is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Software-as-a-Service, Directory, Korean, Artificial Intelligence, and Productivity.


  Saaskr''s developer surface includes support, engineering blog, and 9 more developer resources.'
random_paper: 9
score:
  band: minimal
  composite: 9.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 10.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.89
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 7.0
    discoverability: 60.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.9
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Saaskr Domain Security
  slug: saaskr-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: saaskr-com
tags:
- Software-as-a-Service
- Directory
- Korean
- Artificial Intelligence
- Productivity
website: https://saaskr.com/
---
