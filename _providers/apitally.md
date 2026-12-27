---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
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
    agent_card: conformant
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 61.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Apitally Agentic Access
  operation_count: 11
  slug: apitally-agentic-access
  summary_line: 11 operations · 3 acting
api_count: 1
apis:
- baseURL: https://api.apitally.io
  baseurl_source: declared
  description: Programmatically access request logs and traffic metrics for your Apitally apps, and manage annotations on dashboard charts. Authenticated with an Api-Key header.
  name: Apitally API
  slug: apitally-api
- description: Remote MCP server that connects AI agents to Apitally to analyze API metrics, request logs and traces and manage apps and alerts. OAuth with read or read & write scopes.
  name: Apitally MCP Server
  slug: apitally-mcp-server
- description: Documentation search MCP server for the Apitally docs.
  name: Apitally Docs MCP
  slug: apitally-docs-mcp
artifact_total: 19
common:
- group: agent
  href: https://artifacts.apis.io/apitally/agentic-access/apitally-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/apitally-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/apitally/rate-limits/apitally-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/apitally-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/apitally/plans/apitally-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/apitally-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/apitally/rules/apitally-rules.yml
  title: ''
  type: Spectral
  url: rules/apitally-rules.yml
- group: design
  href: https://artifacts.apis.io/apitally/json-ld/apitally-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/apitally-context.jsonld
- group: design
  href: https://artifacts.apis.io/apitally/vocabulary/apitally-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/apitally-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/apitally/data-model/apitally-data-model.yml
  title: ''
  type: DataModel
  url: data-model/apitally-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://apitally.io/security
- group: design
  href: https://artifacts.apis.io/apitally/errors/apitally-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/apitally-problem-types.yml
- group: design
  href: https://artifacts.apis.io/apitally/conformance/apitally-conformance.yml
  title: ''
  type: Conformance
  url: conformance/apitally-conformance.yml
- group: build
  href: https://artifacts.apis.io/apitally/mcp/apitally-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/apitally-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/apitally/well-known/apitally-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/apitally-security.txt
- group: build
  href: https://artifacts.apis.io/apitally/integrations/apitally-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/apitally-integration-edges.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.apitally.io
- group: auth
  title: ''
  type: Security
  url: https://apitally.io/security
- group: auth
  href: https://artifacts.apis.io/apitally/authentication/apitally-authentication.yml
  title: ''
  type: Authentication
  url: authentication/apitally-authentication.yml
- group: auth
  href: https://artifacts.apis.io/apitally/security/apitally-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/apitally-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/apitally/security/apitally-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/apitally-vulnerability-disclosure.yml
- group: build
  href: https://artifacts.apis.io/apitally/cli/apitally-cli.yml
  title: ''
  type: CLI
  url: cli/apitally-cli.yml
- group: agent
  href: https://artifacts.apis.io/apitally/llms/apitally-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/apitally-llms.txt
- group: other
  href: https://artifacts.apis.io/apitally/a2a/apitally-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/apitally-a2a.yml
- group: agent
  href: https://artifacts.apis.io/apitally/mcp/apitally-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/apitally-mcp.yml
- group: agent
  href: https://artifacts.apis.io/apitally/well-known/apitally-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/apitally-well-known.yml
- group: other
  href: https://artifacts.apis.io/apitally/hosts/apitally-hosts.yml
  title: ''
  type: Hosts
  url: hosts/apitally-hosts.yml
- group: other
  href: https://artifacts.apis.io/apitally/vendors/apitally-vendors.yml
  title: ''
  type: Vendors
  url: vendors/apitally-vendors.yml
- group: build
  href: https://artifacts.apis.io/apitally/packages/apitally-packages.yml
  title: ''
  type: SDKs
  url: packages/apitally-packages.yml
- group: build
  href: https://artifacts.apis.io/apitally/packages/apitally-packages.yml
  title: ''
  type: Packages
  url: packages/apitally-packages.yml
- group: auth
  href: https://artifacts.apis.io/apitally/security/apitally-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apitally-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://apitally.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.apitally.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.apitally.io/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.apitally.io/introduction
- group: commercial
  title: ''
  type: TermsOfService
  url: https://apitally.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://apitally.io/privacy
- group: operate
  title: ''
  type: Support
  url: https://docs.apitally.io/support
- group: company
  title: ''
  type: Blog
  url: https://apitally.io/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/apitally
- group: commercial
  href: https://artifacts.apis.io/apitally/terms/apitally-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/apitally-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/apitally/privacy/apitally-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/apitally-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/apitally/eligibility/apitally-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/apitally-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/apitally/data-license/apitally-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/apitally-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/apitally/cli
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.apitally.io/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.apitally.io/.well-known/skills/index.json
- group: commercial
  title: ''
  type: Pricing
  url: https://apitally.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.apitally.io/?signup
created: '2026-10-20'
description: Apitally is a simple API analytics and monitoring tool built on OpenTelemetry. It provides API metrics, request logs, traces and alerts for Python, JavaScript, Go and .NET frameworks. It also has an MCP server and a CLI for AI agents.
image: https://apitally.io/opengraph-image.png?opengraph-image.16t1c5fun8n6k.png
json_schemas:
- name: AnnotationItem
  property_count: 6
  slug: apitally-annotation-item
- name: CreateAnnotationParams
  property_count: 4
  slug: apitally-create-annotation-params
- name: GetRequestDetailsResponse
  property_count: 22
  slug: apitally-get-request-details-response
- name: GetRequestLogsResponse
  property_count: 3
  slug: apitally-get-request-logs-response
- name: ListAnnotationsResponse
  property_count: 3
  slug: apitally-list-annotations-response
- name: UpdateAnnotationParams
  property_count: 4
  slug: apitally-update-annotation-params
jsonld:
- class_count: 23
  name: Apitally Context
  property_count: 62
  slug: apitally-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.apitally.io requiring OAuth.
  name: Apitally MCP servers
  slug: apitally-mcp-servers
modified: '2026-12-16'
name: Apitally
nav: Providers
network: true
overview: 'Apitally publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs. Tagged areas include Company, API Monitoring, Analytics, SDK, and Observability.


  The Apitally catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Apitally''s developer surface includes authentication, CLI, documentation, API reference, getting-started guide, support, engineering blog, and 39 more developer resources.'
plans:
- name: Apitally Plans Pricing
  plan_count: 3
  slug: apitally-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 1
  name: Apitally Rate Limits
  slug: apitally-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Apitally API Rules
  rule_count: 52
  severity_counts:
    error: 49
    hint: 0
    info: 2
    warn: 1
  slug: apitally-rules
score:
  band: exemplar
  composite: 71.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 15.1
      score: 35.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 68.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 71.26
  coverage:
    artifact_dirs: 31
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 87.2
    contract_governance: 22.0
    contract_quality: 81.2
    developer_ergonomics: 69.1
    discoverability: 85.0
    operational_transparency: 47.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 71.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/apitally/apitally-2026-11-03T121008.png
security:
- kind: authentication
  name: Apitally Authentication
  slug: apitally-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Apitally Domain Security
  slug: apitally-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Apitally Vulnerability Disclosure
  slug: apitally-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Apitally Trust Center
  slug: apitally-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: apitally
tags:
- Company
- API Monitoring
- Analytics
- SDK
- Observability
website: https://apitally.io/
---
