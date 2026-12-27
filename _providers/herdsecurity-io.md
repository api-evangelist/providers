---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: hosted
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 64.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Herd Security Agentic Access
  operation_count: 16
  slug: herdsecurity-io-agentic-access
  summary_line: 16 operations
api_count: 1
apis:
- description: Remote Model Context Protocol server (Streamable HTTP) that lets Claude, Cursor, Claude Code or any MCP client read Herd training, compliance, policy, group, phishing and AI Insights reporting and cre
  name: Herd MCP Server
  slug: herd-mcp-server
- description: 'SCIM 2.0 server for provisioning and deprovisioning Herd users and groups from an identity provider: list with equality filters, get, create, PATCH, PUT and delete on Users and Groups, authenticated w'
  name: Herd SCIM 2.0 Provisioning
  slug: herd-scim
- baseURL: https://api.herdsecurity.io/api/v1
  baseurl_source: declared
  description: Pull-model audit log feed for SIEMs
  name: Herd Security Audit Logs API
  slug: herdsecurity-io-audit-logs-api
- baseURL: https://api.herdsecurity.io/api/v1
  baseurl_source: declared
  description: Training enrollments and completion tracking
  name: Herd Security Enrollments API
  slug: herdsecurity-io-enrollments-api
- baseURL: https://api.herdsecurity.io/api/v1
  baseurl_source: declared
  description: Groups and the people in each
  name: Herd Security Groups API
  slug: herdsecurity-io-groups-api
- baseURL: https://api.herdsecurity.io/api/v1
  baseurl_source: declared
  description: 'Pull-model compliance evidence feeds for GRC integrations (e.g. Drata): framework completions and policy attestations'
  name: Herd Security Integration / Evidence API
  slug: herdsecurity-io-integration-evidence-api
- baseURL: https://api.herdsecurity.io/api/v1
  baseurl_source: declared
  description: Phishing campaigns and what each recipient did
  name: Herd Security Phishing API
  slug: herdsecurity-io-phishing-api
- baseURL: https://api.herdsecurity.io/api/v1
  baseurl_source: declared
  description: Gamification points per user, for feeding a rewards portal
  name: Herd Security Points API
  slug: herdsecurity-io-points-api
- baseURL: https://api.herdsecurity.io/api/v1
  baseurl_source: declared
  description: Training tag management and organization
  name: Herd Security Tags API
  slug: herdsecurity-io-tags-api
- baseURL: https://api.herdsecurity.io/api/v1
  baseurl_source: declared
  description: Track library and compliance framework mapping
  name: Herd Security Tracks API
  slug: herdsecurity-io-tracks-api
- baseURL: https://api.herdsecurity.io/api/v1
  baseurl_source: declared
  description: Training library and compliance framework mapping
  name: Herd Security Trainings API
  slug: herdsecurity-io-trainings-api
- baseURL: https://api.herdsecurity.io/api/v1
  baseurl_source: declared
  description: User information and status
  name: Herd Security Users API
  slug: herdsecurity-io-users-api
artifact_total: 34
asyncapis:
- description: ''
  name: Herdsecurity Io Webhooks
  slug: herdsecurity-io-webhooks
common:
- group: auth
  href: https://artifacts.apis.io/herdsecurity-io/security/herdsecurity-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/herdsecurity-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/herdsecurity-io/security/herdsecurity-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/herdsecurity-io-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/herdsecurity-io/agentic-access/herdsecurity-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/herdsecurity-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/herdsecurity-io/rate-limits/herdsecurity-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/herdsecurity-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/herdsecurity-io/plans/herdsecurity-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/herdsecurity-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/herdsecurity-io/rules/herdsecurity-io-rules.yml
  title: ''
  type: Spectral
  url: rules/herdsecurity-io-rules.yml
- group: design
  href: https://artifacts.apis.io/herdsecurity-io/json-ld/herdsecurity-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/herdsecurity-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/herdsecurity-io/vocabulary/herdsecurity-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/herdsecurity-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/herdsecurity-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/herdsecurity-io/asyncapi/herdsecurity-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/herdsecurity-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/herdsecurity-io/data-model/herdsecurity-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/herdsecurity-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/herdsecurity-io/changelog/herdsecurity-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/herdsecurity-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/herdsecurity-io/conventions/herdsecurity-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/herdsecurity-io-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.herdsecurity.io/security
- group: auth
  href: https://artifacts.apis.io/herdsecurity-io/scopes/herdsecurity-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/herdsecurity-io-scopes.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://herd-security.gitbook.io/herd-security-docs/api-documentation/versioning-and-stability
- group: design
  href: https://artifacts.apis.io/herdsecurity-io/lifecycle/herdsecurity-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/herdsecurity-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/herdsecurity-io/errors/herdsecurity-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/herdsecurity-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/herdsecurity-io/conformance/herdsecurity-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/herdsecurity-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/herdsecurity-io/overlays/herdsecurity-io-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/herdsecurity-io-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/herdsecurity-io/llms/herdsecurity-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/herdsecurity-io-llms.txt
- group: build
  href: https://artifacts.apis.io/herdsecurity-io/mcp/herdsecurity-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/herdsecurity-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/herdsecurity-io/mcp/herdsecurity-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/herdsecurity-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/herdsecurity-io/well-known/herdsecurity-io-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/herdsecurity-io-app-security.txt
- group: auth
  href: https://artifacts.apis.io/herdsecurity-io/well-known/herdsecurity-io-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/herdsecurity-io-api-security.txt
- group: agent
  href: https://artifacts.apis.io/herdsecurity-io/well-known/herdsecurity-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/herdsecurity-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/herdsecurity-io/hosts/herdsecurity-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/herdsecurity-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/herdsecurity-io/integrations/herdsecurity-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/herdsecurity-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/herdsecurity-io/vendors/herdsecurity-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/herdsecurity-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/herdsecurity-io/authentication/herdsecurity-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/herdsecurity-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/herdsecurity-io/security/herdsecurity-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/herdsecurity-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/herdsecurity-io/security/herdsecurity-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/herdsecurity-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.herdsecurity.io/
- group: docs
  title: ''
  type: Documentation
  url: https://herd-security.gitbook.io/herd-security-docs/
- group: docs
  title: ''
  type: APIReference
  url: https://herd-security.gitbook.io/herd-security-docs/api-documentation/endpoint-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://herd-security.gitbook.io/herd-security-docs/getting-started/quickstart
- group: company
  title: ''
  type: Blog
  url: https://www.herdsecurity.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.herdsecurity.io/pricing
- group: start
  title: ''
  type: Login
  url: https://app.herdsecurity.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.herdsecurity.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.herdsecurity.io/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.herdsecurity.io/press
- group: build
  title: ''
  type: Integrations
  url: https://www.herdsecurity.io/integrations
- group: operate
  title: ''
  type: ChangeLog
  url: https://herd-security.gitbook.io/herd-security-docs/release-notes/release-notes
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/herd-security
- group: other
  title: ''
  type: Subprocessors
  url: https://www.herdsecurity.io/subprocessors
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.herdsecurity.io/privacy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://www.herdsecurity.io/security
- group: other
  title: ''
  type: DataResidency
  url: https://www.herdsecurity.io/security
- group: other
  title: ''
  type: ExitAssistance
  url: https://www.herdsecurity.io/dpa
created: '2026-12-25'
description: 'Herd Security protects a workforce of people and AI agents: it generates security awareness training and phishing simulations from a company''s own policies and live threats, delivers them in Slack and Microsoft Teams, scores human risk, and oversees how employees and coding agents use AI tools. Developers can read training, enrollment, compliance-evidence, phishing, group, points, audit-log and risk data through the read-only Herd Security REST API (API key with per-endpoint scopes), connect AI assistants through a remote OAuth-protected MCP server, provision users and groups over SCIM 2.0, and receive signed outbound security-event webhooks.'
image: https://www.herdsecurity.io/assets/og-default.png
json_schemas:
- name: AuditLogRecord
  property_count: 9
  slug: herdsecurity-io-audit-log-record
- name: Enrollment
  property_count: 10
  slug: herdsecurity-io-enrollment
- name: FrameworkCompletion
  property_count: 15
  slug: herdsecurity-io-framework-completion
- name: PhishingCampaignRecipient
  property_count: 10
  slug: herdsecurity-io-phishing-campaign-recipient
- name: PolicyAttestation
  property_count: 15
  slug: herdsecurity-io-policy-attestation
- name: UserRiskLookup
  property_count: 5
  slug: herdsecurity-io-user-risk-lookup
jsonld:
- class_count: 21
  name: Herdsecurity Io Context
  property_count: 85
  slug: herdsecurity-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.herdsecurity.io over streamable HTTP requiring OAuth; 94 tools listed.
  name: Herd MCP Server
  slug: herd-mcp-server
modified: '2026-12-25'
name: Herd Security
nav: Providers
network: true
overview: 'Herd Security publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Audit Logs API, Enrollments API, Groups API, and 9 more. Tagged areas include Company, Security Awareness Training, Phishing Simulation, Human Risk Management, and AI Governance.


  The Herd Security catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Herd Security''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, engineering blog, pricing, and 43 more developer resources.'
plans:
- name: Herd Security Plans Pricing
  plan_count: 4
  slug: herdsecurity-io-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 1
  name: Herd Security Rate Limits
  slug: herdsecurity-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Herd Security API Rules
  rule_count: 61
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 2
  slug: herdsecurity-io-rules
scopes:
- name: Herd Security Scopes
  scope_count: 21
  slug: herdsecurity-io-scopes
  summary_line: 21 scopes
score:
  band: exemplar
  composite: 69.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 7.74
      facet: regulatory
      mean: 15.1
      score: 66.7
      weight: 0.15
    base: 61.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 69.43
  coverage:
    artifact_dirs: 29
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 66.0
    contract_governance: 35.6
    contract_quality: 77.6
    developer_ergonomics: 43.6
    discoverability: 86.7
    operational_transparency: 57.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 10
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 66.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Herd Security Authentication
  slug: herdsecurity-io-authentication
  summary_line: apiKey/oauth2/http · 3 schemes
- kind: domain-security
  name: Herd Security Domain Security
  slug: herdsecurity-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Herd Security Vulnerability Disclosure
  slug: herdsecurity-io-vulnerability-disclosure
  summary_line: security.txt
- kind: trust-center
  name: Herd Security Trust Center
  slug: herdsecurity-io-trust-center
  summary_line: SOC 2 Type II
skill_count: 4
skills:
- name: herdsecurity-io-check-user-training-status
  slug: herdsecurity-io-check-user-training-status
  url: https://artifacts.apis.io/herdsecurity-io/skills/herdsecurity-io-check-user-training-status.md
- name: herdsecurity-io-export-compliance-evidence
  slug: herdsecurity-io-export-compliance-evidence
  url: https://artifacts.apis.io/herdsecurity-io/skills/herdsecurity-io-export-compliance-evidence.md
- name: herdsecurity-io-review-phishing-campaign
  slug: herdsecurity-io-review-phishing-campaign
  url: https://artifacts.apis.io/herdsecurity-io/skills/herdsecurity-io-review-phishing-campaign.md
- name: herdsecurity-io-stream-audit-logs
  slug: herdsecurity-io-stream-audit-logs
  url: https://artifacts.apis.io/herdsecurity-io/skills/herdsecurity-io-stream-audit-logs.md
slug: herdsecurity-io
tags:
- Company
- Security Awareness Training
- Phishing Simulation
- Human Risk Management
- AI Governance
- Compliance
- MCP
- SCIM
website: https://www.herdsecurity.io/
---
