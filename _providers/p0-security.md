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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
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
  score: 24.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 1
  name: P0 Security Agentic Access
  operation_count: 4
  slug: p0-security-agentic-access
  summary_line: 4 operations · 4 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.p0.app
  baseurl_source: declared
  description: Submit commands that trigger access workflows.
  name: P0 Security Command API
  phrasing_intents:
  - id: submitCommand
    intent: Submit a command to P0
    question: How do I submit a command to P0 from a CI pipeline?
  phrasing_ops: 1
  slug: p0-security-command-api
- baseURL: https://api.p0.app
  baseurl_source: declared
  description: Approve, deny, or revoke just-in-time access requests.
  name: P0 Security Permission Requests API
  phrasing_intents:
  - id: approveRequest
    intent: Approve a permission request
    question: How do I grant a user temporary access through a permission request?
  - id: denyRequest
    intent: Deny a permission request
    question: How do I turn down a user's request for temporary access?
  - id: revokeRequest
    intent: Revoke a granted permission
    question: How do I take back access that was already granted through a permission request?
  phrasing_ops: 3
  slug: p0-security-permission-requests-api
artifact_total: 11
collections:
- collection_type: open
  name: P0 Just-in-Time Access Command API
  slug: open-p0-security-command-api
- collection_type: open
  name: P0 Just-in-Time Access Command Permission Requests API
  slug: open-p0-security-permission-requests-api
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://p0.dev/feed/
- group: other
  href: https://artifacts.apis.io/p0-security/capabilities/p0-security-capability-edges.yml
  title: P0 Security Business Capability Map
  type: CapabilityMap
  url: capabilities/p0-security-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://p0.dev
- group: auth
  href: https://artifacts.apis.io/p0-security/security/p0-security-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/p0-security-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/p0-security/agentic-access/p0-security-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/p0-security-agentic-access.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.p0.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.p0.dev/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.p0.dev/access-management/just-in-time-access/just-in-time-api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.p0.dev/getting-started/p0-security-onboarding
- group: operate
  title: ''
  type: Support
  url: https://support.p0.dev/
- group: company
  title: ''
  type: Blog
  url: https://p0.dev/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/p0-security
- group: start
  title: ''
  type: SignUp
  url: https://p0.app/
- group: start
  title: ''
  type: Login
  url: https://p0.app/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://p0.app/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://p0.app/privacy
- group: auth
  title: ''
  type: TrustCenter
  url: https://p0.dev/trust-center/
- group: auth
  href: https://artifacts.apis.io/p0-security/security/p0-security-trust-center.yml
  title: ''
  type: Compliance
  url: security/p0-security-trust-center.yml
- group: design
  href: https://artifacts.apis.io/p0-security/conformance/p0-security-conformance.yml
  title: ''
  type: Conformance
  url: conformance/p0-security-conformance.yml
- group: build
  href: https://artifacts.apis.io/p0-security/packages/p0-security-packages.yml
  title: ''
  type: Packages
  url: packages/p0-security-packages.yml
- group: build
  href: https://artifacts.apis.io/p0-security/cli/p0-security-cli.yml
  title: ''
  type: CLI
  url: cli/p0-security-cli.yml
- group: agent
  href: https://artifacts.apis.io/p0-security/mcp/p0-security-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/p0-security-mcp.yml
- group: agent
  href: https://artifacts.apis.io/p0-security/llms/p0-security-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/p0-security-llms.txt
- group: operate
  href: https://artifacts.apis.io/p0-security/changelog/p0-security-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/p0-security-changelog.yml
- group: design
  href: https://artifacts.apis.io/p0-security/lifecycle/p0-security-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/p0-security-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/p0-security/conventions/p0-security-conventions.yml
  title: ''
  type: Conventions
  url: conventions/p0-security-conventions.yml
- group: design
  href: https://artifacts.apis.io/p0-security/errors/p0-security-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/p0-security-problem-types.yml
- group: design
  href: https://artifacts.apis.io/p0-security/data-model/p0-security-data-model.yml
  title: ''
  type: DataModel
  url: data-model/p0-security-data-model.yml
- group: other
  href: https://artifacts.apis.io/p0-security/overlays/p0-security-jit-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/p0-security-jit-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/p0-security/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/p0-security/terms/p0-security-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/p0-security-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/p0-security/privacy/p0-security-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/p0-security-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/p0-security/compliance/p0-security-compliance.yml
  title: ''
  type: Attestations
  url: compliance/p0-security-compliance.yml
- group: other
  href: https://artifacts.apis.io/p0-security/eligibility/p0-security-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/p0-security-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/p0-security/ai-preferences/p0-security-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/p0-security-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/p0-security/data-license/p0-security-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/p0-security-data-license.yml
created: '2026-07-17'
description: P0 Security is a cloud-native Privileged Access Management (PAM) platform that governs runtime authorization for human users, machine/service accounts, and AI agents across hybrid and multi-cloud environments. Its AuthZ Control Plane enforces just-in-time (JIT), least-privilege access to AWS, Google Cloud, Azure, Oracle Cloud, Kubernetes, databases, SSH hosts, Okta, and Google Workspace — provisioning short-lived credentials on request, routing approvals through Slack, Microsoft Teams, the web app, or the CLI, and automatically revoking access when it expires. P0 also provides an access inventory and identity graph, posture scanning for over-privileged and stale access, service-account key rotation, and an agentic authorization control plane with a self-hosted MCP Gateway that enforces least-privilege policy on every MCP tool call. Developers integrate P0 through the official p0 CLI, a Terraform provider, and a bearer-authenticated Just-in-Time Access API (Command, Permission
  Request, and Access Policies).
image: https://p0.dev/p0.jpg
layout: provider
mcp_servers:
- description: 'The P0 MCP Gateway is a self-hosted runtime enforcement layer for agentic authorization. It sits in the data path between AI agents (MCP clients) and upstream MCP servers: it proxies MCP tool calls, v'
  name: P0 MCP Gateway
  slug: p0-mcp-gateway
modified: '2026-10-06'
name: P0 Security
nav: Providers
network: true
overview: 'P0 Security publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Command API and Permission Requests API. Tagged areas include Company, Security, Privileged Access Management, Identity and Access Management, and Just-In-Time Access.


  The P0 Security catalog on APIs.io includes 1 Spectral governance ruleset.


  P0 Security''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, signup flow, CLI, and 29 more developer resources.'
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: P0 Security API Rules
  rule_count: 56
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 1
  slug: p0-security-rules
score:
  band: developing
  composite: 46.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.63
      facet: regulatory
      mean: 15.1
      score: 19.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.62
  coverage:
    artifact_dirs: 36
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 31.8
    contract_quality: 54.7
    developer_ergonomics: 55.2
    discoverability: 71.7
    operational_transparency: 19.0
  previous_composite: 46.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
    skills: derived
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
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/p0-security/p0-security-2026-08-07T191227.png
security:
- kind: authentication
  name: P0 Security Authentication
  slug: p0-security-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: P0 Security Domain Security
  slug: p0-security-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: P0 Security Trust Center
  slug: p0-security-trust-center
  summary_line: SOC 2 Type II
skill_count: 1
skills:
- name: Request and approve just-in-time access with P0
  slug: p0-security-request-and-approve-access
  url: https://artifacts.apis.io/p0-security/skills/p0-security-request-and-approve-access.md
slug: p0-security
tags:
- Company
- Security
- Privileged Access Management
- Identity and Access Management
- Just-In-Time Access
- Cloud Security
- Authorization
- Zero Trust
- Agentic Access
- MCP
website: https://p0.dev
---
