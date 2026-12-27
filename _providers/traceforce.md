---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Traceforce Agentic Access
  operation_count: 43
  slug: traceforce-agentic-access
  summary_line: 43 operations · 1 acting
api_count: 1
apis:
- baseURL: https://api.traceforce.co
  baseurl_source: declared
  description: User accounts signed in to AI agents.
  name: Traceforce Agent Accounts API
  slug: traceforce-agent-accounts-api
- baseURL: https://api.traceforce.co
  baseurl_source: declared
  description: Individual occurrences of agent issues (per-device).
  name: Traceforce Agent Incidents API
  slug: traceforce-agent-incidents-api
- baseURL: https://api.traceforce.co
  baseurl_source: declared
  description: Per-user, per-device deployments of AI agents.
  name: Traceforce Agent Instances API
  slug: traceforce-agent-instances-api
- baseURL: https://api.traceforce.co
  baseurl_source: declared
  description: Security issue types detected on agents (aggregated by issue type).
  name: Traceforce Agent Issues API
  slug: traceforce-agent-issues-api
- baseURL: https://api.traceforce.co
  baseurl_source: declared
  description: AI agent products deployed in your org.
  name: Traceforce Agents API
  slug: traceforce-agents-api
- baseURL: https://api.traceforce.co
  baseurl_source: declared
  description: Authentication — exchange client credentials for a bearer token. Required before calling any other endpoint.
  name: Traceforce Auth API
  slug: traceforce-auth-api
- baseURL: https://api.traceforce.co
  baseurl_source: declared
  description: Endpoint devices where Traceforce tracks AI agent activity.
  name: Traceforce Devices API
  slug: traceforce-devices-api
- baseURL: https://api.traceforce.co
  baseurl_source: declared
  description: Users synced from your identity provider via Directory Sync. Membership is managed in the identity provider and read-only in Traceforce.
  name: Traceforce Directory Users API
  slug: traceforce-directory-users-api
- baseURL: https://api.traceforce.co
  baseurl_source: declared
  description: Per-device sightings of LLM models on API hosts.
  name: Traceforce LLM Model Instances API
  slug: traceforce-llm-model-instances-api
- baseURL: https://api.traceforce.co
  baseurl_source: declared
  description: LLM models observed in use in your org.
  name: Traceforce LLM Models API
  slug: traceforce-llm-models-api
- baseURL: https://api.traceforce.co
  baseurl_source: declared
  description: Individual occurrences of MCP issues (per-instance).
  name: Traceforce MCP Incidents API
  slug: traceforce-mcp-incidents-api
- baseURL: https://api.traceforce.co
  baseurl_source: declared
  description: Per-agent, per-device configurations of MCP servers.
  name: Traceforce MCP Instances API
  slug: traceforce-mcp-instances-api
- baseURL: https://api.traceforce.co
  baseurl_source: declared
  description: Security issue types detected on MCP servers (aggregated by issue type).
  name: Traceforce MCP Issues API
  slug: traceforce-mcp-issues-api
- baseURL: https://api.traceforce.co
  baseurl_source: declared
  description: MCP (Model Context Protocol) servers deployed in your org.
  name: Traceforce MCPs API
  slug: traceforce-mcps-api
- baseURL: https://api.traceforce.co
  baseurl_source: declared
  description: Prompt-injection attempts detected in AI agent conversations.
  name: Traceforce Prompt Injection Findings API
  slug: traceforce-prompt-injection-findings-api
- baseURL: https://api.traceforce.co
  baseurl_source: declared
  description: Risky actions detected in AI agent tool calls.
  name: Traceforce Risky Action Findings API
  slug: traceforce-risky-action-findings-api
- baseURL: https://api.traceforce.co
  baseurl_source: declared
  description: Credentials or PII detected in AI agent conversations.
  name: Traceforce Sensitive Data Findings API
  slug: traceforce-sensitive-data-findings-api
- baseURL: https://api.traceforce.co
  baseurl_source: declared
  description: 'Groups for policy scoping and reporting: created in Traceforce (devices) or synced from your identity provider (users).'
  name: Traceforce User Groups API
  slug: traceforce-user-groups-api
artifact_total: 35
common:
- group: agent
  href: https://artifacts.apis.io/traceforce/agentic-access/traceforce-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/traceforce-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/traceforce/rate-limits/traceforce-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/traceforce-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/traceforce/plans/traceforce-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/traceforce-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/traceforce/rules/traceforce-rules.yml
  title: ''
  type: Spectral
  url: rules/traceforce-rules.yml
- group: design
  href: https://artifacts.apis.io/traceforce/json-ld/traceforce-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/traceforce-context.jsonld
- group: design
  href: https://artifacts.apis.io/traceforce/vocabulary/traceforce-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/traceforce-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/traceforce/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/traceforce/data-model/traceforce-data-model.yml
  title: ''
  type: DataModel
  url: data-model/traceforce-data-model.yml
- group: operate
  href: https://artifacts.apis.io/traceforce/changelog/traceforce-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/traceforce-changelog.yml
- group: design
  href: https://artifacts.apis.io/traceforce/conventions/traceforce-conventions.yml
  title: ''
  type: Conventions
  url: conventions/traceforce-conventions.yml
- group: operate
  href: https://artifacts.apis.io/traceforce/lifecycle/traceforce-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/traceforce-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/traceforce/lifecycle/traceforce-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/traceforce-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/traceforce/errors/traceforce-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/traceforce-problem-types.yml
- group: design
  href: https://artifacts.apis.io/traceforce/conformance/traceforce-conformance.yml
  title: ''
  type: Conformance
  url: conformance/traceforce-conformance.yml
- group: other
  href: https://artifacts.apis.io/traceforce/overlays/traceforce-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/traceforce-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/traceforce/hosts/traceforce-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/traceforce-hosts.yml
- group: build
  href: https://artifacts.apis.io/traceforce/integrations/traceforce-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/traceforce-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/traceforce/vendors/traceforce-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/traceforce-vendors.yml
- group: build
  href: https://artifacts.apis.io/traceforce/packages/traceforce-packages.yml
  title: ''
  type: SDKs
  url: packages/traceforce-packages.yml
- group: build
  href: https://artifacts.apis.io/traceforce/packages/traceforce-packages.yml
  title: ''
  type: Packages
  url: packages/traceforce-packages.yml
- group: auth
  href: https://artifacts.apis.io/traceforce/authentication/traceforce-authentication.yml
  title: ''
  type: Authentication
  url: authentication/traceforce-authentication.yml
- group: auth
  href: https://artifacts.apis.io/traceforce/security/traceforce-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/traceforce-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.traceforce.ai
- group: docs
  title: ''
  type: Documentation
  url: https://traceforce.readme.io/docs/overview
- group: docs
  title: ''
  type: APIReference
  url: https://traceforce.readme.io/reference
- group: start
  title: ''
  type: Quickstart
  url: https://traceforce.readme.io/docs/quickstart
- group: start
  title: ''
  type: SignUp
  url: https://trial.traceforce.co
- group: commercial
  title: ''
  type: Pricing
  url: https://www.traceforce.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.traceforce.ai/blogs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/traceforce
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.traceforce.ai/legal
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.traceforce.ai/legal
- group: auth
  title: ''
  type: TrustCenter
  url: https://traceforce.trust.cyberbase.ai/
- group: auth
  title: ''
  type: SecurityAdvisories
  url: https://www.traceforce.ai/security-advisories
- group: operate
  title: ''
  type: Contact
  url: https://www.traceforce.ai/contact-us
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/traceforce-security
- group: other
  title: ''
  type: X
  url: https://x.com/traceforceai
created: '2026-12-24'
description: Traceforce is a San Francisco-based, Y Combinator-backed cybersecurity company (founded 2025) building an AI security and control platform for employee devices. Its on-device agent gives security teams visibility into browser AI, desktop AI apps, CLI coding agents and MCP servers on each device, tracks tool calls, scores agent and MCP server risk, and enforces policies deployed through MDM tools such as Jamf Pro and Intune. It publishes product docs and an API reference on ReadMe, security advisories, and the open-source mcp-xray scanner on GitHub.
image: https://cdn.prod.website-files.com/6a337860fcbf50b53c7a1c80/6a3a3baf9cbd8d33814e167d_home%20open%20graph.avif
json_schemas:
- name: ContainmentEventListResponse
  property_count: 3
  slug: traceforce-containment-event-list-response
- name: DeviceListResponse
  property_count: 3
  slug: traceforce-device-list-response
- name: Device
  property_count: 25
  slug: traceforce-device
- name: FindingListResponse
  property_count: 3
  slug: traceforce-finding-list-response
- name: Finding
  property_count: 30
  slug: traceforce-finding
- name: McpInstanceListResponse
  property_count: 3
  slug: traceforce-mcp-instance-list-response
jsonld:
- class_count: 45
  name: Traceforce Context
  property_count: 144
  slug: traceforce-context
layout: provider
modified: '2026-12-24'
name: Traceforce
nav: Providers
network: true
overview: 'Traceforce publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Agent Accounts API, Agent Incidents API, Agent Instances API, and 15 more. Tagged areas include Company, Cybersecurity, AI Security, AI Agents, and MCP.


  The Traceforce catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Traceforce''s developer surface includes changelog, authentication, documentation, API reference, quickstart, signup flow, pricing, and 30 more developer resources.'
plans:
- name: Traceforce Plans Pricing
  plan_count: 3
  slug: traceforce-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 1
  name: Traceforce Rate Limits
  slug: traceforce-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Traceforce API Rules
  rule_count: 63
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 8
  slug: traceforce-rules
score:
  band: strong
  composite: 60.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.36
  coverage:
    artifact_dirs: 27
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 68.1
    contract_governance: 35.6
    contract_quality: 76.7
    developer_ergonomics: 50.6
    discoverability: 66.1
    operational_transparency: 45.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 18
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Traceforce Authentication
  slug: traceforce-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Traceforce Domain Security
  slug: traceforce-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 4
skills:
- name: inventory-devices-and-models
  slug: traceforce-inventory-devices-and-models
  url: https://artifacts.apis.io/traceforce/skills/traceforce-inventory-devices-and-models.md
- name: review-data-exposure-findings
  slug: traceforce-review-data-exposure-findings
  url: https://artifacts.apis.io/traceforce/skills/traceforce-review-data-exposure-findings.md
- name: triage-agent-incidents
  slug: traceforce-triage-agent-incidents
  url: https://artifacts.apis.io/traceforce/skills/traceforce-triage-agent-incidents.md
- name: triage-mcp-server-risk
  slug: traceforce-triage-mcp-server-risk
  url: https://artifacts.apis.io/traceforce/skills/traceforce-triage-mcp-server-risk.md
slug: traceforce
tags:
- Company
- Cybersecurity
- AI Security
- AI Agents
- MCP
- Endpoint Security
- Device Management
- Observability
website: https://www.traceforce.ai
---
