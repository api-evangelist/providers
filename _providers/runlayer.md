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
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Tenant-scoped RESTful API for programmatic management of an organization's MCP infrastructure — MCP server/connector management, user operations, audit logs, and analytics. Authenticated with an x-run
  name: Runlayer Management API
  slug: runlayer-management-api
artifact_total: 5
common:
- group: company
  title: ''
  type: Website
  url: https://runlayer.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.runlayer.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.runlayer.com/platform-api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.runlayer.com/quickstart
- group: company
  title: ''
  type: Blog
  url: https://runlayer.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/runlayer
- group: start
  title: ''
  type: SignUp
  url: https://runlayer.com/book-a-demo
- group: commercial
  title: ''
  type: TermsOfService
  url: https://runlayer.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://runlayer.com/privacy-policy
- group: agent
  href: https://artifacts.apis.io/runlayer/llms/runlayer-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/runlayer-llms.txt
- group: build
  href: https://artifacts.apis.io/runlayer/packages/runlayer-packages.yml
  title: ''
  type: Packages
  url: packages/runlayer-packages.yml
- group: build
  href: https://artifacts.apis.io/runlayer/packages/runlayer-packages.yml
  title: ''
  type: SDKs
  url: packages/runlayer-packages.yml
- group: build
  href: https://artifacts.apis.io/runlayer/cli/runlayer-cli.yml
  title: ''
  type: CLI
  url: cli/runlayer-cli.yml
- group: agent
  href: https://artifacts.apis.io/runlayer/mcp/runlayer-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/runlayer-mcp.yml
- group: auth
  href: https://artifacts.apis.io/runlayer/authentication/runlayer-authentication.yml
  title: ''
  type: Authentication
  url: authentication/runlayer-authentication.yml
- group: design
  href: https://artifacts.apis.io/runlayer/conventions/runlayer-conventions.yml
  title: ''
  type: Conventions
  url: conventions/runlayer-conventions.yml
- group: design
  href: https://artifacts.apis.io/runlayer/conformance/runlayer-conformance.yml
  title: ''
  type: Conformance
  url: conformance/runlayer-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.runlayer.com
- group: auth
  href: https://artifacts.apis.io/runlayer/security/runlayer-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/runlayer-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/runlayer/security/runlayer-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/runlayer-domain-security.yml
- group: design
  href: https://artifacts.apis.io/runlayer/errors/runlayer-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/runlayer-error-codes.yml
- group: design
  href: https://artifacts.apis.io/runlayer/lifecycle/runlayer-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/runlayer-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/runlayer/terms/runlayer-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/runlayer-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/runlayer/privacy/runlayer-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/runlayer-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/runlayer/compliance/runlayer-compliance.yml
  title: ''
  type: Attestations
  url: compliance/runlayer-compliance.yml
- group: other
  href: https://artifacts.apis.io/runlayer/eligibility/runlayer-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/runlayer-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/runlayer/ai-preferences/runlayer-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/runlayer-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/runlayer/data-license/runlayer-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/runlayer-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/runlayer/plugins
created: '2026-07-17'
description: Runlayer (operated by Anysource Inc.) is an enterprise AI control plane and enablement layer for AI agents. It sits as a governed layer between the AI clients employees already use (Claude, Cursor, ChatGPT, Codex, GitHub Copilot, VS Code, Windsurf — 300+ clients) and company systems, connecting them to 18,000+ MCP servers with identity, policy enforcement, runtime security (Runlayer Guard), and audit logging on every request. The platform pairs an MCP gateway, an agent builder (Runlayer Agents), a governed skills/plugins registry (Runlayer Catalog), agent IAM, shadow-AI discovery (Runlayer Watch), and observability. Developers get a tenant-scoped REST Management API (/api/v1), a first-party CLI, Python packages, an OAuth broker, and a platform self-MCP (Runlayer MCP). Backed by a $30M Series A from Felicis and Khosla Ventures (June 2026).
image: https://www.runlayer.com/apple-touch-icon.png
layout: provider
mcp_servers:
- description: First-party "platform self-MCP" — a hosted Runlayer MCP server that lets an assistant query and manage Runlayer itself (audit logs, analytics, server inventory, policies, plugins, skills, agents). Dis
  name: Runlayer MCP
  slug: runlayer-mcp
modified: '2026-07-21'
name: Runlayer
nav: Providers
network: true
overview: 'Runlayer is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Agents, MCP, and API Gateway.


  Runlayer''s developer surface includes documentation, API reference, getting-started guide, engineering blog, signup flow, CLI, authentication, and 22 more developer resources.'
random_paper: 2
score:
  band: thin
  composite: 36.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.31
      facet: regulatory
      mean: 15.1
      score: 23.8
      weight: 0.15
    base: 34.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.08
  coverage:
    artifact_dirs: 21
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 64.4
    discoverability: 71.7
    operational_transparency: 4.8
  previous_composite: 36.1
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/runlayer/runlayer-2026-09-02T154208.png
security:
- kind: authentication
  name: Runlayer Authentication
  slug: runlayer-authentication
  summary_line: apiKey/oauth2/openIdConnect · 4 schemes
- kind: domain-security
  name: Runlayer Domain Security
  slug: runlayer-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Runlayer Trust Center
  slug: runlayer-trust-center
  summary_line: SOC 2, HIPAA, GDPR
slug: runlayer
tags:
- Company
- Artificial Intelligence
- AI Agents
- MCP
- API Gateway
- Security
- Governance
- Identity
- Observability
- Enterprise
website: https://runlayer.com
---
