---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - scopes
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: true
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_server: verified
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    pagination_ratio: partial
    protected_resource_metadata: verified
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    well_known_catalog: false
  schema_version: '0.2'
  score: 58.2
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 37
  human_in_the_loop: 5
  name: Lightrun Agentic Access
  operation_count: 67
  slug: lightrun-agentic-access
  summary_line: 67 operations · 37 acting · 5 human-in-the-loop
api_count: 1
apis:
- baseURL: https://app.lightrun.com/api/v1
  baseurl_source: declared
  description: Actions API.
  name: Lightrun Actions API
  slug: lightrun-actions-api
- baseURL: https://app.lightrun.com/api/v1
  baseurl_source: declared
  description: Agent Pools API.
  name: Lightrun Agent Pools API
  slug: lightrun-agent-pools-api
- baseURL: https://app.lightrun.com/api/v1
  baseurl_source: declared
  description: Agents API.
  name: Lightrun Agents API
  slug: lightrun-agents-api
- baseURL: https://app.lightrun.com/api/v1
  baseurl_source: declared
  description: Custom sources API.
  name: Lightrun Custom sources API
  slug: lightrun-custom-sources-api
- baseURL: https://app.lightrun.com/api/v1
  baseurl_source: declared
  description: Debug Cases API.
  name: Lightrun Debug Cases API
  slug: lightrun-debug-cases-api
- baseURL: https://app.lightrun.com/api/v1
  baseurl_source: declared
  description: The Debug Runbook methods API from Lightrun — 1 operation(s) for debug runbook methods.
  name: Lightrun Debug Runbook methods API
  slug: lightrun-debug-runbook-methods-api
- baseURL: https://app.lightrun.com/api/v1
  baseurl_source: declared
  description: Debug Runbooks API.
  name: Lightrun Debug Runbooks API
  slug: lightrun-debug-runbooks-api
- baseURL: https://app.lightrun.com/api/v1
  baseurl_source: declared
  description: Debug Runbooks Configuration API.
  name: Lightrun Debug Runbooks Configuration API
  slug: lightrun-debug-runbooks-configuration-api
- baseURL: https://app.lightrun.com/api/v1
  baseurl_source: declared
  description: Dynamic SBOM API.
  name: Lightrun Dynamic SBOM API
  slug: lightrun-dynamic-sbom-api
- baseURL: https://app.lightrun.com/api/v1
  baseurl_source: declared
  description: Identity Management (IdM) configuration API
  name: Lightrun Identity Management (IdM) configuration API
  slug: lightrun-identity-management-idm-configuration-api
- baseURL: https://app.lightrun.com/api/v1
  baseurl_source: declared
  description: Just-In-Time Access API.
  name: Lightrun Just-In-Time Access API
  slug: lightrun-just-in-time-access-api
- baseURL: https://app.lightrun.com/api/v1
  baseurl_source: declared
  description: Company License API.
  name: Lightrun License API
  slug: lightrun-license-api
- baseURL: https://app.lightrun.com/api/v1
  baseurl_source: declared
  description: Lightrun feature flags status API.
  name: Lightrun feature flags status API
  slug: lightrun-lightrun-feature-flags-status-api
- baseURL: https://app.lightrun.com/api/v1
  baseurl_source: declared
  description: Loaded packages API.
  name: Lightrun Loaded packages API
  slug: lightrun-loaded-packages-api
- baseURL: https://app.lightrun.com/api/v1
  baseurl_source: declared
  description: SMTP connectivity configuration API
  name: Lightrun SMTP connectivity configuration API
  slug: lightrun-smtp-connectivity-configuration-api
- baseURL: https://app.lightrun.com/api/v1
  baseurl_source: declared
  description: System access API key management API.
  name: Lightrun System access API key API
  slug: lightrun-system-access-api-key-api
- baseURL: https://app.lightrun.com/api/v1
  baseurl_source: declared
  description: Tags API.
  name: Lightrun Tags API
  slug: lightrun-tags-api
- baseURL: https://app.lightrun.com/api/v1
  baseurl_source: declared
  description: User Groups API.
  name: Lightrun User Groups API
  slug: lightrun-user-groups-api
- baseURL: https://app.lightrun.com/api/v1
  baseurl_source: declared
  description: Users API.
  name: Lightrun Users API
  slug: lightrun-users-api
- baseURL: https://app.lightrun.com/api/v1
  baseurl_source: declared
  description: Watched packages API.
  name: Lightrun Watched packages API
  slug: lightrun-watched-packages-api
artifact_total: 54
asyncapis:
- description: ''
  name: Lightrun Webhooks
  slug: lightrun-webhooks
collections:
- collection_type: open
  name: Lightrun Actions API
  slug: open-lightrun-actions-api
- collection_type: open
  name: Lightrun Actions Agent Pools API
  slug: open-lightrun-agent-pools-api
- collection_type: open
  name: Lightrun Actions Agents API
  slug: open-lightrun-agents-api
- collection_type: open
  name: Lightrun Actions Custom sources API
  slug: open-lightrun-custom-sources-api
- collection_type: open
  name: Lightrun Actions Debug Cases API
  slug: open-lightrun-debug-cases-api
- collection_type: open
  name: Lightrun Actions Debug Runbook methods API
  slug: open-lightrun-debug-runbook-methods-api
- collection_type: open
  name: Lightrun Actions Debug Runbooks API
  slug: open-lightrun-debug-runbooks-api
- collection_type: open
  name: Lightrun Actions Debug Runbooks Configuration API
  slug: open-lightrun-debug-runbooks-configuration-api
- collection_type: open
  name: Lightrun Actions Dynamic SBOM API
  slug: open-lightrun-dynamic-sbom-api
- collection_type: open
  name: Lightrun Actions Identity Management (IdM) configuration API
  slug: open-lightrun-identity-management-idm-configuration-api
- collection_type: open
  name: Lightrun Actions Just-In-Time Access API
  slug: open-lightrun-just-in-time-access-api
- collection_type: open
  name: Lightrun Actions License API
  slug: open-lightrun-license-api
- collection_type: open
  name: Lightrun Actions Lightrun feature flags status API
  slug: open-lightrun-lightrun-feature-flags-status-api
- collection_type: open
  name: Lightrun Actions Loaded packages API
  slug: open-lightrun-loaded-packages-api
- collection_type: open
  name: Lightrun Actions SMTP connectivity configuration API
  slug: open-lightrun-smtp-connectivity-configuration-api
- collection_type: open
  name: Lightrun Actions System access API key API
  slug: open-lightrun-system-access-api-key-api
- collection_type: open
  name: Lightrun Actions Tags API
  slug: open-lightrun-tags-api
- collection_type: open
  name: Lightrun Actions User Groups API
  slug: open-lightrun-user-groups-api
- collection_type: open
  name: Lightrun Actions Users API
  slug: open-lightrun-users-api
- collection_type: open
  name: Lightrun Actions Watched packages API
  slug: open-lightrun-watched-packages-api
common:
- group: commercial
  href: https://artifacts.apis.io/lightrun/plans/lightrun-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lightrun-plans-pricing.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/lightrun/overview
- group: company
  title: ''
  type: BlogRSS
  url: https://lightrun.com/feed/
- group: other
  href: https://artifacts.apis.io/lightrun/capabilities/lightrun-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/lightrun-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://lightrun.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.lightrun.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.lightrun.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.lightrun.com/public-api/api-reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.lightrun.com/get-started/
- group: company
  title: ''
  type: Blog
  url: https://lightrun.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/lightrun-platform
- group: commercial
  title: ''
  type: Pricing
  url: https://lightrun.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://app.lightrun.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lightrun.com/privacy-policy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.lightrun.com/
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.lightrun.com/release_notes/functionality-changes-deprecations/
- group: operate
  href: https://artifacts.apis.io/lightrun/changelog/lightrun-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/lightrun-changelog.yml
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://docs.lightrun.com/release_notes/lightrun-release-notes/
- group: design
  href: https://artifacts.apis.io/lightrun/lifecycle/lightrun-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/lightrun-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/lightrun/mcp/lightrun-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/lightrun-mcp.yml
- group: agent
  href: https://artifacts.apis.io/lightrun/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/lightrun/agentic-access/lightrun-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lightrun-agentic-access.yml
- group: build
  href: https://artifacts.apis.io/lightrun/cli/lightrun-cli.yml
  title: ''
  type: CLI
  url: cli/lightrun-cli.yml
- group: build
  href: https://artifacts.apis.io/lightrun/packages/lightrun-packages.yml
  title: ''
  type: Packages
  url: packages/lightrun-packages.yml
- group: build
  href: https://artifacts.apis.io/lightrun/packages/lightrun-packages.yml
  title: ''
  type: SDKs
  url: packages/lightrun-packages.yml
- group: design
  href: https://artifacts.apis.io/lightrun/asyncapi/lightrun-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/lightrun-webhooks.yml
- group: auth
  href: https://artifacts.apis.io/lightrun/authentication/lightrun-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lightrun-authentication.yml
- group: auth
  href: https://artifacts.apis.io/lightrun/scopes/lightrun-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/lightrun-scopes.yml
- group: design
  href: https://artifacts.apis.io/lightrun/conventions/lightrun-conventions.yml
  title: ''
  type: Conventions
  url: conventions/lightrun-conventions.yml
- group: design
  href: https://artifacts.apis.io/lightrun/errors/lightrun-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lightrun-problem-types.yml
- group: design
  href: https://artifacts.apis.io/lightrun/data-model/lightrun-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lightrun-data-model.yml
- group: design
  href: https://artifacts.apis.io/lightrun/conformance/lightrun-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lightrun-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.lightrun.com/
- group: auth
  href: https://artifacts.apis.io/lightrun/security/lightrun-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/lightrun-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/lightrun/security/lightrun-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lightrun-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/lightrun/well-known/lightrun-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lightrun-well-known.yml
- group: other
  href: https://artifacts.apis.io/lightrun/well-known/lightrun-openid-configuration.json
  title: ''
  type: OpenIDConnect
  url: well-known/lightrun-openid-configuration.json
- group: agent
  href: https://artifacts.apis.io/lightrun/llms/lightrun-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lightrun-llms.txt
- group: other
  href: https://artifacts.apis.io/lightrun/overlays/lightrun-public-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/lightrun-public-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/lightrun/privacy/lightrun-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/lightrun-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/lightrun/deprecation/lightrun-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/lightrun-deprecation-policy.yml
created: '2026-07-17'
description: Lightrun is a developer-native observability and live-debugging platform. Language agents embedded in a running JVM, Python, Node.js or .NET process accept dynamic actions — logs, snapshots, counters, tic-toc timings and custom metrics — placed on a file and line while the application keeps serving traffic, so engineers can inspect production behavior without redeploying, restarting or attaching a traditional debugger. The platform is driven from JetBrains, VS Code and Visual Studio plugins, a Java CLI, a bearer-authenticated Public REST API, and a published MCP server that gives AI coding assistants live runtime context. Around that core it adds agent-pool RBAC, PII redaction, SSO and SCIM provisioning, and a Dynamic SBOM surface that reports which third-party packages are actually reachable at runtime.
finops:
- has_sources: true
  method: derived
  name: Lightrun Finops
  primary_unit: ''
  service_category: ''
  slug: lightrun-finops
  template: true
image: https://lightrun.com/
layout: provider
mcp_servers:
- description: Connect AI assistants to live runtime context for production debugging.
  name: Lightrun MCP Server
  slug: com-lightrun-mcp-server
modified: '2026-10-06'
name: Lightrun
nav: Providers
network: true
overview: 'Lightrun publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 20 APIs, including Actions API, Agent Pools API, Agents API, and 17 more. Tagged areas include Company, Developer Tools, Observability, Debugging, and Monitoring.


  The Lightrun catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Lightrun''s developer surface includes documentation, API reference, getting-started guide, engineering blog, pricing, signup flow, changelog, and 34 more developer resources.'
plans:
- name: Lightrun Plans Pricing
  plan_count: 5
  slug: lightrun-plans-pricing
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Lightrun API Rules
  rule_count: 55
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 10
  slug: lightrun-rules
scopes:
- name: Lightrun Scopes
  scope_count: 0
  slug: lightrun-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: strong
  composite: 63.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.14
      facet: regulatory
      mean: 15.1
      score: 29.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 61.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.2
  coverage:
    artifact_dirs: 37
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 70.2
    contract_governance: 31.8
    contract_quality: 62.1
    developer_ergonomics: 75.0
    discoverability: 75.0
    operational_transparency: 45.2
  previous_composite: 63.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 20
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.4
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/lightrun/lightrun-2026-07-25T225125.png
security:
- kind: authentication
  name: Lightrun Authentication
  slug: lightrun-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Lightrun Domain Security
  slug: lightrun-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Lightrun Trust Center
  slug: lightrun-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, GDPR
skill_count: 4
skills:
- name: lightrun-ask-prod
  slug: lightrun-ask-prod
- name: lightrun-error-remediation-automation
  slug: lightrun-error-remediation-automation
- name: lightrun-live-runtime-debugging
  slug: lightrun-live-runtime-debugging
- name: lightrun-runtime-aware-pr-review
  slug: lightrun-runtime-aware-pr-review
slug: lightrun
tags:
- Company
- Developer Tools
- Observability
- Debugging
- Monitoring
- Logging
- Application Performance
- Agent Skills
- MCP
- DevOps
website: https://lightrun.com/
---
