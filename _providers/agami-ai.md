---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - security
  - sandbox
  trial: false
  try_now: true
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'Remote streamable-HTTP MCP server for the Agami public demo: governed, read-only SQL over public and synthetic demo datasets, using the same four tools as the hosted Ask Agami connector (list_datasour'
  name: Agami Hosted MCP Server (public demo)
  slug: agami-hosted-mcp-server
- description: 'Source-available (Agami Functional Use License) distribution of Agami: a Claude Code plugin and a local stdio MCP server, run with uvx from the agami-core PyPI package, that introspects a database int'
  name: agami-core (local stdio MCP server)
  slug: agami-core
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/agami-ai/plans/agami-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/agami-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/agami-ai/changelog/agami-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/agami-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/agami-ai/conventions/agami-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/agami-ai-conventions.yml
- group: start
  href: https://artifacts.apis.io/agami-ai/sandbox/agami-ai-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/agami-ai-sandbox.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/AgamiAI/agami-core/security/policy
- group: auth
  href: https://artifacts.apis.io/agami-ai/security/agami-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/agami-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/agami-ai/authentication/agami-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/agami-ai-authentication.yml
- group: operate
  href: https://artifacts.apis.io/agami-ai/lifecycle/agami-ai-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/agami-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/agami-ai/lifecycle/agami-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/agami-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/agami-ai/conformance/agami-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/agami-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/agami-ai/llms/agami-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agami-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/agami-ai/mcp/agami-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/agami-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/agami-ai/well-known/agami-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/agami-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/agami-ai/hosts/agami-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/agami-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/agami-ai/integrations/agami-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/agami-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/agami-ai/vendors/agami-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/agami-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/agami-ai/packages/agami-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/agami-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/agami-ai/packages/agami-ai-packages.yml
  title: ''
  type: Packages
  url: packages/agami-ai-packages.yml
- group: company
  title: ''
  type: Website
  url: https://www.agami.ai/
- group: auth
  href: https://artifacts.apis.io/agami-ai/security/agami-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agami-ai-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/AgamiAI/agami-core#readme
- group: start
  title: ''
  type: GettingStarted
  url: https://www.agami.ai/demo/
- group: company
  title: ''
  type: Blog
  url: https://blog.agami.ai
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AgamiAI
- group: start
  title: ''
  type: Login
  url: https://app.agami.ai/
- group: start
  title: ''
  type: SignUp
  url: https://www.agami.ai/free-trial/
- group: operate
  title: ''
  type: Support
  url: https://www.agami.ai/faq/
- group: operate
  title: ''
  type: Contact
  url: https://www.agami.ai/talk-to-us/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.agami.ai/faq/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.agami.ai/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.agami.ai/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/agami-ai/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.agami.ai/privacy-policy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://www.agami.ai/privacy-policy
created: '2026-12-24'
description: Agami provides a semantic layer and governance platform that connects AI tools such as Claude, ChatGPT, Gemini, and Copilot to enterprise data warehouses like Snowflake, Postgres, BigQuery, Redshift, and Databricks. The service lets data teams define approved business definitions, access rules, and scoring for each query, delivering audited, scored answers to business users. It is offered as a self‑hosted bundle, a managed cloud service, or a local free version for internal testing.
image: https://www.agami.ai/og-default.png
layout: provider
mcp_servers:
- description: Remote MCP server at public.agami.ai requiring OAuth; 4 tools listed.
  name: Agami MCP servers
  slug: agami
modified: '2026-12-24'
name: Agami AI
nav: Providers
network: true
overview: 'Agami AI is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Semantic Layer, Data Governance, AI Integration, MCP Server, and Enterprise Analytics.


  Agami AI''s developer surface includes changelog, sandbox, authentication, documentation, getting-started guide, engineering blog, signup flow, and 27 more developer resources.'
plans:
- name: Agami AI Plans Pricing
  plan_count: 3
  slug: agami-ai-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 0
  name: Agami AI Rate Limits
  slug: agami-ai-rate-limits
score:
  band: developing
  composite: 40.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.32
      facet: regulatory
      mean: 15.1
      score: 37.2
      weight: 0.15
    base: 37.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.68
  coverage:
    artifact_dirs: 17
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 53.5
    discoverability: 75.0
    operational_transparency: 35.7
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 37.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Agami AI Authentication
  slug: agami-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Agami AI Domain Security
  slug: agami-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Agami AI Vulnerability Disclosure
  slug: agami-ai-vulnerability-disclosure
  summary_line: contact published
slug: agami-ai
tags:
- Semantic Layer
- Data Governance
- AI Integration
- MCP Server
- Enterprise Analytics
- AI Trust
website: https://www.agami.ai/
---
