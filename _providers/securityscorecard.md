---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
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
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 61.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 104
  human_in_the_loop: 0
  name: SecurityScorecard Agentic Access
  operation_count: 197
  slug: securityscorecard-agentic-access
  summary_line: 197 operations · 104 acting
api_count: 3
apis:
- description: 'The hosted SecurityScorecard MCP server (streamable HTTP, OAuth 2.0 with dynamic client registration) lets AI assistants such as Claude, Cursor and Microsoft Copilot look up vendors, review findings, '
  name: SecurityScorecard MCP Server
  slug: securityscorecard-mcp
- baseURL: https://api.securityscorecard.io
  baseurl_source: declared
  description: The action-plans API from SecurityScorecard, for action-plans.
  name: SecurityScorecard Action Plans API
  slug: securityscorecard-action-plans-api
- baseURL: https://api.securityscorecard.io
  baseurl_source: declared
  description: The active-findings API from SecurityScorecard, for active-findings.
  name: SecurityScorecard Active Findings API
  slug: securityscorecard-active-findings-api
- baseURL: https://api.securityscorecard.io
  baseurl_source: declared
  description: The alerts API from SecurityScorecard, for alerts.
  name: SecurityScorecard Alerts API
  slug: securityscorecard-alerts-api
- baseURL: https://api.securityscorecard.io
  baseurl_source: declared
  description: The all-companies API from SecurityScorecard, for all-companies.
  name: SecurityScorecard All Companies API
  slug: securityscorecard-all-companies-api
- baseURL: https://api.securityscorecard.io
  baseurl_source: declared
  description: The apps API from SecurityScorecard, for apps.
  name: SecurityScorecard Apps API
  slug: securityscorecard-apps-api
- baseURL: https://api.securityscorecard.io
  baseurl_source: declared
  description: The asi API from SecurityScorecard, for asi.
  name: SecurityScorecard Asi API
  slug: securityscorecard-asi-api
- baseURL: https://api.securityscorecard.io
  baseurl_source: declared
  description: The audits API from SecurityScorecard, for audits.
  name: SecurityScorecard Audits API
  slug: securityscorecard-audits-api
- baseURL: https://api.securityscorecard.io
  baseurl_source: declared
  description: The Automatic Vendor Detection API from SecurityScorecard, for automatic vendor detection.
  name: SecurityScorecard Automatic Vendor Detection API
  slug: securityscorecard-automatic-vendor-detection-api
- baseURL: https://api.securityscorecard.io
  baseurl_source: declared
  description: The companies API from SecurityScorecard, for companies.
  name: SecurityScorecard Companies API
  slug: securityscorecard-companies-api
- baseURL: https://api.securityscorecard.io
  baseurl_source: declared
  description: The compliance API from SecurityScorecard, for compliance.
  name: SecurityScorecard Compliance API
  slug: securityscorecard-compliance-api
- baseURL: https://api.securityscorecard.io
  baseurl_source: declared
  description: The custom-scorecards API from SecurityScorecard, for custom-scorecards.
  name: SecurityScorecard Custom Scorecards API
  slug: securityscorecard-custom-scorecards-api
- baseURL: https://api.securityscorecard.io
  baseurl_source: declared
  description: The event-log API from SecurityScorecard, for event-log.
  name: SecurityScorecard Event Log API
  slug: securityscorecard-event-log-api
- baseURL: https://api.securityscorecard.io
  baseurl_source: declared
  description: The feedback API from SecurityScorecard, for feedback.
  name: SecurityScorecard Feedback API
  slug: securityscorecard-feedback-api
- baseURL: https://api.securityscorecard.io
  baseurl_source: declared
  description: The footprint API from SecurityScorecard, for footprint.
  name: SecurityScorecard Footprint API
  slug: securityscorecard-footprint-api
- baseURL: https://api.securityscorecard.io
  baseurl_source: declared
  description: The historical-findings API from SecurityScorecard, for historical-findings.
  name: SecurityScorecard Historical Findings API
  slug: securityscorecard-historical-findings-api
- baseURL: https://api.securityscorecard.io
  baseurl_source: declared
  description: The invites API from SecurityScorecard, for invites.
  name: SecurityScorecard Invites API
  slug: securityscorecard-invites-api
- baseURL: https://api.securityscorecard.io
  baseurl_source: declared
  description: The ip-domain-tags API from SecurityScorecard, for ip-domain-tags.
  name: SecurityScorecard Ip Domain Tags API
  slug: securityscorecard-ip-domain-tags-api
- baseURL: https://api.securityscorecard.io
  baseurl_source: declared
  description: The issues API from SecurityScorecard, for issues.
  name: SecurityScorecard Issues API
  slug: securityscorecard-issues-api
- baseURL: https://api.securityscorecard.io
  baseurl_source: declared
  description: The metadata API from SecurityScorecard, for metadata.
  name: SecurityScorecard Metadata API
  slug: securityscorecard-metadata-api
- baseURL: https://api.securityscorecard.io
  baseurl_source: declared
  description: The Observations API from SecurityScorecard, for observations.
  name: SecurityScorecard Observations API
  slug: securityscorecard-observations-api
- baseURL: https://api.securityscorecard.io
  baseurl_source: declared
  description: The portfolios API from SecurityScorecard, for portfolios.
  name: SecurityScorecard Portfolios API
  slug: securityscorecard-portfolios-api
- baseURL: https://api.securityscorecard.io
  baseurl_source: declared
  description: The Questionnaire Templates API from SecurityScorecard, for questionnaire templates.
  name: SecurityScorecard Questionnaire Templates API
  slug: securityscorecard-questionnaire-templates-api
- baseURL: https://api.securityscorecard.io
  baseurl_source: declared
  description: The Questionnaires API from SecurityScorecard, for questionnaires.
  name: SecurityScorecard Questionnaires API
  slug: securityscorecard-questionnaires-api
- baseURL: https://api.securityscorecard.io
  baseurl_source: declared
  description: The reports API from SecurityScorecard, for reports.
  name: SecurityScorecard Reports API
  slug: securityscorecard-reports-api
- baseURL: https://api.securityscorecard.io
  baseurl_source: declared
  description: The Risk Matrices API from SecurityScorecard, for risk matrices.
  name: SecurityScorecard Risk Matrices API
  slug: securityscorecard-risk-matrices-api
- baseURL: https://api.securityscorecard.io
  baseurl_source: declared
  description: The saml API from SecurityScorecard, for saml.
  name: SecurityScorecard SAML API
  slug: securityscorecard-saml-api
- baseURL: https://api.securityscorecard.io
  baseurl_source: declared
  description: The scim API from SecurityScorecard, for scim.
  name: SecurityScorecard SCIM API
  slug: securityscorecard-scim-api
- baseURL: https://api.securityscorecard.io
  baseurl_source: declared
  description: The scorecard-tags API from SecurityScorecard, for scorecard-tags.
  name: SecurityScorecard Scorecard Tags API
  slug: securityscorecard-scorecard-tags-api
- baseURL: https://api.securityscorecard.io
  baseurl_source: declared
  description: The scores API from SecurityScorecard, for scores.
  name: SecurityScorecard Scores API
  slug: securityscorecard-scores-api
- baseURL: https://api.securityscorecard.io
  baseurl_source: declared
  description: The SecurityEvents API from SecurityScorecard, for securityevents.
  name: SecurityScorecard Security Events API
  slug: securityscorecard-securityevents-api
- baseURL: https://api.securityscorecard.io
  baseurl_source: declared
  description: The Users API from SecurityScorecard, for users.
  name: SecurityScorecard Users API
  slug: securityscorecard-users-api
- baseURL: https://api.securityscorecard.io
  baseurl_source: declared
  description: The vendor-detection API from SecurityScorecard, for vendor-detection.
  name: SecurityScorecard Vendor Detection API
  slug: securityscorecard-vendor-detection-api
- baseURL: https://api.securityscorecard.io
  baseurl_source: declared
  description: The Vendor Groups API from SecurityScorecard, for vendor groups.
  name: SecurityScorecard Vendor Groups API
  slug: securityscorecard-vendor-groups-api
- baseURL: https://api.securityscorecard.io
  baseurl_source: declared
  description: The Vendors API from SecurityScorecard, for vendors.
  name: SecurityScorecard Vendors API
  slug: securityscorecard-vendors-api
artifact_total: 62
common:
- group: operate
  href: https://artifacts.apis.io/securityscorecard/rate-limits/securityscorecard-titan-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/securityscorecard-titan-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/securityscorecard/integrations/securityscorecard-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/securityscorecard-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/securityscorecard/agentic-access/securityscorecard-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/securityscorecard-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/securityscorecard/rate-limits/securityscorecard-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/securityscorecard-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/securityscorecard/plans/securityscorecard-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/securityscorecard-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/securityscorecard/rules/securityscorecard-rules.yml
  title: ''
  type: Spectral
  url: rules/securityscorecard-rules.yml
- group: design
  href: https://artifacts.apis.io/securityscorecard/json-ld/securityscorecard-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/securityscorecard-context.jsonld
- group: design
  href: https://artifacts.apis.io/securityscorecard/vocabulary/securityscorecard-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/securityscorecard-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/securityscorecard/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/securityscorecard/data-model/securityscorecard-data-model.yml
  title: ''
  type: DataModel
  url: data-model/securityscorecard-data-model.yml
- group: operate
  href: https://artifacts.apis.io/securityscorecard/changelog/securityscorecard-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/securityscorecard-changelog.yml
- group: design
  href: https://artifacts.apis.io/securityscorecard/conventions/securityscorecard-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/securityscorecard-conventions.yml
- group: design
  href: https://artifacts.apis.io/securityscorecard/conventions/securityscorecard-conventions.yml
  title: ''
  type: Conventions
  url: conventions/securityscorecard-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trustcenter.securityscorecard.com/
- group: auth
  title: ''
  type: Security
  url: https://trustcenter.securityscorecard.com/
- group: auth
  href: https://artifacts.apis.io/securityscorecard/security/securityscorecard-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/securityscorecard-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/securityscorecard/scopes/securityscorecard-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/securityscorecard-scopes.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.titanapi.securityscorecard.io/docs/guides/versioning
- group: design
  href: https://artifacts.apis.io/securityscorecard/lifecycle/securityscorecard-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/securityscorecard-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/securityscorecard/errors/securityscorecard-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/securityscorecard-error-codes.yml
- group: design
  href: https://artifacts.apis.io/securityscorecard/errors/securityscorecard-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/securityscorecard-problem-types.yml
- group: design
  href: https://artifacts.apis.io/securityscorecard/conformance/securityscorecard-conformance.yml
  title: ''
  type: Conformance
  url: conformance/securityscorecard-conformance.yml
- group: agent
  href: https://artifacts.apis.io/securityscorecard/llms/securityscorecard-titan-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/securityscorecard-titan-llms.txt
- group: agent
  href: https://artifacts.apis.io/securityscorecard/llms/securityscorecard-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/securityscorecard-llms.txt
- group: other
  href: https://artifacts.apis.io/securityscorecard/a2a/securityscorecard-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/securityscorecard-a2a.yml
- group: build
  href: https://artifacts.apis.io/securityscorecard/mcp/securityscorecard-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/securityscorecard-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/securityscorecard/mcp/securityscorecard-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/securityscorecard-mcp.yml
- group: agent
  href: https://artifacts.apis.io/securityscorecard/well-known/securityscorecard-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/securityscorecard-well-known.yml
- group: other
  href: https://artifacts.apis.io/securityscorecard/hosts/securityscorecard-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/securityscorecard-hosts.yml
- group: other
  href: https://artifacts.apis.io/securityscorecard/vendors/securityscorecard-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/securityscorecard-vendors.yml
- group: auth
  href: https://artifacts.apis.io/securityscorecard/security/securityscorecard-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/securityscorecard-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/securityscorecard/security/securityscorecard-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/securityscorecard-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/securityscorecard/authentication/securityscorecard-authentication.yml
  title: ''
  type: Authentication
  url: authentication/securityscorecard-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://securityscorecard.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://securityscorecard.readme.io/docs/build-an-app
- group: docs
  title: ''
  type: Documentation
  url: https://securityscorecard.readme.io/
- group: docs
  title: ''
  type: APIReference
  url: https://securityscorecard.readme.io/reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://securityscorecard.readme.io/reference/quickstart
- group: operate
  title: ''
  type: Support
  url: https://support.securityscorecard.com/hc/en-us
- group: operate
  title: ''
  type: StatusPage
  url: https://status.securityscorecard.com/
- group: company
  title: ''
  type: Blog
  url: https://securityscorecard.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/securityscorecard
- group: commercial
  title: ''
  type: Pricing
  url: https://securityscorecard.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://securityscorecard.com/free-account-trial/
- group: start
  title: ''
  type: Login
  url: https://platform.securityscorecard.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://securityscorecard.com/eusa/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://securityscorecard.com/privacy-policy/
- group: other
  title: ''
  type: Marketplace
  url: https://securityscorecard.com/partners/marketplace/
- group: agent
  title: ''
  type: LLMsTxt
  url: https://securityscorecard.com/llms.txt
- group: other
  title: ''
  type: Subprocessors
  url: https://trustcenter.securityscorecard.com/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://securityscorecard.com/privacy-policy/
created: '2026-12-21'
description: SecurityScorecard is a threat-informed third-party risk management (TPRM) and cybersecurity ratings company. Its TITAN AI platform unifies A-F security ratings, continuous third- and fourth-party monitoring, questionnaire automation and real-time threat intelligence. Developers integrate through the long-standing SecurityScorecard REST API (companies, scorecards, portfolios, issues, reports, tags, attack surface intelligence) documented on its ReadMe developer hub, and through the newer Titan Public API and hosted SecurityScorecard MCP server, which use OAuth 2.0 and expose vendors, findings, security events, fourth parties, questionnaires and risk matrices to applications and AI agents.
image: https://securityscorecard.com/wp-content/uploads/2026/03/SSC_Web_FI_Fallback-7.webp
json_schemas:
- name: ActionPlanList
  property_count: 3
  slug: securityscorecard-action-plan-list
- name: ActiveFindingsPageResponseSchema
  property_count: 5
  slug: securityscorecard-active-findings-page-response-schema
- name: ActiveFindingsPaginatedResponseSchema
  property_count: 6
  slug: securityscorecard-active-findings-paginated-response-schema
- name: AffectedVendor
  property_count: 9
  slug: securityscorecard-affected-vendor
- name: customScorecardSchema
  property_count: 20
  slug: securityscorecard-custom-scorecard-schema
- name: FindingChangesPageResponseSchema
  property_count: 6
  slug: securityscorecard-finding-changes-page-response-schema
- name: getActionPlanByIdSchemaResponse
  property_count: 31
  slug: securityscorecard-get-action-plan-by-id-schema-response
- name: Observation
  property_count: 33
  slug: securityscorecard-observation
- name: Questionnaire
  property_count: 13
  slug: securityscorecard-questionnaire
- name: QuestionnaireTemplate
  property_count: 5
  slug: securityscorecard-questionnaire-template
- name: SecurityEventRecord
  property_count: 29
  slug: securityscorecard-security-event-record
- name: vendor.v1.Vendor
  property_count: 22
  slug: securityscorecard-vendor-v1-vendor
jsonld:
- class_count: 120
  name: Securityscorecard Context
  property_count: 40
  slug: securityscorecard-context
layout: provider
mcp_servers:
- description: Remote MCP server at titanapi.securityscorecard.io over streamable HTTP requiring OAuth; 45 tools listed.
  name: SecurityScorecard MCP
  slug: securityscorecard-mcp
modified: '2026-12-24'
name: SecurityScorecard
nav: Providers
network: true
overview: 'SecurityScorecard publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 35 APIs, including Action Plans API, Active Findings API, Alerts API, and 32 more. Tagged areas include Company, Cybersecurity, Security Ratings, Third-Party Risk Management, and Threat Intelligence.


  The SecurityScorecard catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SecurityScorecard''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, support, engineering blog, and 44 more developer resources.'
plans:
- name: SecurityScorecard Plans Pricing
  plan_count: 5
  slug: securityscorecard-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 2
  name: SecurityScorecard Rate Limits
  slug: securityscorecard-rate-limits
- limit_count: 3
  name: SecurityScorecard Titan Rate Limits
  slug: securityscorecard-titan-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: SecurityScorecard API Rules
  rule_count: 57
  severity_counts:
    error: 37
    hint: 0
    info: 5
    warn: 15
  slug: securityscorecard-rules
scopes:
- name: SecurityScorecard Scopes
  scope_count: 15
  slug: securityscorecard-scopes
  summary_line: 15 scopes
score:
  band: exemplar
  composite: 77.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.73
      facet: regulatory
      mean: 15.1
      score: 53.3
      weight: 0.15
    - against: peer mean
      contribution: 5.4
      facet: upsert
      mean: 7.06
      score: 61.1
      weight: 0.1
    base: 65.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 77.01
  coverage:
    artifact_dirs: 28
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 74.4
    developer_ergonomics: 57.6
    discoverability: 80.0
    operational_transparency: 78.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 73.5
      derived: 0
      marker_coverage: 0.0
      total: 34
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 53.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 61.1
security:
- kind: authentication
  name: SecurityScorecard Authentication
  slug: securityscorecard-authentication
  summary_line: apiKey/oauth2 · 3 schemes
- kind: domain-security
  name: SecurityScorecard Domain Security
  slug: securityscorecard-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: SecurityScorecard Vulnerability Disclosure
  slug: securityscorecard-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: SecurityScorecard Trust Center
  slug: securityscorecard-trust-center
  summary_line: SOC 2 Type II, FedRAMP Ready, GovRAMP Ready, TX-RAMP Provisional Certification, GDPR
skill_count: 3
skills:
- name: securityscorecard-onboard-vendors-into-group
  slug: securityscorecard-onboard-vendors-into-group
  url: https://artifacts.apis.io/securityscorecard/skills/securityscorecard-onboard-vendors-into-group.md
- name: securityscorecard-respond-to-security-event
  slug: securityscorecard-respond-to-security-event
  url: https://artifacts.apis.io/securityscorecard/skills/securityscorecard-respond-to-security-event.md
- name: securityscorecard-triage-vendor-findings
  slug: securityscorecard-triage-vendor-findings
  url: https://artifacts.apis.io/securityscorecard/skills/securityscorecard-triage-vendor-findings.md
slug: securityscorecard
tags:
- Company
- Cybersecurity
- Security Ratings
- Third-Party Risk Management
- Threat Intelligence
- Attack Surface Management
- Supply Chain Security
- MCP
website: https://securityscorecard.com/
---
