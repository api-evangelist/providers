---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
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
- description: MCP endpoint providing tool list for Archestack.
  name: Archestack MCP
  slug: archestack-mcp
artifact_total: 4
common:
- group: operate
  href: https://artifacts.apis.io/archestack-com/changelog/archestack-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/archestack-com-changelog.yml
- group: agent
  href: https://artifacts.apis.io/archestack-com/llms/archestack-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/archestack-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/archestack-com/mcp/archestack-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/archestack-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/archestack-com/hosts/archestack-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/archestack-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/archestack-com/vendors/archestack-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/archestack-com-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://archestack.com/best-of-ai/security/
- group: company
  title: ''
  type: Newsroom
  url: https://archestack.com/field/media/
- group: auth
  href: https://artifacts.apis.io/archestack-com/security/archestack-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/archestack-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://archestack.com/
- group: docs
  title: ''
  type: Documentation
  url: https://archestack.com/api/
- group: docs
  title: ''
  type: APIReference
  url: https://mcp.archestack.com/mcp
- group: start
  title: ''
  type: GettingStarted
  url: https://archestack.com/#map
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/archestack
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://archestack.com/privacy/
- group: other
  href: https://artifacts.apis.io/archestack-com/privacy/archestack-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/archestack-com-privacy-policy.yml
created: '2026-11-01'
description: Archestack is a platform that ranks open-source AI and vibe coding projects using public GitHub data, providing reviews of strengths and weaknesses for over 1,600 projects. In addition, Archestack builds AI applications for startups and enterprise teams based on the curated stacks.
image: https://archestack.com/_astro/archestack.BF7QH2vP.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.archestack.com.
  name: Archestack MCP Server
  slug: archestack-com-mcp-yml
modified: '2026-11-01'
name: Archestack
nav: Providers
network: true
overview: 'Archestack is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Open Source, Rankings, Tools, and Platform.


  Archestack''s developer surface includes changelog, documentation, API reference, getting-started guide, and 11 more developer resources.'
random_paper: 13
score:
  band: emerging
  composite: 16.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.81
      facet: regulatory
      mean: 15.1
      score: 9.7
      weight: 0.15
    base: 17.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.86
  coverage:
    artifact_dirs: 21
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 76.7
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.9
  provenance:
    conformance: unknown
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/archestack-com/archestack-com-2026-12-08T192743.png
security:
- kind: authentication
  name: Archestack Authentication
  slug: archestack-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Archestack Domain Security
  slug: archestack-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: archestack-com
tags:
- Artificial Intelligence
- Open Source
- Rankings
- Tools
- Platform
website: https://archestack.com/
---
