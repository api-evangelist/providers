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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
- description: Nysa provides a shared, secure memory platform with AI agent integration. Documentation is available at the developer portal.
  name: Nysa API
  slug: nysa-api
artifact_total: 4
common:
- group: operate
  href: https://artifacts.apis.io/usenysa-com/changelog/usenysa-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/usenysa-com-changelog.yml
- group: auth
  href: https://artifacts.apis.io/usenysa-com/authentication/usenysa-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/usenysa-com-authentication.yml
- group: agent
  href: https://artifacts.apis.io/usenysa-com/llms/usenysa-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/usenysa-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/usenysa-com/mcp/usenysa-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/usenysa-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/usenysa-com/hosts/usenysa-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/usenysa-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/usenysa-com/vendors/usenysa-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/usenysa-com-vendors.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.usenysa.com/changelog/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.usenysa.com/quickstart/
- group: auth
  href: https://artifacts.apis.io/usenysa-com/security/usenysa-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/usenysa-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://usenysa.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.usenysa.com/
- group: company
  title: ''
  type: Blog
  url: https://usenysa.com/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://usenysa.com/privacy.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://usenysa.com/terms.html
- group: auth
  title: ''
  type: Security
  url: https://usenysa.com/security.html
- group: agent
  title: ''
  type: llms
  url: https://usenysa.com/llms.txt
coverage:
  checked: '2026-11-27'
  detail: GraphQL and MCP endpoints return 401, blocking access to any API specifications.
  evidence:
  - status: 401
    url: https://api.usenysa.com/api/graphql
  - status: 401
    url: https://api.usenysa.com/api/mcp
  reason: auth-required
  state: gated
created: '2026-11-27'
description: Nysa provides shared, secure memory for teams and their AI agents, capturing meetings, emails, and documents to create a unified knowledge brain. It offers scoped access, privacy controls, and multi‑agent integration via MCP, with features like automatic fact citation, project privacy, and customizable agent permissions. The platform supports popular AI models such as Claude, ChatGPT, Cursor, and others, and includes security assessments and Google‑approved data handling.
image: https://usenysa.com/assets/og-image.png?v=db229272
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.usenysa.com requiring OAuth.
  name: Nysa MCP Server
  slug: usenysa-com-mcp-yml
modified: '2026-11-27'
name: Nysa
nav: Providers
network: true
overview: 'Nysa is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Memory, Collaboration, Security, and Team.


  Nysa''s developer surface includes changelog, authentication, getting-started guide, documentation, engineering blog, and 11 more developer resources.'
random_paper: 20
score:
  band: emerging
  composite: 20.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.63
      facet: regulatory
      mean: 15.1
      score: 19.3
      weight: 0.15
    base: 20.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.77
  coverage:
    artifact_dirs: 12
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
    developer_ergonomics: 34.9
    discoverability: 66.7
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Nysa Authentication
  slug: usenysa-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Nysa Domain Security
  slug: usenysa-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: usenysa-com
tags:
- Artificial Intelligence
- Memory
- Collaboration
- Security
- Team
website: https://usenysa.com/
---
