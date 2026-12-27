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
  - sandbox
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
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 56.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 39
  human_in_the_loop: 4
  name: MatchAudit Agentic Access
  operation_count: 83
  slug: matchaudit-io-agentic-access
  summary_line: 83 operations · 39 acting · 4 human-in-the-loop
api_count: 2
apis:
- description: Remote Streamable HTTP MCP server exposing sanctions screening to AI agents with tools to screen one party or a batch, read list status and the change feed, explain a match and retrieve a screening. A
  name: MatchAudit Sanctions MCP Server
  slug: sanctions-mcp-server
- baseURL: https://your-domain.com
  baseurl_source: declared
  description: The Admin API from MatchAudit, for admin.
  name: MatchAudit Admin API
  slug: matchaudit-io-admin-api
- baseURL: https://your-domain.com
  baseurl_source: declared
  description: The Analytics API from MatchAudit, for analytics.
  name: MatchAudit Analytics API
  slug: matchaudit-io-analytics-api
- baseURL: https://your-domain.com
  baseurl_source: declared
  description: The Audit API from MatchAudit, for audit.
  name: MatchAudit Audit API
  slug: matchaudit-io-audit-api
- baseURL: https://your-domain.com
  baseurl_source: declared
  description: The Cases API from MatchAudit, for cases.
  name: MatchAudit Cases API
  slug: matchaudit-io-cases-api
- baseURL: https://your-domain.com
  baseurl_source: declared
  description: The Core API from MatchAudit, for core.
  name: MatchAudit Core API
  slug: matchaudit-io-core-api
- baseURL: https://your-domain.com
  baseurl_source: declared
  description: The Cross-Border Risk API from MatchAudit, for cross-border risk.
  name: MatchAudit Cross-Border Risk API
  slug: matchaudit-io-cross-border-risk-api
- baseURL: https://your-domain.com
  baseurl_source: declared
  description: The Directory API from MatchAudit, for directory.
  name: MatchAudit Directory API
  slug: matchaudit-io-directory-api
- baseURL: https://your-domain.com
  baseurl_source: declared
  description: The Export API from MatchAudit, for export.
  name: MatchAudit Export API
  slug: matchaudit-io-export-api
- baseURL: https://your-domain.com
  baseurl_source: declared
  description: The Integrations API from MatchAudit, for integrations.
  name: MatchAudit Integrations API
  slug: matchaudit-io-integrations-api
- baseURL: https://your-domain.com
  baseurl_source: declared
  description: The Ownership API from MatchAudit, for ownership.
  name: MatchAudit Ownership API
  slug: matchaudit-io-ownership-api
- baseURL: https://your-domain.com
  baseurl_source: declared
  description: The Rescreen API from MatchAudit, for rescreen.
  name: MatchAudit Rescreen API
  slug: matchaudit-io-rescreen-api
- baseURL: https://your-domain.com
  baseurl_source: declared
  description: The Sanctions API API from MatchAudit, for sanctions api.
  name: MatchAudit Sanctions API
  slug: matchaudit-io-sanctions-api-api
- baseURL: https://your-domain.com
  baseurl_source: declared
  description: The Screening API from MatchAudit, for screening.
  name: MatchAudit Screening API
  slug: matchaudit-io-screening-api
- baseURL: https://your-domain.com
  baseurl_source: declared
  description: The Teams API from MatchAudit, for teams.
  name: MatchAudit Teams API
  slug: matchaudit-io-teams-api
- baseURL: https://your-domain.com
  baseurl_source: declared
  description: The Usage & Billing API from MatchAudit, for usage & billing.
  name: MatchAudit Usage & Billing API
  slug: matchaudit-io-usage-billing-api
- baseURL: https://your-domain.com
  baseurl_source: declared
  description: The Webhooks API from MatchAudit, for webhooks.
  name: MatchAudit Webhooks API
  slug: matchaudit-io-webhooks-api
artifact_total: 40
asyncapis:
- description: ''
  name: Matchaudit Io Webhooks
  slug: matchaudit-io-webhooks
common:
- group: design
  href: https://artifacts.apis.io/matchaudit-io/asyncapi/matchaudit-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/matchaudit-io-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/matchaudit-io/agentic-access/matchaudit-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/matchaudit-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/matchaudit-io/rate-limits/matchaudit-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/matchaudit-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/matchaudit-io/plans/matchaudit-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/matchaudit-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/matchaudit-io/rules/matchaudit-io-rules.yml
  title: ''
  type: Spectral
  url: rules/matchaudit-io-rules.yml
- group: design
  href: https://artifacts.apis.io/matchaudit-io/json-ld/matchaudit-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/matchaudit-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/matchaudit-io/vocabulary/matchaudit-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/matchaudit-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/matchaudit-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/matchaudit-io/data-model/matchaudit-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/matchaudit-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/matchaudit-io/changelog/matchaudit-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/matchaudit-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/matchaudit-io/conventions/matchaudit-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/matchaudit-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/matchaudit-io/conventions/matchaudit-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/matchaudit-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/matchaudit-io/sandbox/matchaudit-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/matchaudit-io-sandbox.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://matchaudit.io/docs/changelog
- group: design
  href: https://artifacts.apis.io/matchaudit-io/lifecycle/matchaudit-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/matchaudit-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/matchaudit-io/errors/matchaudit-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/matchaudit-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/matchaudit-io/conformance/matchaudit-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/matchaudit-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/matchaudit-io/overlays/matchaudit-io-sanctions-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/matchaudit-io-sanctions-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/matchaudit-io/llms/matchaudit-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/matchaudit-io-llms.txt
- group: build
  href: https://artifacts.apis.io/matchaudit-io/mcp/matchaudit-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/matchaudit-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/matchaudit-io/mcp/matchaudit-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/matchaudit-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/matchaudit-io/well-known/matchaudit-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/matchaudit-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/matchaudit-io/hosts/matchaudit-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/matchaudit-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/matchaudit-io/integrations/matchaudit-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/matchaudit-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/matchaudit-io/vendors/matchaudit-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/matchaudit-io-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://matchaudit.io/security
- group: start
  title: ''
  type: Sandbox
  url: https://matchaudit.io/sandbox
- group: operate
  title: ''
  type: ChangeLog
  url: https://matchaudit.io/docs/changelog
- group: auth
  href: https://artifacts.apis.io/matchaudit-io/authentication/matchaudit-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/matchaudit-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/matchaudit-io/security/matchaudit-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/matchaudit-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/matchaudit-io/security/matchaudit-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/matchaudit-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://matchaudit.io/
- group: docs
  title: ''
  type: Documentation
  url: https://matchaudit.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://matchaudit.io/docs/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://matchaudit.io/docs/quickstart
- group: company
  title: ''
  type: Blog
  url: https://matchaudit.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://matchaudit.io/pricing
- group: commercial
  title: ''
  type: Pricing
  url: https://matchaudit.io/sanctions/api
- group: start
  title: ''
  type: Login
  url: https://matchaudit.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://matchaudit.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://matchaudit.io/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/110415898/
- group: other
  title: ''
  type: Subprocessors
  url: https://matchaudit.io/subprocessors
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://matchaudit.io/privacy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://matchaudit.io/dpa
- group: other
  title: ''
  type: DataResidency
  url: https://matchaudit.io/subprocessors
created: '2026-12-25'
description: MatchAudit (MatchAudit UG (haftungsbeschränkt), Brechen, Germany) builds screening evidence and decision-support software for payments, fintech and other regulated teams. Its standalone Sanctions API screens company and person names against EU, UN, UK, US and further official sanctions and restricted-party lists, returning possible matches for human review with per-list availability, a list change feed for re-screening and an Ed25519-signed screening receipt; the same screening is exposed to AI agents through a remote Streamable HTTP MCP server at matchaudit.io/mcp. A separate organization-bound Workspace API covers screening, cases, directory entities, rescreen jobs, audit, exports, webhooks and Salesforce / SAP GTS integrations, alongside a Customer Assurance workspace for supplier security questionnaires and a Shopify app.
image: https://matchaudit.io/images/marketing/vendor-onboarding-ai-v2.png
json_schemas:
- name: AdverseMediaStatusResponse
  property_count: 7
  slug: matchaudit-io-adverse-media-status-response
- name: SalesforceScreenRequest
  property_count: 54
  slug: matchaudit-io-salesforce-screen-request
- name: SalesforceScreenResponse
  property_count: 4
  slug: matchaudit-io-salesforce-screen-response
- name: SanctionsCatalogueEntry
  property_count: 13
  slug: matchaudit-io-sanctions-catalogue-entry
- name: SanctionsKeySettings
  property_count: 3
  slug: matchaudit-io-sanctions-key-settings
- name: SanctionsListChangesResponse
  property_count: 6
  slug: matchaudit-io-sanctions-list-changes-response
- name: SanctionsScreenRequest
  property_count: 7
  slug: matchaudit-io-sanctions-screen-request
- name: SanctionsScreenResponse
  property_count: 4
  slug: matchaudit-io-sanctions-screen-response
- name: SanctionsUsageResponse
  property_count: 10
  slug: matchaudit-io-sanctions-usage-response
jsonld:
- class_count: 44
  name: Matchaudit Io Context
  property_count: 248
  slug: matchaudit-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at matchaudit.io requiring an API key; 5 tools listed.
  name: MatchAudit Sanctions MCP Server
  slug: matchaudit-sanctions-mcp-server
modified: '2026-12-25'
name: MatchAudit
nav: Providers
network: true
overview: 'MatchAudit publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Admin API, Analytics API, Audit API, and 14 more. Tagged areas include Company, Sanctions Screening, Compliance, KYC, and Restricted Party Screening.


  The MatchAudit catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  MatchAudit''s developer surface includes changelog, sandbox, authentication, documentation, API reference, getting-started guide, engineering blog, and 39 more developer resources.'
plans:
- name: MatchAudit Plans Pricing
  plan_count: 3
  slug: matchaudit-io-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 7
  name: MatchAudit Rate Limits
  slug: matchaudit-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: MatchAudit API Rules
  rule_count: 56
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 8
  slug: matchaudit-io-rules
score:
  band: strong
  composite: 63.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.45
      facet: regulatory
      mean: 15.1
      score: 44.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.63
  coverage:
    artifact_dirs: 29
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 69.3
    developer_ergonomics: 50.6
    discoverability: 75.0
    operational_transparency: 66.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 16
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 44.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: MatchAudit Authentication
  slug: matchaudit-io-authentication
  summary_line: apiKey/http · 7 schemes
- kind: domain-security
  name: MatchAudit Domain Security
  slug: matchaudit-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: MatchAudit Trust Center
  slug: matchaudit-io-trust-center
  summary_line: trust center published
skill_count: 4
skills:
- name: matchaudit-io-delta-rescreen
  slug: matchaudit-io-delta-rescreen
  url: https://artifacts.apis.io/matchaudit-io/skills/matchaudit-io-delta-rescreen.md
- name: matchaudit-io-partner-sub-accounts
  slug: matchaudit-io-partner-sub-accounts
  url: https://artifacts.apis.io/matchaudit-io/skills/matchaudit-io-partner-sub-accounts.md
- name: matchaudit-io-screen-sanctions
  slug: matchaudit-io-screen-sanctions
  url: https://artifacts.apis.io/matchaudit-io/skills/matchaudit-io-screen-sanctions.md
- name: matchaudit-io-workspace-case-review
  slug: matchaudit-io-workspace-case-review
  url: https://artifacts.apis.io/matchaudit-io/skills/matchaudit-io-workspace-case-review.md
slug: matchaudit-io
tags:
- Company
- Sanctions Screening
- Compliance
- KYC
- Restricted Party Screening
- Fintech
- MCP
- RegTech
website: https://matchaudit.io/
---
