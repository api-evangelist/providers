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
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://api.complyedge.io
  baseurl_source: declared
  description: 'Hosted compliance-check API: POST each AI prompt or answer to /v1/check with a jurisdiction and get allow or block with the rule and article cited; read and export the tamper-evident audit log, verify'
  name: ComplyEdge API
  slug: complyedge-api
- description: Hosted streamable-HTTP MCP server (also published as the @complyedge/mcp npx package) exposing the offline TrustLint rule corpus as read-only tools that check text against EU AI Act Article 5 and Arti
  name: ComplyEdge TrustLint MCP Server
  slug: complyedge-trustlint-mcp
artifact_total: 17
common:
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.complyedge.io/
- group: operate
  href: https://artifacts.apis.io/complyedge-io/rate-limits/complyedge-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/complyedge-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/complyedge-io/plans/complyedge-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/complyedge-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/complyedge-io/rules/complyedge-io-rules.yml
  title: ''
  type: Spectral
  url: rules/complyedge-io-rules.yml
- group: design
  href: https://artifacts.apis.io/complyedge-io/json-ld/complyedge-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/complyedge-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/complyedge-io/vocabulary/complyedge-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/complyedge-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/complyedge-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/complyedge-io/data-model/complyedge-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/complyedge-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/complyedge-io/cli/complyedge-io-cli.yml
  title: ''
  type: CLI
  url: cli/complyedge-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/complyedge-io/changelog/complyedge-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/complyedge-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/complyedge-io/conventions/complyedge-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/complyedge-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/complyedge-io/conventions/complyedge-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/complyedge-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/complyedge-io/sandbox/complyedge-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/complyedge-io-sandbox.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/ComplyEdge/complyedge/blob/HEAD/SECURITY.md
- group: auth
  href: https://artifacts.apis.io/complyedge-io/security/complyedge-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/complyedge-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/complyedge-io/authentication/complyedge-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/complyedge-io-authentication.yml
- group: operate
  href: https://artifacts.apis.io/complyedge-io/lifecycle/complyedge-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/complyedge-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/complyedge-io/lifecycle/complyedge-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/complyedge-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/complyedge-io/errors/complyedge-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/complyedge-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/complyedge-io/conformance/complyedge-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/complyedge-io-conformance.yml
- group: build
  href: https://artifacts.apis.io/complyedge-io/mcp/complyedge-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/complyedge-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/complyedge-io/mcp/complyedge-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/complyedge-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/complyedge-io/hosts/complyedge-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/complyedge-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/complyedge-io/integrations/complyedge-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/complyedge-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/complyedge-io/vendors/complyedge-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/complyedge-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/complyedge-io/packages/complyedge-io-packages.yml
  title: ''
  type: SDKs
  url: packages/complyedge-io-packages.yml
- group: build
  href: https://artifacts.apis.io/complyedge-io/packages/complyedge-io-packages.yml
  title: ''
  type: Packages
  url: packages/complyedge-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/complyedge-io/security/complyedge-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/complyedge-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://complyedge.io/
- group: docs
  title: ''
  type: Documentation
  url: https://complyedge.io/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://complyedge.io/docs/api-reference.html
- group: start
  title: ''
  type: GettingStarted
  url: https://complyedge.io/docs/quick-start.html
- group: company
  title: ''
  type: Blog
  url: https://complyedge.io/blog/index.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ComplyEdge
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/ComplyEdge/complyedge
- group: commercial
  title: ''
  type: Pricing
  url: https://complyedge.io/#enterprise
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.complyedge.io/?intent=get-started
- group: start
  title: ''
  type: Login
  url: https://dashboard.complyedge.io/?intent=sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://complyedge.io/legal/terms-of-service.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://complyedge.io/legal/privacy-policy.html
- group: other
  title: ''
  type: Subprocessors
  url: https://complyedge.io/legal/data-processing-agreement.html
- group: operate
  title: ''
  type: IncidentNotification
  url: https://complyedge.io/legal/data-processing-agreement.html
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://complyedge.io/legal/privacy-policy.html
- group: other
  title: ''
  type: DataResidency
  url: https://complyedge.io/legal/privacy-policy.html
created: '2026-12-24'
description: ComplyEdge (by InTheValley LLC) checks the prompts and answers an AI application sends it against rules written from AI laws - the EU AI Act (Article 5 prohibited practices, Article 50 transparency, GPAI obligations), US companion chatbot laws such as California SB 243, plus prompt-injection rules - answers allow or block with the article cited, and logs each decision as a hash-chained audit record (never the text) that can be exported and verified for an auditor. It ships a hosted REST API in EU (Frankfurt) and US (Oregon) regions, Python and TypeScript SDKs, a CLI, the offline TrustLint linter, and a hosted plus npx MCP server (TrustLint).
image: https://complyedge.io/og-image.png
json_schemas:
- name: GetV1AuditEventsResponse
  property_count: 4
  slug: complyedge-io-get-v1-audit-events-response
- name: GetV1MetricsResponse
  property_count: 23
  slug: complyedge-io-get-v1-metrics-response
- name: GetV1PublicTrustSlugResponse
  property_count: 15
  slug: complyedge-io-get-v1-public-trust-slug-response
- name: PostV1CheckRequest
  property_count: 10
  slug: complyedge-io-post-v1-check-request
- name: PostV1CheckResponse
  property_count: 17
  slug: complyedge-io-post-v1-check-response
- name: PostV1SandboxCheckResponse
  property_count: 14
  slug: complyedge-io-post-v1-sandbox-check-response
jsonld:
- class_count: 51
  name: Complyedge Io Context
  property_count: 179
  slug: complyedge-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.complyedge.io over streamable HTTP; 4 tools listed.
  name: ComplyEdge TrustLint MCP server
  slug: complyedge
modified: '2026-12-24'
name: ComplyEdge
nav: Providers
network: true
overview: 'ComplyEdge is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Compliance, EU AI Act, AI Governance, and Audit Logging.


  The ComplyEdge catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ComplyEdge''s developer surface includes CLI, changelog, sandbox, authentication, documentation, API reference, getting-started guide, and 37 more developer resources.'
plans:
- name: ComplyEdge Plans Pricing
  plan_count: 3
  slug: complyedge-io-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 4
  name: ComplyEdge Rate Limits
  slug: complyedge-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: ComplyEdge API Rules
  rule_count: 46
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 3
  slug: complyedge-io-rules
score:
  band: strong
  composite: 58.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.13
      facet: regulatory
      mean: 15.1
      score: 49.3
      weight: 0.15
    base: 53.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.7
  coverage:
    artifact_dirs: 26
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 30.8
    developer_ergonomics: 72.1
    discoverability: 68.3
    operational_transparency: 64.3
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 49.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: ComplyEdge Authentication
  slug: complyedge-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: ComplyEdge Domain Security
  slug: complyedge-io-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: ComplyEdge Vulnerability Disclosure
  slug: complyedge-io-vulnerability-disclosure
  summary_line: contact published
skill_count: 1
skills:
- name: complyedge-eu-ai-act-check-and-cite
  slug: complyedge-io-eu-ai-act-check-and-cite
  url: https://artifacts.apis.io/complyedge-io/skills/complyedge-io-eu-ai-act-check-and-cite.md
slug: complyedge-io
tags:
- Company
- AI Compliance
- EU AI Act
- AI Governance
- Audit Logging
- Prompt Injection
- Guardrails
- MCP
- RegTech
website: https://complyedge.io/
---
