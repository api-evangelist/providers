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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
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
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 50.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Pipefy Agentic Access
  operation_count: 1
  slug: pipefy-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 1
apis:
- description: GraphQL API for managing pipes, cards, phases, fields, organizations, users, webhooks, and AI agents on the Pipefy workflow automation platform. Authentication is performed using an OAuth2 Bearer toke
  name: Pipefy GraphQL API
  slug: graphql-api
- baseURL: https://api.pipefy.com/graphql
  baseurl_source: declared
  description: Single GraphQL entry point for all Pipefy operations.
  name: Pipefy Graph QL API
  slug: pipefy-graph-ql-api
artifact_total: 11
collections:
- collection_type: open
  name: Pipefy GraphQL API
  slug: open-pipefy-graphql-api
- collection_type: open
  name: Pipefy GraphQL API
  slug: open-pipefy
common:
- group: agent
  href: https://artifacts.apis.io/pipefy/agentic-access/pipefy-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pipefy-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/pipefy/security/pipefy-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/pipefy-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/pipefy/security/pipefy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pipefy-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/pipefy/authentication/pipefy-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pipefy-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/pipefy
- group: company
  title: ''
  type: Website
  url: https://www.pipefy.com
- group: docs
  title: ''
  type: Documentation
  url: https://developers.pipefy.com
- group: commercial
  title: ''
  type: Pricing
  url: https://www.pipefy.com/pricing/
- group: start
  title: ''
  type: Signup
  url: https://app.pipefy.com/public/registration
- group: operate
  title: ''
  type: Help Center
  url: https://help.pipefy.com
- group: operate
  title: ''
  type: Community
  url: https://community.pipefy.com
- group: company
  title: ''
  type: Blog
  url: https://www.pipefy.com/blog/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.pipefy.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/pipefy/
- group: agent
  title: ''
  type: LlmsText
  url: https://developers.pipefy.com/llms.txt
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/pipefy/ai-toolkit
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/pipefy/mcp-builders
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/pipefy/ipaas-migrator
created: '2026-05-11'
description: Pipefy is a no-code business process and workflow automation platform that lets teams build, run, and orchestrate processes such as procurement, HR onboarding, customer onboarding, and IT service requests using customizable pipes, forms, and AI agents. The platform exposes a GraphQL API at api.pipefy.com/graphql for managing pipes, cards, phases, fields, users, organizations, webhooks, and AI-driven workflow integrations, with OAuth2 Bearer token authentication via Personal Access Tokens or Service Accounts.
graphqls:
- description: GraphQL API for managing pipes, cards, phases, fields, organizations, users, webhooks, and AI agents on the Pipefy workflow automation platform. Authentication is performed using an OAuth2 Bearer toke
  name: Pipefy GraphQL API
  slug: pipefy-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/pipefy.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.pipefy.com over HTTP.
  name: Pipefy MCP Server
  slug: pipefy
modified: '2026-05-11'
name: Pipefy
nav: Providers
network: true
overview: 'Pipefy publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Graph QL API, and 1 more. Tagged areas include Workflow Automation, Business Process Management, No-Code, GraphQL, and Process Orchestration.


  The Pipefy catalog on APIs.io includes 1 Spectral governance ruleset.


  Pipefy''s developer surface includes authentication, documentation, pricing, signup flow, engineering blog, and 13 more developer resources.'
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Pipefy API Rules
  rule_count: 51
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 1
  slug: pipefy-rules
score:
  band: thin
  composite: 37.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.08
      facet: regulatory
      mean: 15.1
      score: 14.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.4
  coverage:
    artifact_dirs: 18
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 13.6
    contract_quality: 60.7
    developer_ergonomics: 28.4
    discoverability: 75.0
    operational_transparency: 23.8
  previous_composite: 37.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/pipefy/pipefy-2026-06-20T191727.png
security:
- kind: authentication
  name: Pipefy Authentication
  slug: pipefy-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Pipefy Domain Security
  slug: pipefy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Pipefy Trust Center
  slug: pipefy-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27018
slug: pipefy
tags:
- Workflow Automation
- Business Process Management
- No-Code
- GraphQL
- Process Orchestration
website: https://www.pipefy.com
---
