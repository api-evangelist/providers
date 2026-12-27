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
  - scopes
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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://api.getstructured.ai
  baseurl_source: declared
  description: 'REST API that runs Structured AI''s Compare Versions drawing comparison from your own scripts and systems. You request staged upload URLs for two PDF revisions, start a comparison job from the uploads '
  name: Structured AI Compare Versions API
  slug: compare-versions-api
- description: Remote MCP server (Streamable HTTP) that lets AI assistants such as Claude, Claude Code and ChatGPT look things up in Structured AI as the signed-in user, ask the Structured agent questions about proj
  name: Structured AI MCP Server
  slug: mcp-server
artifact_total: 15
common:
- group: operate
  href: https://artifacts.apis.io/structured-ai/rate-limits/structured-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/structured-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/structured-ai/plans/structured-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/structured-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/structured-ai/rules/structured-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/structured-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/structured-ai/json-ld/structured-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/structured-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/structured-ai/vocabulary/structured-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/structured-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/structured-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/structured-ai/data-model/structured-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/structured-ai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/structured-ai/changelog/structured-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/structured-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/structured-ai/conventions/structured-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/structured-ai-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://getstructured.ai/security/
- group: auth
  href: https://artifacts.apis.io/structured-ai/authentication/structured-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/structured-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/structured-ai/scopes/structured-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/structured-ai-scopes.yml
- group: design
  href: https://artifacts.apis.io/structured-ai/lifecycle/structured-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/structured-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/structured-ai/errors/structured-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/structured-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/structured-ai/conformance/structured-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/structured-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/structured-ai/overlays/structured-ai-openapi-generated-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/structured-ai-openapi-generated-overlay.yaml
- group: build
  href: https://artifacts.apis.io/structured-ai/mcp/structured-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/structured-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/structured-ai/mcp/structured-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/structured-ai-mcp.yml
- group: auth
  href: https://artifacts.apis.io/structured-ai/well-known/structured-ai-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/structured-ai-www-security.txt
- group: auth
  href: https://artifacts.apis.io/structured-ai/well-known/structured-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/structured-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/structured-ai/well-known/structured-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/structured-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/structured-ai/hosts/structured-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/structured-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/structured-ai/integrations/structured-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/structured-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/structured-ai/vendors/structured-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/structured-ai-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://getstructured.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.getstructured.ai/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.getstructured.ai/getting-started/quickstart
- group: operate
  title: ''
  type: Support
  url: https://docs.getstructured.ai/account/getting-help
- group: company
  title: ''
  type: Blog
  url: https://getstructured.ai/blog/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.getstructured.ai/changelog
- group: build
  title: ''
  type: Integrations
  url: https://getstructured.ai/integrations/
- group: start
  title: ''
  type: Login
  url: https://app.getstructured.ai/
- group: operate
  title: ''
  type: Contact
  url: https://getstructured.ai/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getstructured.ai/legal/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getstructured.ai/legal/privacy-policy/
- group: auth
  title: ''
  type: Security
  url: https://getstructured.ai/security/
- group: auth
  href: https://artifacts.apis.io/structured-ai/security/structured-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/structured-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/structured-ai/security/structured-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/structured-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/structured-ai/security/structured-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/structured-ai-domain-security.yml
- group: other
  title: ''
  type: Subprocessors
  url: https://getstructured.ai/legal/subprocessors/
- group: other
  title: ''
  type: DataResidency
  url: https://getstructured.ai/legal/privacy-policy/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://getstructured.ai/legal/privacy-policy/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://dashboard.getstructured.ai/api/mcp
  - status: 200
    url: https://www.getstructured.ai/
  reason: partner-login
  state: gated
created: '2026-12-23'
description: Structured AI (Structured Software, Inc.) builds AI agents for construction QA/QC that review architectural, structural, MEP and civil drawing sets, specifications and BIM models, citing every finding to the sheet it came from. Its platform runs checks, checklists, code reviews and version comparisons, connects to Revit, AutoCAD, Autodesk Construction Cloud, Procore, Bluebeam, Egnyte and Microsoft 365, exposes a remote OAuth MCP server for AI assistants such as Claude and ChatGPT, and offers a per-organization Compare Versions REST API keyed by X-API-Key. Backed by Y Combinator.
image: https://getstructured.ai/apple-touch-icon.png
json_schemas:
- name: GetApiV1CompareVersionsJobIdResponse
  property_count: 5
  slug: structured-ai-get-api-v1-compare-versions-job-id-response
- name: PostApiV1UploadsStagedUrlRequest
  property_count: 3
  slug: structured-ai-post-api-v1-uploads-staged-url-request
jsonld:
- class_count: 2
  name: Structured Ai Context
  property_count: 8
  slug: structured-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.getstructured.ai over streamable HTTP requiring OAuth; 28 tools listed.
  name: Structured AI MCP Server
  slug: structured-ai-mcp-server
modified: '2026-12-24'
name: Structured AI
nav: Providers
network: true
overview: 'Structured AI is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including Compare Versions API, and 1 more. Tagged areas include Company, Construction, Architecture, Engineering, and QA/QC.


  The Structured AI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Structured AI''s developer surface includes changelog, authentication, documentation, getting-started guide, support, engineering blog, and 36 more developer resources.'
plans:
- name: Structured AI Plans Pricing
  plan_count: 6
  slug: structured-ai-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 3
  name: Structured AI Rate Limits
  slug: structured-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Structured AI API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: structured-ai-rules
scopes:
- name: Structured AI Scopes
  scope_count: 5
  slug: structured-ai-scopes
  summary_line: 5 scopes
score:
  band: developing
  composite: 50.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.7
      facet: regulatory
      mean: 15.1
      score: 53.1
      weight: 0.15
    base: 44.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.42
  coverage:
    artifact_dirs: 26
    catalog_earned: 80.8
    catalog_earned_first_party: 24.0
    catalog_gap: 34.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 66.0
    contract_governance: 22.0
    contract_quality: 23.9
    developer_ergonomics: 41.3
    discoverability: 78.3
    operational_transparency: 52.4
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 53.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Structured AI Authentication
  slug: structured-ai-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Structured AI Domain Security
  slug: structured-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Structured AI Vulnerability Disclosure
  slug: structured-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Structured AI Trust Center
  slug: structured-ai-trust-center
  summary_line: SOC 2, GDPR
skill_count: 1
skills:
- name: compare-drawing-revisions
  slug: structured-ai-compare-drawing-revisions
  url: https://artifacts.apis.io/structured-ai/skills/structured-ai-compare-drawing-revisions.md
slug: structured-ai
tags:
- Company
- Construction
- Architecture
- Engineering
- QA/QC
- Drawing Review
- BIM
- Artificial Intelligence
- MCP
website: https://getstructured.ai/
---
