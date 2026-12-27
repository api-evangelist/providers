---
access_model:
  confidence: medium
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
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
    idempotency: derived
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 40.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Adlumin Agentic Access
  operation_count: 11
  slug: adlumininc-agentic-access
  summary_line: 11 operations · 1 acting
api_count: 1
apis:
- description: First-party Model Context Protocol server distributed by N-able as a downloadable Python package. Wraps the eleven Adlumin v1 REST endpoints as thirteen MCP tools (including two firewall aggregation t
  name: Adlumin MCP Server
  slug: adlumin-mcp-server
- baseURL: https://api.adlumin.com/v1
  baseurl_source: declared
  description: Hosts, groups, and shares flagged as at-risk
  name: Adlumin At-Risk Assets API
  phrasing_intents:
  - id: getAtRiskGroups
    intent: List at-risk Active Directory groups
    question: Which Active Directory groups have overly permissive permissions?
  - id: getAtRiskShares
    intent: List at-risk network shares
    question: Which network shares have world-readable or writable access?
  - id: getAtRiskSystems
    intent: List at-risk hosts and workstations
    question: Which workstations are flagged as at-risk?
  phrasing_ops: 3
  slug: adlumininc-at-risk-assets-api
- baseURL: https://api.adlumin.com/v1
  baseurl_source: declared
  description: Compliance and policy insights
  name: Adlumin Compliance API
  phrasing_intents:
  - id: getComplianceInsights
    intent: Get compliance and policy violation metrics
    question: How many inactive AD accounts does my tenant have?
  phrasing_ops: 1
  slug: adlumininc-compliance-api
- baseURL: https://api.adlumin.com/v1
  baseurl_source: declared
  description: Security detection events and acknowledgement
  name: Adlumin Detections API
  phrasing_intents:
  - id: getDetections
    intent: List security detections
    question: Which detections has Adlumin found in my tenant?
  - id: postAcknowledgeDetections
    intent: Acknowledge detections
    question: How do I mark detections as acknowledged so they leave the active dashboard?
  phrasing_ops: 2
  slug: adlumininc-detections-api
- baseURL: https://api.adlumin.com/v1
  baseurl_source: declared
  description: Endpoint agent and device telemetry
  name: Adlumin Endpoint API
  phrasing_intents:
  - id: getEndpointData
    intent: List endpoint agent telemetry
    question: What telemetry does each agent report about the device it monitors?
  - id: getCompleteEndpointData
    intent: Get a tenant-wide endpoint summary
    question: How many endpoints are at risk across my whole tenant right now?
  - id: getDeviceData
    intent: List registered devices
    question: Which hosts are registered with my tenant, regardless of whether an agent is installed?
  phrasing_ops: 3
  slug: adlumininc-endpoint-api
- baseURL: https://api.adlumin.com/v1
  baseurl_source: declared
  description: Firewall event logs
  name: Adlumin Firewall API
  phrasing_intents:
  - id: getFirewall
    intent: List firewall log events
    question: Which firewall rules blocked traffic on my network?
  phrasing_ops: 1
  slug: adlumininc-firewall-api
- baseURL: https://api.adlumin.com/v1
  baseurl_source: declared
  description: Network health and traffic data
  name: Adlumin Network API
  phrasing_intents:
  - id: getNetworkData
    intent: Get network health statistics
    question: What is my network health score and which risk metrics drive it?
  phrasing_ops: 1
  slug: adlumininc-network-api
artifact_total: 20
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.n-able.com/feed
- group: other
  href: https://artifacts.apis.io/adlumininc/capabilities/adlumininc-capability-edges.yml
  title: Adlumin Business Capability Map
  type: CapabilityMap
  url: capabilities/adlumininc-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/adlumininc/agentic-access/adlumininc-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/adlumininc-agentic-access.yml
- group: company
  title: ''
  type: Website
  url: https://www.n-able.com/products/adlumin
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.n-able.com/adlumin
- group: docs
  title: ''
  type: Documentation
  url: https://developer.n-able.com/adlumin/docs/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://developer.n-able.com/adlumin/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.n-able.com/adlumin/docs/getting-started
- group: operate
  title: ''
  type: Support
  url: https://www.n-able.com/contact
- group: company
  title: ''
  type: Blog
  url: https://www.n-able.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Adlumin
- group: start
  title: ''
  type: Login
  url: https://portal.adlumin.com/users/sign_in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.n-able.com/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.n-able.com/legal/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://uptime.n-able.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://status.n-able.com/release-notes/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trustcenter.n-able.com/
- group: auth
  title: ''
  type: Compliance
  url: https://trustcenter.n-able.com/
- group: auth
  title: ''
  type: Security
  url: https://www.n-able.com/security-and-privacy/vulnerability-disclosure-policy
- group: auth
  href: https://artifacts.apis.io/adlumininc/well-known/adlumininc-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/adlumininc-security.txt
- group: agent
  href: https://artifacts.apis.io/adlumininc/well-known/adlumininc-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/adlumininc-well-known.yml
- group: agent
  href: https://artifacts.apis.io/adlumininc/llms/adlumininc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/adlumininc-llms.txt
- group: agent
  href: https://artifacts.apis.io/adlumininc/mcp/adlumininc-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/adlumininc-mcp.yml
- group: build
  href: https://artifacts.apis.io/adlumininc/packages/adlumininc-packages.yml
  title: ''
  type: Packages
  url: packages/adlumininc-packages.yml
- group: auth
  href: https://artifacts.apis.io/adlumininc/authentication/adlumininc-authentication.yml
  title: ''
  type: Authentication
  url: authentication/adlumininc-authentication.yml
- group: design
  href: https://artifacts.apis.io/adlumininc/conventions/adlumininc-conventions.yml
  title: ''
  type: Conventions
  url: conventions/adlumininc-conventions.yml
- group: design
  href: https://artifacts.apis.io/adlumininc/conventions/adlumininc-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/adlumininc-conventions.yml
- group: design
  href: https://artifacts.apis.io/adlumininc/conformance/adlumininc-conformance.yml
  title: ''
  type: Conformance
  url: conformance/adlumininc-conformance.yml
- group: design
  href: https://artifacts.apis.io/adlumininc/errors/adlumininc-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/adlumininc-problem-types.yml
- group: design
  href: https://artifacts.apis.io/adlumininc/lifecycle/adlumininc-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/adlumininc-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/adlumininc/security/adlumininc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/adlumininc-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/adlumininc/security/adlumininc-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/adlumininc-vulnerability-disclosure.yml
- group: operate
  href: https://artifacts.apis.io/adlumininc/rate-limits/adlumininc-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/adlumininc-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/adlumininc/plans/adlumininc-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/adlumininc-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/adlumininc/changelog/adlumininc-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/adlumininc-changelog.yml
- group: design
  href: https://artifacts.apis.io/adlumininc/data-model/adlumininc-data-model.yml
  title: ''
  type: DataModel
  url: data-model/adlumininc-data-model.yml
- group: agent
  href: https://artifacts.apis.io/adlumininc/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/adlumininc/overlays/adlumininc-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/adlumininc-api-overlay.yaml
created: '2026-09-07'
description: Adlumin is an N-able company providing a cloud-native security operations platform for mid-market organizations, financial institutions, government agencies and managed service providers. One license combines XDR, 24/7 expert-led MDR, SIEM log management, in-platform SOAR response actions, UEBA, darknet exposure monitoring, honeypots, identity threat detection and response, vulnerability management and audit-ready compliance reporting. Adlumin publishes a public developer portal on N-able's developer site carrying an OpenAPI 3.0.3 description of the Adlumin XDR/MDR v1 REST API (detections, at-risk assets, endpoint and device telemetry, network health, firewall events and compliance insights) plus a downloadable Python MCP server that exposes those same endpoints to AI assistants as thirteen agent tools.
finops:
- has_sources: true
  method: derived
  name: Adlumin Finops
  primary_unit: ''
  service_category: ''
  slug: adlumininc-finops
  template: true
image: https://files.readme.io/c620a71e287577ffddb7a699ae4af380b1058444317a4e596f65ceacddea83f4-logo-light.svg
layout: provider
mcp_servers:
- description: Local (stdio) MCP server requiring an API key; 13 tools listed.
  name: Adlumin MCP Server
  slug: adlumin-api
modified: '2026-10-06'
name: Adlumin
nav: Providers
network: true
overview: 'Adlumin publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including At-Risk Assets API, Compliance API, Detections API, and 4 more. Tagged areas include Security, Cybersecurity, Managed Detection and Response, Extended Detection and Response, and SIEM.


  The Adlumin catalog on APIs.io includes 1 Spectral governance ruleset.


  Adlumin''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, changelog, authentication, and 31 more developer resources.'
plans:
- name: Adlumin Plans Pricing
  plan_count: 0
  slug: adlumininc-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 0
  name: Adlumin Rate Limits
  slug: adlumininc-rate-limits
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: Adlumin API Rules
  rule_count: 68
  severity_counts:
    error: 65
    hint: 0
    info: 1
    warn: 2
  slug: adlumininc-rules
score:
  band: developing
  composite: 51.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.34
  coverage:
    artifact_dirs: 32
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 31.8
    contract_quality: 58.0
    developer_ergonomics: 48.3
    discoverability: 71.7
    operational_transparency: 42.9
  previous_composite: 51.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/adlumininc/adlumininc-2026-10-11T092815.png
security:
- kind: authentication
  name: Adlumin Authentication
  slug: adlumininc-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Adlumin Domain Security
  slug: adlumininc-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Adlumin Vulnerability Disclosure
  slug: adlumininc-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: Adlumin Active Directory hygiene audit
  slug: adlumininc-ad-hygiene-audit
  url: https://artifacts.apis.io/adlumininc/skills/adlumininc-ad-hygiene-audit.md
- name: Adlumin endpoint coverage gap check
  slug: adlumininc-endpoint-coverage-gap
  url: https://artifacts.apis.io/adlumininc/skills/adlumininc-endpoint-coverage-gap.md
- name: Adlumin executive security briefing
  slug: adlumininc-executive-security-briefing
  url: https://artifacts.apis.io/adlumininc/skills/adlumininc-executive-security-briefing.md
- name: Adlumin daily SOC triage
  slug: adlumininc-soc-triage
  url: https://artifacts.apis.io/adlumininc/skills/adlumininc-soc-triage.md
slug: adlumininc
tags:
- Security
- Cybersecurity
- Managed Detection and Response
- Extended Detection and Response
- SIEM
- SOAR
- Threat Detection
- Endpoint Security
- Compliance
- Managed Service Providers
- MCP
- Agent-Native
website: https://www.n-able.com/products/adlumin
---
