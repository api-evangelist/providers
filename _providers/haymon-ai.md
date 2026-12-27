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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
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
  score: 9.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Self-hosted MCP server exposing objects, read, explain and write tools over a SQL database (MySQL, MariaDB, PostgreSQL, SQLite), with on-by-default redaction of sensitive values in results and read-on
  name: dbmcp MCP Server
  slug: dbmcp
artifact_total: 10
common:
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dbmcp.haymon.ai/privacy/
- group: operate
  href: https://artifacts.apis.io/haymon-ai/changelog/haymon-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/haymon-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/haymon-ai/conventions/haymon-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/haymon-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/haymon-ai/security/haymon-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/haymon-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/haymon-ai/authentication/haymon-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/haymon-ai-authentication.yml
- group: operate
  href: https://artifacts.apis.io/haymon-ai/lifecycle/haymon-ai-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/haymon-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/haymon-ai/lifecycle/haymon-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/haymon-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/haymon-ai/conformance/haymon-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/haymon-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/haymon-ai/llms/haymon-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/haymon-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/haymon-ai/well-known/haymon-ai-dbmcp-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/haymon-ai-dbmcp-security.txt
- group: agent
  href: https://artifacts.apis.io/haymon-ai/well-known/haymon-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/haymon-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/haymon-ai/hosts/haymon-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/haymon-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/haymon-ai/integrations/haymon-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/haymon-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/haymon-ai/vendors/haymon-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/haymon-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/haymon-ai/packages/haymon-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/haymon-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/haymon-ai/packages/haymon-ai-packages.yml
  title: ''
  type: Packages
  url: packages/haymon-ai-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://dbmcp.haymon.ai/security/
- group: auth
  href: https://artifacts.apis.io/haymon-ai/security/haymon-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/haymon-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://haymon.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://dbmcp.haymon.ai/
- group: start
  title: ''
  type: GettingStarted
  url: https://dbmcp.haymon.ai/installation/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/haymon-ai
- group: operate
  title: ''
  type: Support
  url: https://github.com/haymon-ai/dbmcp/issues
created: '2026-12-24'
description: Haymon is an Austrian software maker behind dbmcp, the privacy first Model Context Protocol (MCP) server for SQL databases. dbmcp lets AI assistants such as Claude, Cursor and Codex explore schemas and query MySQL, MariaDB, PostgreSQL and SQLite while redacting e-mail addresses, phone numbers, bank and card numbers, national IDs, API keys and other sensitive values inside the server, read-only by default. It is MIT-licensed, self-hosted over stdio or Streamable HTTP, and distributed via npm, crates.io, Docker and a Helm chart.
image: https://dbmcp.haymon.ai/og/image.png
layout: provider
mcp_servers:
- description: The privacy first MCP server for SQL databases (MySQL, MariaDB, PostgreSQL, SQLite); redacts sensitive values in query results before the AI client sees them. Read-only by default.
  name: Haymon MCP Server
  slug: dbmcp
- description: The privacy first MCP server for SQL databases.
  name: Haymon MCP Server
  slug: ai-haymon-dbmcp
modified: '2026-12-24'
name: Haymon
nav: Providers
network: true
overview: 'Haymon is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, MCP, MCP Server, Database, and SQL.


  Haymon''s developer surface includes changelog, authentication, documentation, getting-started guide, support, and 18 more developer resources.'
plans:
- name: Haymon Plans Pricing
  plan_count: 0
  slug: haymon-ai-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 0
  name: Haymon Rate Limits
  slug: haymon-ai-rate-limits
score:
  band: thin
  composite: 26.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.82
      facet: regulatory
      mean: 15.1
      score: 27.2
      weight: 0.15
    base: 24.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.51
  coverage:
    artifact_dirs: 17
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 73.3
    operational_transparency: 35.7
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Haymon Authentication
  slug: haymon-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Haymon Domain Security
  slug: haymon-ai-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Haymon Vulnerability Disclosure
  slug: haymon-ai-vulnerability-disclosure
  summary_line: contact published
skill_count: 2
skills:
- name: privacy
  slug: haymon-ai-privacy
  url: https://artifacts.apis.io/haymon-ai/skills/haymon-ai-privacy.md
- name: setup
  slug: haymon-ai-setup
  url: https://artifacts.apis.io/haymon-ai/skills/haymon-ai-setup.md
slug: haymon-ai
tags:
- Company
- MCP
- MCP Server
- Database
- SQL
- Privacy
- PII Redaction
- Open Source
- AI Agents
website: https://haymon.ai/
---
