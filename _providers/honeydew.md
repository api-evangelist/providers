---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.2
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: Public GraphQL API for the Honeydew semantic layer, used for embedded analytics, custom AI analyst applications, metadata sharing, BI integration and development/testing. It covers workspaces and bran
  name: Honeydew GraphQL API
  slug: honeydew-graphql-api
- description: Remote Model Context Protocol server (streamable HTTP) that lets AI assistants such as Claude, Cursor and Devin query and build Honeydew semantic models, with OAuth (recommended) or HTTP Basic authent
  name: Honeydew MCP Server
  slug: honeydew-mcp-server
- description: SQL interface for querying Honeydew semantics over JDBC, using the Trino protocol over HTTPS at host jdbc.honeydew.cloud port 443, with catalog <workspace>__<branch>.
  name: Honeydew SQL Interface
  slug: honeydew-sql-interface
- description: XMLA endpoint used to connect Excel (and other XMLA clients) to Honeydew semantic models, documented as https://xmla.honeydew.cloud/xmla.
  name: Honeydew XMLA Endpoint
  slug: honeydew-xmla-endpoint
artifact_total: 10
common:
- group: operate
  href: https://artifacts.apis.io/honeydew/rate-limits/honeydew-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/honeydew-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/honeydew/plans/honeydew-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/honeydew-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/honeydew/changelog/honeydew-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/honeydew-changelog.yml
- group: design
  href: https://artifacts.apis.io/honeydew/conventions/honeydew-conventions.yml
  title: ''
  type: Conventions
  url: conventions/honeydew-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://honeydew.ai/docs/security/vulnerability-disclosure-policy
- group: auth
  href: https://artifacts.apis.io/honeydew/authentication/honeydew-authentication.yml
  title: ''
  type: Authentication
  url: authentication/honeydew-authentication.yml
- group: operate
  href: https://artifacts.apis.io/honeydew/lifecycle/honeydew-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/honeydew-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/honeydew/lifecycle/honeydew-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/honeydew-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/honeydew/conformance/honeydew-conformance.yml
  title: ''
  type: Conformance
  url: conformance/honeydew-conformance.yml
- group: agent
  href: https://artifacts.apis.io/honeydew/llms/honeydew-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/honeydew-llms.txt
- group: agent
  href: https://artifacts.apis.io/honeydew/mcp/honeydew-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/honeydew-mcp.yml
- group: auth
  href: https://artifacts.apis.io/honeydew/well-known/honeydew-trust-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/honeydew-trust-security.txt
- group: auth
  href: https://artifacts.apis.io/honeydew/well-known/honeydew-staging-website-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/honeydew-staging-website-security.txt
- group: auth
  href: https://artifacts.apis.io/honeydew/well-known/honeydew-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/honeydew-security.txt
- group: agent
  href: https://artifacts.apis.io/honeydew/well-known/honeydew-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/honeydew-well-known.yml
- group: other
  href: https://artifacts.apis.io/honeydew/hosts/honeydew-hosts.yml
  title: ''
  type: Hosts
  url: hosts/honeydew-hosts.yml
- group: build
  href: https://artifacts.apis.io/honeydew/integrations/honeydew-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/honeydew-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/honeydew/vendors/honeydew-vendors.yml
  title: ''
  type: Vendors
  url: vendors/honeydew-vendors.yml
- group: build
  href: https://artifacts.apis.io/honeydew/packages/honeydew-packages.yml
  title: ''
  type: SDKs
  url: packages/honeydew-packages.yml
- group: build
  href: https://artifacts.apis.io/honeydew/packages/honeydew-packages.yml
  title: ''
  type: Packages
  url: packages/honeydew-packages.yml
- group: company
  title: ''
  type: Website
  url: https://honeydew.ai/
- group: auth
  href: https://artifacts.apis.io/honeydew/security/honeydew-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/honeydew-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/honeydew/security/honeydew-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/honeydew-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://honeydew.ai/docs/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://honeydew.ai/docs/integration/graphql-api
- group: start
  title: ''
  type: GettingStarted
  url: https://honeydew.ai/get-started/
- group: operate
  title: ''
  type: Support
  url: https://honeydew.ai/docs/support
- group: company
  title: ''
  type: Blog
  url: https://honeydew.ai/blog/
- group: operate
  title: ''
  type: ChangeLog
  url: https://honeydew.ai/docs/release-notes
- group: commercial
  title: ''
  type: Pricing
  url: https://honeydew.ai/pricing/
- group: start
  title: ''
  type: Login
  url: https://app.honeydew.cloud/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/honeydew-ai
- group: commercial
  title: ''
  type: TermsOfService
  url: https://honeydew.ai/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://honeydew.ai/privacy-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/honeydewai/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/honeydewai
created: '2026-12-16'
description: Honeydew is a semantic layer for AI and BI that lets data teams define business logic, metrics and context once as a shared source of truth on top of the cloud data warehouse, and serve it to BI tools, spreadsheets and AI agents. Its semantic compiler turns semantic queries into deterministic, warehouse-native SQL, and the platform is reachable through a SQL interface over JDBC, a GraphQL API, an MCP server and a Snowflake Marketplace native app, with Git-based version control and access control. Honeydew is a Y Combinator-backed company; in November 2026 Workday announced its intent to acquire Honeydew.
image: https://honeydew.ai/assets/og/honeydew-social-card.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.honeydew.cloud over streamable HTTP requiring OAuth; 46 tools listed.
  name: Honeydew MCP Server
  slug: honeydew
modified: '2026-12-16'
name: Honeydew
nav: Providers
network: true
overview: 'Honeydew is listed with 4 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Semantic Layer, Business Intelligence, Artificial Intelligence, and Data Warehouse.


  Honeydew''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, support, engineering blog, and 29 more developer resources.'
plans:
- name: Honeydew Plans Pricing
  plan_count: 3
  slug: honeydew-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 1
  name: Honeydew Rate Limits
  slug: honeydew-rate-limits
score:
  band: developing
  composite: 43.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.52
      facet: regulatory
      mean: 15.1
      score: 31.9
      weight: 0.15
    base: 41.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.87
  coverage:
    artifact_dirs: 17
    catalog_earned: 60.0
    catalog_earned_first_party: 20.0
    catalog_gap: 55.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 9.2
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 53.5
    discoverability: 90.0
    operational_transparency: 54.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.7
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Honeydew Authentication
  slug: honeydew-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Honeydew Domain Security
  slug: honeydew-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Honeydew Vulnerability Disclosure
  slug: honeydew-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: honeydew
tags:
- Company
- Semantic Layer
- Business Intelligence
- Artificial Intelligence
- Data Warehouse
- Analytics
- GraphQL
- MCP
- Snowflake
- Metrics
website: https://honeydew.ai/
---
