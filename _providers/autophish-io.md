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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: verified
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 70.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 68
  human_in_the_loop: 1
  name: AutoPhish Agentic Access
  operation_count: 125
  slug: autophish-io-agentic-access
  summary_line: 125 operations · 68 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: 'Remote Model Context Protocol server that lets MCP-compatible AI assistants draft and schedule phishing simulations, maintain target lists, pull reports and check sender domains through the public v1 '
  name: AutoPhish MCP Server
  slug: autophish-mcp-server
- baseURL: https://autophish.io
  baseurl_source: declared
  description: Configure, launch, pause and review the company's Autopilot, which plans, writes and sends recurring phishing simulations.
  name: AutoPhish Autopilot API
  slug: autophish-io-autopilot-api
- baseURL: https://autophish.io
  baseurl_source: declared
  description: Create, update, execute, schedule, pause, clone, and inspect phishing campaigns.
  name: AutoPhish Campaigns API
  slug: autophish-io-campaigns-api
- baseURL: https://autophish.io
  baseurl_source: declared
  description: User-scoped company portfolio operations for reseller API keys.
  name: AutoPhish Companies API
  slug: autophish-io-companies-api
- baseURL: https://autophish.io
  baseurl_source: declared
  description: Company identity, domain verification, and other tenant-level administration for the API key's company.
  name: AutoPhish Company API
  slug: autophish-io-company-api
- baseURL: https://autophish.io
  baseurl_source: declared
  description: Submit complete snapshots from the on-premises Active Directory sync tool.
  name: AutoPhish Directory Sync API
  slug: autophish-io-directorysync-api
- baseURL: https://autophish.io
  baseurl_source: declared
  description: Monitor company domains, inspect findings, and trigger email sender authentication checks.
  name: AutoPhish Domains API
  slug: autophish-io-domains-api
- baseURL: https://autophish.io
  baseurl_source: declared
  description: Licensed standalone email authoring for external sending and tracking.
  name: AutoPhish Editor API
  slug: autophish-io-editor-api
- baseURL: https://autophish.io
  baseurl_source: declared
  description: Results for individual campaign runs, including delivery and interaction counts.
  name: AutoPhish Executions API
  slug: autophish-io-executions-api
- baseURL: https://autophish.io
  baseurl_source: declared
  description: Spec publishing and documentation endpoints.
  name: AutoPhish Meta API
  slug: autophish-io-meta-api
- baseURL: https://autophish.io
  baseurl_source: declared
  description: Review phishing reports submitted by users or linked to campaign activity.
  name: AutoPhish Phishing API
  slug: autophish-io-phishing-api
- baseURL: https://autophish.io
  baseurl_source: declared
  description: Aggregated analytics for campaigns, targets, and overall phishing outcomes.
  name: AutoPhish Reports API
  slug: autophish-io-reports-api
- baseURL: https://autophish.io
  baseurl_source: declared
  description: Review security scan results collected for the company.
  name: AutoPhish Security Scans API
  slug: autophish-io-securityscans-api
- baseURL: https://autophish.io
  baseurl_source: declared
  description: Build and maintain target lists and the people inside them.
  name: AutoPhish Target Lists API
  slug: autophish-io-targetlists-api
- baseURL: https://autophish.io
  baseurl_source: declared
  description: Team membership and invitation workflows for the API key's company.
  name: AutoPhish Team API
  slug: autophish-io-team-api
- baseURL: https://autophish.io
  baseurl_source: declared
  description: Audit log entries for the company (read-only).
  name: AutoPhish Audit Log API
  slug: autophish-io-audit-log-api
artifact_total: 36
common:
- group: build
  href: https://artifacts.apis.io/autophish-io/integrations/autophish-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/autophish-io-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/autophish-io/agentic-access/autophish-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/autophish-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/autophish-io/rate-limits/autophish-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/autophish-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/autophish-io/plans/autophish-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/autophish-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/autophish-io/rules/autophish-io-rules.yml
  title: ''
  type: Spectral
  url: rules/autophish-io-rules.yml
- group: design
  href: https://artifacts.apis.io/autophish-io/json-ld/autophish-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/autophish-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/autophish-io/vocabulary/autophish-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/autophish-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/autophish-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/autophish-io/data-model/autophish-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/autophish-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/autophish-io/conventions/autophish-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/autophish-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/autophish-io/conventions/autophish-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/autophish-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/autophish-io/scopes/autophish-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/autophish-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/autophish-io/lifecycle/autophish-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/autophish-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/autophish-io/errors/autophish-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/autophish-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/autophish-io/conformance/autophish-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/autophish-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/autophish-io/llms/autophish-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/autophish-io-llms.txt
- group: build
  href: https://artifacts.apis.io/autophish-io/mcp/autophish-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/autophish-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/autophish-io/mcp/autophish-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/autophish-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/autophish-io/well-known/autophish-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/autophish-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/autophish-io/hosts/autophish-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/autophish-io-hosts.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.autophish.io/en/
- group: other
  title: ''
  type: Leadership
  url: https://autophish.io/team
- group: auth
  href: https://artifacts.apis.io/autophish-io/authentication/autophish-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/autophish-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/autophish-io/security/autophish-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/autophish-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://autophish.io/
- group: docs
  title: ''
  type: Documentation
  url: https://autophish.io/docs/api
- group: docs
  title: ''
  type: APIReference
  url: https://autophish.io/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://help.autophish.io/en/article/getting-started-how-to-set-up-autophish-for-your-company-1v8opnf/
- group: operate
  title: ''
  type: Support
  url: https://help.autophish.io/
- group: company
  title: ''
  type: Blog
  url: https://autophish.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://autophish.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://autophish.io/register
- group: start
  title: ''
  type: Login
  url: https://autophish.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://autophish.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://autophish.io/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://autophish.io/privacy/dpa
- group: other
  title: ''
  type: DataResidency
  url: https://autophish.io/integrations
created: '2026-12-24'
description: AutoPhish is an automated phishing simulation and security awareness training platform operated by QANDRYX Security GmbH in Vienna, Austria. Organizations and MSPs run email phishing, SMS smishing and QR quishing simulations with AI-generated content, track employee responses, monitor sender authentication and run security scans. It publishes a public REST API described by an OpenAPI document and a remote MCP server for AI assistants, both authorized with scoped API keys or OAuth.
image: https://autophish.io/images/autophish-landingpage.png
json_schemas:
- name: CampaignCreateDraftRequest
  property_count: 40
  slug: autophish-io-campaign-create-draft-request
- name: CampaignPatchDraftRequest
  property_count: 41
  slug: autophish-io-campaign-patch-draft-request
- name: Campaign
  property_count: 50
  slug: autophish-io-campaign
- name: ReportSummary
  property_count: 14
  slug: autophish-io-report-summary
- name: SecurityScanPlanEstimate
  property_count: 24
  slug: autophish-io-security-scan-plan-estimate
- name: SecurityScanSummary
  property_count: 45
  slug: autophish-io-security-scan-summary
jsonld:
- class_count: 120
  name: Autophish Io Context
  property_count: 534
  slug: autophish-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at autophish.io requiring OAuth; 23 tools listed.
  name: AutoPhish MCP Server
  slug: autophish-mcp-server
modified: '2026-12-24'
name: AutoPhish
nav: Providers
network: true
overview: 'AutoPhish publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Autopilot API, Campaigns API, Companies API, and 13 more. Tagged areas include Company, Security Awareness, Phishing Simulation, Cybersecurity, and Training.


  The AutoPhish catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  AutoPhish''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 30 more developer resources.'
plans:
- name: AutoPhish Plans Pricing
  plan_count: 4
  slug: autophish-io-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 22
  name: AutoPhish Rate Limits
  slug: autophish-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: AutoPhish API Rules
  rule_count: 60
  severity_counts:
    error: 39
    hint: 0
    info: 2
    warn: 19
  slug: autophish-io-rules
scopes:
- name: AutoPhish Scopes
  scope_count: 20
  slug: autophish-io-scopes
  summary_line: 20 scopes
score:
  band: strong
  composite: 63.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.54
      facet: regulatory
      mean: 15.1
      score: 38.7
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 56.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.08
  coverage:
    artifact_dirs: 25
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 76.1
    developer_ergonomics: 48.3
    discoverability: 76.7
    operational_transparency: 42.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 15
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 38.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 33.3
security:
- kind: authentication
  name: AutoPhish Authentication
  slug: autophish-io-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: AutoPhish Domain Security
  slug: autophish-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: AutoPhish Vulnerability Disclosure
  slug: autophish-io-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 4
skills:
- name: autophish-io-awareness-report
  slug: autophish-io-awareness-report
  url: https://artifacts.apis.io/autophish-io/skills/autophish-io-awareness-report.md
- name: autophish-io-draft-and-launch-campaign
  slug: autophish-io-draft-and-launch-campaign
  url: https://artifacts.apis.io/autophish-io/skills/autophish-io-draft-and-launch-campaign.md
- name: autophish-io-maintain-target-list
  slug: autophish-io-maintain-target-list
  url: https://artifacts.apis.io/autophish-io/skills/autophish-io-maintain-target-list.md
- name: autophish-io-sender-domain-check
  slug: autophish-io-sender-domain-check
  url: https://artifacts.apis.io/autophish-io/skills/autophish-io-sender-domain-check.md
slug: autophish-io
tags:
- Company
- Security Awareness
- Phishing Simulation
- Cybersecurity
- Training
- MCP
- Email Security
website: https://autophish.io/
---
