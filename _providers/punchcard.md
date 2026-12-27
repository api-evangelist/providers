---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - scopes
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
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 55.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 494
  human_in_the_loop: 6
  name: Punchcard Agentic Access
  operation_count: 755
  slug: punchcard-agentic-access
  summary_line: 755 operations · 494 acting · 6 human-in-the-loop
api_count: 1
apis:
- description: A remote Model Context Protocol endpoint at app.punchcard.com/mcp, advertised by the OAuth protected-resource metadata Punchcard serves on its API and app hosts. It answers 401 without a token and aut
  name: Punchcard MCP Server
  slug: punchcard-mcp-server
- baseURL: https://api.goagentive.com
  baseurl_source: declared
  description: The activity_logs API from Punchcard, for activity_logs.
  name: Punchcard Activity Logs API
  slug: punchcard-activity-logs-api
- baseURL: https://api.goagentive.com
  baseurl_source: declared
  description: The Admin API from Punchcard, for admin.
  name: Punchcard Admin API
  slug: punchcard-admin-api
- baseURL: https://api.goagentive.com
  baseurl_source: declared
  description: The Agent tasks API from Punchcard, for agent tasks.
  name: Punchcard Agent tasks API
  slug: punchcard-agent-tasks-api
- baseURL: https://api.goagentive.com
  baseurl_source: declared
  description: The ai-acceptance-criteria API from Punchcard, for ai-acceptance-criteria.
  name: Punchcard AI Acceptance Criteria API
  slug: punchcard-ai-acceptance-criteria-api
- baseURL: https://api.goagentive.com
  baseurl_source: declared
  description: The attribute-values API from Punchcard, for attribute-values.
  name: Punchcard Attribute Values API
  slug: punchcard-attribute-values-api
- baseURL: https://api.goagentive.com
  baseurl_source: declared
  description: The automation-runs API from Punchcard, for automation-runs.
  name: Punchcard Automation Runs API
  slug: punchcard-automation-runs-api
- baseURL: https://api.goagentive.com
  baseurl_source: declared
  description: The Binder API from Punchcard, for binder.
  name: Punchcard Binder API
  slug: punchcard-binder-api
- baseURL: https://api.goagentive.com
  baseurl_source: declared
  description: The chat-files API from Punchcard, for chat-files.
  name: Punchcard Chat Files API
  slug: punchcard-chat-files-api
- baseURL: https://api.goagentive.com
  baseurl_source: declared
  description: The chat-pins API from Punchcard, for chat-pins.
  name: Punchcard Chat Pins API
  slug: punchcard-chat-pins-api
- baseURL: https://api.goagentive.com
  baseurl_source: declared
  description: The chat-projects API from Punchcard, for chat-projects.
  name: Punchcard Chat Projects API
  slug: punchcard-chat-projects-api
- baseURL: https://api.goagentive.com
  baseurl_source: declared
  description: The client-organizations API from Punchcard, for client-organizations.
  name: Punchcard Client Organizations API
  slug: punchcard-client-organizations-api
- baseURL: https://api.goagentive.com
  baseurl_source: declared
  description: The document_comments API from Punchcard, for document_comments.
  name: Punchcard Document Comments API
  slug: punchcard-document-comments-api
- baseURL: https://api.goagentive.com
  baseurl_source: declared
  description: The engagement-files API from Punchcard, for engagement-files.
  name: Punchcard Engagement Files API
  slug: punchcard-engagement-files-api
- baseURL: https://api.goagentive.com
  baseurl_source: declared
  description: The engagement-pins API from Punchcard, for engagement-pins.
  name: Punchcard Engagement Pins API
  slug: punchcard-engagement-pins-api
- baseURL: https://api.goagentive.com
  baseurl_source: declared
  description: The Engagement timeline API from Punchcard, for engagement timeline.
  name: Punchcard Engagement timeline API
  slug: punchcard-engagement-timeline-api
- baseURL: https://api.goagentive.com
  baseurl_source: declared
  description: The engagements API from Punchcard, for engagements.
  name: Punchcard Engagements API
  slug: punchcard-engagements-api
- baseURL: https://api.goagentive.com
  baseurl_source: declared
  description: The files API from Punchcard, for files.
  name: Punchcard Files API
  slug: punchcard-files-api
- baseURL: https://api.goagentive.com
  baseurl_source: declared
  description: The Firm context API from Punchcard, for firm context.
  name: Punchcard Firm context API
  slug: punchcard-firm-context-api
- baseURL: https://api.goagentive.com
  baseurl_source: declared
  description: The Firm portal API from Punchcard, for firm portal.
  name: Punchcard Firm portal API
  slug: punchcard-firm-portal-api
- baseURL: https://api.goagentive.com
  baseurl_source: declared
  description: The fsr API from Punchcard, for fsr.
  name: Punchcard Fsr API
  slug: punchcard-fsr-api
- baseURL: https://api.goagentive.com
  baseurl_source: declared
  description: The fsr_export_events API from Punchcard, for fsr_export_events.
  name: Punchcard Fsr Export Events API
  slug: punchcard-fsr-export-events-api
- baseURL: https://api.goagentive.com
  baseurl_source: declared
  description: The intro-views API from Punchcard, for intro-views.
  name: Punchcard Intro Views API
  slug: punchcard-intro-views-api
- baseURL: https://api.goagentive.com
  baseurl_source: declared
  description: The job_status API from Punchcard, for job_status.
  name: Punchcard Job Status API
  slug: punchcard-job-status-api
- baseURL: https://api.goagentive.com
  baseurl_source: declared
  description: The library-folders API from Punchcard, for library-folders.
  name: Punchcard Library Folders API
  slug: punchcard-library-folders-api
- baseURL: https://api.goagentive.com
  baseurl_source: declared
  description: The my-work API from Punchcard, for my-work.
  name: Punchcard My Work API
  slug: punchcard-my-work-api
- baseURL: https://api.goagentive.com
  baseurl_source: declared
  description: The ocr API from Punchcard, for ocr.
  name: Punchcard Ocr API
  slug: punchcard-ocr-api
- baseURL: https://api.goagentive.com
  baseurl_source: declared
  description: The Office Addin API from Punchcard, for office addin.
  name: Punchcard Office Addin API
  slug: punchcard-office-addin-api
- baseURL: https://api.goagentive.com
  baseurl_source: declared
  description: The Phoenix API from Punchcard, for phoenix.
  name: Punchcard Phoenix API
  slug: punchcard-phoenix-api
- baseURL: https://api.goagentive.com
  baseurl_source: declared
  description: The placements API from Punchcard, for placements.
  name: Punchcard Placements API
  slug: punchcard-placements-api
- baseURL: https://api.goagentive.com
  baseurl_source: declared
  description: The presigns API from Punchcard, for presigns.
  name: Punchcard Presigns API
  slug: punchcard-presigns-api
- baseURL: https://api.goagentive.com
  baseurl_source: declared
  description: The procedure_steps API from Punchcard, for procedure_steps.
  name: Punchcard Procedure Steps API
  slug: punchcard-procedure-steps-api
- baseURL: https://api.goagentive.com
  baseurl_source: declared
  description: The records API from Punchcard, for records.
  name: Punchcard Records API
  slug: punchcard-records-api
- baseURL: https://api.goagentive.com
  baseurl_source: declared
  description: The reference-files API from Punchcard, for reference-files.
  name: Punchcard Reference Files API
  slug: punchcard-reference-files-api
- baseURL: https://api.goagentive.com
  baseurl_source: declared
  description: The request-documents API from Punchcard, for request-documents.
  name: Punchcard Request Documents API
  slug: punchcard-request-documents-api
- baseURL: https://api.goagentive.com
  baseurl_source: declared
  description: The request-folders API from Punchcard, for request-folders.
  name: Punchcard Request Folders API
  slug: punchcard-request-folders-api
- baseURL: https://api.goagentive.com
  baseurl_source: declared
  description: The selection-review API from Punchcard, for selection-review.
  name: Punchcard Selection Review API
  slug: punchcard-selection-review-api
- baseURL: https://api.goagentive.com
  baseurl_source: declared
  description: The settings API from Punchcard, for settings.
  name: Punchcard Settings API
  slug: punchcard-settings-api
- baseURL: https://api.goagentive.com
  baseurl_source: declared
  description: The Skills API from Punchcard, for skills.
  name: Punchcard Skills API
  slug: punchcard-skills-api
- baseURL: https://api.goagentive.com
  baseurl_source: declared
  description: The Tags API from Punchcard, for tags.
  name: Punchcard Tags API
  slug: punchcard-tags-api
- baseURL: https://api.goagentive.com
  baseurl_source: declared
  description: The Task dependencies API from Punchcard, for task dependencies.
  name: Punchcard Task dependencies API
  slug: punchcard-task-dependencies-api
- baseURL: https://api.goagentive.com
  baseurl_source: declared
  description: The Task Templates API from Punchcard, for task templates.
  name: Punchcard Task Templates API
  slug: punchcard-task-templates-api
- baseURL: https://api.goagentive.com
  baseurl_source: declared
  description: The Tasks API from Punchcard, for tasks.
  name: Punchcard Tasks API
  slug: punchcard-tasks-api
- baseURL: https://api.goagentive.com
  baseurl_source: declared
  description: The tick_marks API from Punchcard, for tick_marks.
  name: Punchcard Tick Marks API
  slug: punchcard-tick-marks-api
- baseURL: https://api.goagentive.com
  baseurl_source: declared
  description: The tickmark_labeling API from Punchcard, for tickmark_labeling.
  name: Punchcard Tickmark Labeling API
  slug: punchcard-tickmark-labeling-api
- baseURL: https://api.goagentive.com
  baseurl_source: declared
  description: The trial-balance API from Punchcard, for trial-balance.
  name: Punchcard Trial Balance API
  slug: punchcard-trial-balance-api
- baseURL: https://api.goagentive.com
  baseurl_source: declared
  description: The user API from Punchcard, for user.
  name: Punchcard User API
  slug: punchcard-user-api
- baseURL: https://api.goagentive.com
  baseurl_source: declared
  description: The users API from Punchcard, for users.
  name: Punchcard Users API
  slug: punchcard-users-api
- baseURL: https://api.goagentive.com
  baseurl_source: declared
  description: The workpapers API from Punchcard, for workpapers.
  name: Punchcard Workpapers API
  slug: punchcard-workpapers-api
- baseURL: https://api.goagentive.com
  baseurl_source: declared
  description: The Data Sources API from Punchcard, for data sources.
  name: Punchcard Data Sources API
  slug: punchcard-data-sources-api
artifact_total: 69
common:
- group: agent
  href: https://artifacts.apis.io/punchcard/agentic-access/punchcard-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/punchcard-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/punchcard/rules/punchcard-rules.yml
  title: ''
  type: Spectral
  url: rules/punchcard-rules.yml
- group: design
  href: https://artifacts.apis.io/punchcard/json-ld/punchcard-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/punchcard-context.jsonld
- group: design
  href: https://artifacts.apis.io/punchcard/vocabulary/punchcard-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/punchcard-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/punchcard/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/punchcard/data-model/punchcard-data-model.yml
  title: ''
  type: DataModel
  url: data-model/punchcard-data-model.yml
- group: operate
  href: https://artifacts.apis.io/punchcard/changelog/punchcard-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/punchcard-changelog.yml
- group: design
  href: https://artifacts.apis.io/punchcard/conventions/punchcard-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/punchcard-conventions.yml
- group: design
  href: https://artifacts.apis.io/punchcard/conventions/punchcard-conventions.yml
  title: ''
  type: Conventions
  url: conventions/punchcard-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.punchcard.com/is/security
- group: auth
  href: https://artifacts.apis.io/punchcard/security/punchcard-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/punchcard-trust-center.yml
- group: design
  href: https://artifacts.apis.io/punchcard/lifecycle/punchcard-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/punchcard-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/punchcard/errors/punchcard-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/punchcard-problem-types.yml
- group: design
  href: https://artifacts.apis.io/punchcard/conformance/punchcard-conformance.yml
  title: ''
  type: Conformance
  url: conformance/punchcard-conformance.yml
- group: agent
  href: https://artifacts.apis.io/punchcard/llms/punchcard-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/punchcard-llms.txt
- group: auth
  href: https://artifacts.apis.io/punchcard/well-known/punchcard-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/punchcard-security.txt
- group: auth
  href: https://artifacts.apis.io/punchcard/well-known/punchcard-punchcard-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/punchcard-punchcard-security.txt
- group: agent
  href: https://artifacts.apis.io/punchcard/well-known/punchcard-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/punchcard-well-known.yml
- group: other
  href: https://artifacts.apis.io/punchcard/hosts/punchcard-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/punchcard-hosts.yml
- group: build
  href: https://artifacts.apis.io/punchcard/integrations/punchcard-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/punchcard-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/punchcard/vendors/punchcard-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/punchcard-vendors.yml
- group: auth
  href: https://artifacts.apis.io/punchcard/scopes/punchcard-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/punchcard-scopes.yml
- group: auth
  href: https://artifacts.apis.io/punchcard/authentication/punchcard-authentication.yml
  title: ''
  type: Authentication
  url: authentication/punchcard-authentication.yml
- group: auth
  href: https://artifacts.apis.io/punchcard/security/punchcard-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/punchcard-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/punchcard/security/punchcard-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/punchcard-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.punchcard.com
- group: docs
  title: ''
  type: Documentation
  url: https://guide.punchcard.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://guide.punchcard.com/auditor/onboarding/getting-started
- group: company
  title: ''
  type: Blog
  url: https://blog.punchcard.com
- group: operate
  title: ''
  type: ChangeLog
  url: https://changelog.punchcard.com
- group: start
  title: ''
  type: Login
  url: https://www.punchcard.com/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.punchcard.com/is/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.punchcard.com/is/our-service
- group: other
  title: ''
  type: Leadership
  url: https://www.punchcard.com/team
- group: auth
  title: ''
  type: Security
  url: https://www.punchcard.com/is/security
- group: operate
  title: ''
  type: StatusPage
  url: https://www.punchcard.com/status
- group: build
  title: ''
  type: Integrations
  url: https://guide.punchcard.com/auditor/integrations/integrations
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.punchcard.com/is/privacy
created: '2026-12-23'
description: Punchcard, built by Substantive AI, Inc. of Provo, Utah (formerly Agentive, goagentive.com), is an AI-powered audit platform for external and internal audit teams. Auditors send structured requests to clients, AI agents prepare workpapers, substantive, detail and control testing, contract review, financial statement review and PBC collection, and auditors review every result with the source evidence cited inline. Its web application backend publishes an OpenAPI description, and an OAuth-protected MCP endpoint is advertised through its protected-resource metadata.
image: https://www.punchcard.com/opengraph-image?73d351ba364e5010
json_schemas:
- name: ''
  property_count: 26
  slug: punchcard-
- name: ActivityPreviewsResponse
  property_count: 2
  slug: punchcard-activity-previews-response
- name: CombinedActivityStreamResponse
  property_count: 5
  slug: punchcard-combined-activity-stream-response
- name: PresignDataSourceRequest
  property_count: 17
  slug: punchcard-presign-data-source-request
- name: TrialBalanceState
  property_count: 30
  slug: punchcard-trial-balance-state
- name: WorkpaperResponse
  property_count: 21
  slug: punchcard-workpaper-response
jsonld:
- class_count: 120
  name: Punchcard Context
  property_count: 392
  slug: punchcard-context
layout: provider
mcp_servers:
- description: Remote MCP server at app.punchcard.com requiring OAuth.
  name: Punchcard MCP Server
  slug: punchcard-mcp-server
modified: '2026-12-23'
name: Punchcard
nav: Providers
network: true
overview: 'Punchcard publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 50 APIs, including Activity Logs API, Admin API, Agent tasks API, and 47 more. Tagged areas include Company, Audit, Accounting, Artificial Intelligence, and Workpapers.


  The Punchcard catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Punchcard''s developer surface includes changelog, authentication, documentation, getting-started guide, engineering blog, and 33 more developer resources.'
plans:
- name: Punchcard Plans Pricing
  plan_count: 0
  slug: punchcard-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 0
  name: Punchcard Rate Limits
  slug: punchcard-rate-limits
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Punchcard API Rules
  rule_count: 50
  severity_counts:
    error: 38
    hint: 0
    info: 2
    warn: 10
  slug: punchcard-rules
scopes:
- name: Punchcard Scopes
  scope_count: 4
  slug: punchcard-scopes
  summary_line: 4 scopes · password
score:
  band: strong
  composite: 58.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.67
      facet: regulatory
      mean: 15.1
      score: 46.2
      weight: 0.15
    - against: peer mean
      contribution: 4.29
      facet: upsert
      mean: 7.06
      score: 50.0
      weight: 0.1
    base: 49.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.88
  coverage:
    artifact_dirs: 26
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 40.4
    contract_governance: 35.6
    contract_quality: 66.5
    developer_ergonomics: 36.6
    discoverability: 86.7
    operational_transparency: 38.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 49
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 46.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 50.0
security:
- kind: authentication
  name: Punchcard Authentication
  slug: punchcard-authentication
  summary_line: oauth2/openIdConnect · 2 schemes
- kind: domain-security
  name: Punchcard Domain Security
  slug: punchcard-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Punchcard Vulnerability Disclosure
  slug: punchcard-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Punchcard Trust Center
  slug: punchcard-trust-center
  summary_line: SOC 2, GDPR
skill_count: 2
skills:
- name: punchcard-run-workpaper-automation
  slug: punchcard-run-workpaper-automation
  url: https://artifacts.apis.io/punchcard/skills/punchcard-run-workpaper-automation.md
- name: punchcard-set-up-engagement
  slug: punchcard-set-up-engagement
  url: https://artifacts.apis.io/punchcard/skills/punchcard-set-up-engagement.md
slug: punchcard
tags:
- Company
- Audit
- Accounting
- Artificial Intelligence
- Workpapers
- Financial Statements
- Compliance
- MCP
website: https://www.punchcard.com
---
