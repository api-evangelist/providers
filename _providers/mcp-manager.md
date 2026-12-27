---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: documented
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Control-plane surface that lets an agent or script manage MCP Manager configuration — servers, gateways, identities, hosts, teams, roles, logs, and integrations — with the same actions as the app, sco
  name: MCP Manager Admin API
  slug: mcp-manager-admin-api
artifact_total: 10
asyncapis:
- description: ''
  name: Mcp Manager Webhooks
  slug: mcp-manager-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/mcp-manager/plans/mcp-manager-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mcp-manager-plans-pricing.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://mcpmanager.ai/feed/
- group: company
  title: ''
  type: Website
  url: https://mcpmanager.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.mcpmanager.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.mcpmanager.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.mcpmanager.ai/admin-api/reference/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.mcpmanager.ai/get-started/introduction
- group: company
  title: ''
  type: Blog
  url: https://mcpmanager.ai/categories/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://mcpmanager.ai/pricing-plans/
- group: start
  title: ''
  type: SignUp
  url: https://mcpmanager.ai/free-trial/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mcpmanager.ai/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mcpmanager.ai/policy/
- group: operate
  title: ''
  type: Roadmap
  url: https://docs.mcpmanager.ai/admin-api/roadmap
- group: operate
  title: ''
  type: StatusPage
  url: https://status.mcpmanager.ai/
- group: agent
  href: https://artifacts.apis.io/mcp-manager/mcp/mcp-manager-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/mcp-manager-mcp.yml
- group: agent
  href: https://artifacts.apis.io/mcp-manager/skills/mcp-manager-skill.md
  title: ''
  type: AgentSkill
  url: skills/mcp-manager-skill.md
- group: agent
  href: https://artifacts.apis.io/mcp-manager/llms/mcp-manager-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mcp-manager-llms.txt
- group: auth
  href: https://artifacts.apis.io/mcp-manager/authentication/mcp-manager-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mcp-manager-authentication.yml
- group: design
  href: https://artifacts.apis.io/mcp-manager/conventions/mcp-manager-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mcp-manager-conventions.yml
- group: design
  href: https://artifacts.apis.io/mcp-manager/conventions/mcp-manager-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/mcp-manager-conventions.yml
- group: design
  href: https://artifacts.apis.io/mcp-manager/errors/mcp-manager-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mcp-manager-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mcp-manager/conformance/mcp-manager-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mcp-manager-conformance.yml
- group: auth
  href: https://artifacts.apis.io/mcp-manager/security/mcp-manager-trust-center.yml
  title: ''
  type: Compliance
  url: security/mcp-manager-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/mcp-manager/security/mcp-manager-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/mcp-manager-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/mcp-manager/security/mcp-manager-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mcp-manager-domain-security.yml
- group: design
  href: https://artifacts.apis.io/mcp-manager/lifecycle/mcp-manager-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/mcp-manager-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/mcp-manager/data-model/mcp-manager-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mcp-manager-data-model.yml
- group: design
  href: https://artifacts.apis.io/mcp-manager/asyncapi/mcp-manager-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/mcp-manager-webhooks.yml
- group: commercial
  href: https://artifacts.apis.io/mcp-manager/terms/mcp-manager-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mcp-manager-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mcp-manager/privacy/mcp-manager-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mcp-manager-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mcp-manager/compliance/mcp-manager-compliance.yml
  title: ''
  type: Attestations
  url: compliance/mcp-manager-compliance.yml
- group: other
  href: https://artifacts.apis.io/mcp-manager/eligibility/mcp-manager-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mcp-manager-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/mcp-manager/ai-preferences/mcp-manager-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/mcp-manager-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/mcp-manager/data-license/mcp-manager-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/mcp-manager-data-license.yml
created: '2026-07-17'
description: MCP Manager, by Usercentrics, is an enterprise governance and security layer for the Model Context Protocol (MCP). It sits as a governed gateway between AI clients (Claude, ChatGPT, Cursor, and custom agents) and MCP servers — SaaS tools, internal databases, and custom servers — authenticating every request, brokering per-user or shared identities, inspecting traffic against gateway rules (regex, Microsoft Presidio, and custom rule engines) for PII and prompt-injection defense, provisioning tool allowlists, and logging every call with full attribution plus OpenTelemetry export to any SIEM. It ships an Admin API and MCP server (closed beta) that manage servers, gateways, identities, hosts, teams, roles, and logs over both MCP tools and a REST twin.
finops:
- has_sources: true
  method: derived
  name: MCP Manager Finops
  primary_unit: subscription
  service_category: ''
  slug: mcp-manager-finops
  template: false
image: https://mcpmanager.ai/wp-content/uploads/mcp-manager-og-share-image.png
layout: provider
mcp_servers:
- description: MCP server; 63 tools listed.
  name: MCP Manager MCP Server
  slug: mcp-manager-mcp-yml
modified: '2026-10-06'
name: MCP Manager
nav: Providers
network: true
overview: 'MCP Manager is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, MCP, AI Governance, API Gateway, and Security.


  The MCP Manager catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  MCP Manager''s developer surface includes documentation, API reference, getting-started guide, engineering blog, pricing, signup flow, authentication, and 27 more developer resources.'
plans:
- name: MCP Manager Plans Pricing
  plan_count: 4
  slug: mcp-manager-plans-pricing
- name: MCP Manager Price Estimates
  plan_count: 0
  slug: mcp-manager-price-estimates
random_paper: 16
score:
  band: strong
  composite: 55.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    base: 54.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.53
  coverage:
    artifact_dirs: 26
    catalog_earned: 52.0
    catalog_earned_first_party: 12.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 100.0
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 58.1
    discoverability: 71.7
    operational_transparency: 26.2
  previous_composite: 55.5
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mcp-manager/mcp-manager-2026-08-07T172245.png
security:
- kind: authentication
  name: MCP Manager Authentication
  slug: mcp-manager-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: MCP Manager Domain Security
  slug: mcp-manager-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: MCP Manager Trust Center
  slug: mcp-manager-trust-center
  summary_line: SOC 2 Type 2, HIPAA, ISO 27001:2022, ISO 27701:2019, TISAX Level 3
skill_count: 1
skills:
- name: Mcpmanager
  slug: mcp-manager-skill
  url: https://artifacts.apis.io/mcp-manager/skills/mcp-manager-skill.md
slug: mcp-manager
tags:
- Company
- MCP
- AI Governance
- API Gateway
- Security
- Observability
- DLP
- Identity
- RBAC
- Enterprise
website: https://mcpmanager.ai/
---
