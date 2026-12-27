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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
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
  score: 10.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Governed S3-compatible storage API for AI agents
  name: IronShard API
  slug: api
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/ironshard-ai/plans/ironshard-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ironshard-ai-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.ironshard.ai/trust-center
- group: auth
  href: https://artifacts.apis.io/ironshard-ai/authentication/ironshard-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ironshard-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/ironshard-ai/conformance/ironshard-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ironshard-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ironshard-ai/llms/ironshard-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ironshard-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/ironshard-ai/mcp/ironshard-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ironshard-ai-mcp.yml
- group: other
  href: https://artifacts.apis.io/ironshard-ai/hosts/ironshard-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ironshard-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/ironshard-ai/vendors/ironshard-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ironshard-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ironshard.ai/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ironshard.ai/legal/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/IronShardAI
- group: auth
  href: https://artifacts.apis.io/ironshard-ai/security/ironshard-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/ironshard-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/ironshard-ai/security/ironshard-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ironshard-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ironshard.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.ironshard.ai/docs
- group: docs
  title: ''
  type: Documentation
  url: https://www.ironshard.ai/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://www.ironshard.ai/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://www.ironshard.ai/docs/s3-quickstart
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://agents-mcp.ironshard.ai/mcp
  - status: 401
    url: https://mcp.ironshard.ai/mcp
  - status: 200
    url: https://ironshard.ai/
  reason: partner-login
  state: gated
created: '2026-11-12'
description: IronShard provides governed S3-compatible storage tailored for AI agents, enabling secure, copy‑on‑write bucket branches that agents can access via the Managed Compute Protocol (MCP). Their platform offers per‑agent access control, automatic snapshots, and a zero‑credit‑card free tier, positioning it as a storage solution for autonomous AI workloads. The service includes detailed audit logs, compliance controls, and integration guides for popular LLMs, aiming to simplify data management for agentic applications.
layout: provider
mcp_servers:
- description: Remote MCP server at agents-mcp.ironshard.ai.
  name: IronShard MCP Server
  slug: ironshard-ai-mcp-yml
modified: '2026-11-12'
name: IronShard
nav: Providers
network: true
overview: 'IronShard is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Storage, Artificial Intelligence, Cloud, S3, and MCP.


  IronShard''s developer surface includes authentication, documentation, pricing, getting-started guide, and 14 more developer resources.'
plans:
- name: IronShard Plans Pricing
  plan_count: 1
  slug: ironshard-ai-plans-pricing
random_paper: 17
score:
  band: thin
  composite: 29.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.31
      facet: regulatory
      mean: 15.1
      score: 23.8
      weight: 0.15
    base: 28.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.88
  coverage:
    artifact_dirs: 13
    catalog_earned: 38.0
    catalog_earned_first_party: 8.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 41.9
    discoverability: 63.3
    operational_transparency: 4.8
  previous_composite: 29.9
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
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
screenshot: https://apis.io/screenshots/ironshard-ai/ironshard-ai-2026-12-08T221318.png
security:
- kind: authentication
  name: IronShard Authentication
  slug: ironshard-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: IronShard Domain Security
  slug: ironshard-ai-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: trust-center
  name: IronShard Trust Center
  slug: ironshard-ai-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018, PCI DSS, GDPR, CSA STAR
skill_count: 1
skills:
- name: ironshard
  slug: ironshard
slug: ironshard-ai
tags:
- Storage
- Artificial Intelligence
- Cloud
- S3
- MCP
website: https://ironshard.ai/
---
