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
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: derived
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: platform
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: distinct
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.6
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 48
  human_in_the_loop: 0
  name: EmailRep Agentic Access
  operation_count: 98
  slug: emailrep-agentic-access
  summary_line: 98 operations · 48 acting
api_count: 1
apis:
- baseURL_template: '{scheme}://{server}'
  baseurl_source: spec_template
  description: The BinExplode API from EmailRep — 2 operation(s) for binexplode.
  name: EmailRep Bin Explode API
  slug: emailrep-binexplode-api
- baseURL_template: '{scheme}://{server}'
  baseurl_source: spec_template
  description: The DLP release requests API from EmailRep — 4 operation(s) for dlp release requests.
  name: EmailRep DLP release requests API
  slug: emailrep-dlp-release-requests-api
- baseURL_template: '{scheme}://{server}'
  baseurl_source: spec_template
  description: The Email Bombs API from EmailRep — 3 operation(s) for email bombs.
  name: EmailRep Email Bombs API
  slug: emailrep-email-bombs-api
- baseURL_template: '{scheme}://{server}'
  baseurl_source: spec_template
  description: The Enrichment API from EmailRep — 1 operation(s) for enrichment.
  name: EmailRep Enrichment API
  slug: emailrep-enrichment-api
- baseURL_template: '{scheme}://{server}'
  baseurl_source: spec_template
  description: The Events in the audit log API from EmailRep — 3 operation(s) for events in the audit log.
  name: EmailRep Events in the audit log API
  slug: emailrep-events-in-the-audit-log-api
- baseURL_template: '{scheme}://{server}'
  baseurl_source: spec_template
  description: The Export API from EmailRep — 4 operation(s) for export.
  name: EmailRep Export API
  slug: emailrep-export-api
- baseURL_template: '{scheme}://{server}'
  baseurl_source: spec_template
  description: The Hunt Jobs API from EmailRep — 3 operation(s) for hunt jobs.
  name: EmailRep Hunt Jobs API
  slug: emailrep-hunt-jobs-api
- baseURL_template: '{scheme}://{server}'
  baseurl_source: spec_template
  description: The Lists API from EmailRep — 4 operation(s) for lists.
  name: EmailRep Lists API
  slug: emailrep-lists-api
- baseURL_template: '{scheme}://{server}'
  baseurl_source: spec_template
  description: The Live flow API from EmailRep — 1 operation(s) for live flow.
  name: EmailRep Live flow API
  slug: emailrep-live-flow-api
- baseURL_template: '{scheme}://{server}'
  baseurl_source: spec_template
  description: The Mailboxes API from EmailRep — 1 operation(s) for mailboxes.
  name: EmailRep Mailboxes API
  slug: emailrep-mailboxes-api
- baseURL_template: '{scheme}://{server}'
  baseurl_source: spec_template
  description: The Message Groups API from EmailRep — 18 operation(s) for message groups.
  name: EmailRep Message Groups API
  slug: emailrep-message-groups-api
- baseURL_template: '{scheme}://{server}'
  baseurl_source: spec_template
  description: The Messages API from EmailRep — 19 operation(s) for messages.
  name: EmailRep Messages API
  slug: emailrep-messages-api
- baseURL: https://emailrep.io
  baseurl_source: spec
  description: Report email addresses as malicious so the reputation graph picks up the signal.
  name: EmailRep Reports API
  slug: emailrep-reports-api
- baseURL: https://emailrep.io
  baseurl_source: spec
  description: Query email address reputation and threat-intelligence signals.
  name: EmailRep Reputation API
  slug: emailrep-reputation-api
- baseURL_template: '{scheme}://{server}'
  baseurl_source: spec_template
  description: The Roles API from EmailRep — 1 operation(s) for roles.
  name: EmailRep Roles API
  slug: emailrep-roles-api
- baseURL_template: '{scheme}://{server}'
  baseurl_source: spec_template
  description: The Rules API from EmailRep — 7 operation(s) for rules.
  name: EmailRep Rules API
  slug: emailrep-rules-api
- baseURL_template: '{scheme}://{server}'
  baseurl_source: spec_template
  description: The SCIM API from EmailRep — 8 operation(s) for scim.
  name: EmailRep SCIM API
  slug: emailrep-scim-api
- baseURL_template: '{scheme}://{server}'
  baseurl_source: spec_template
  description: The Tasks API from EmailRep — 1 operation(s) for tasks.
  name: EmailRep Tasks API
  slug: emailrep-tasks-api
- baseURL_template: '{scheme}://{server}'
  baseurl_source: spec_template
  description: The User Reports API from EmailRep — 1 operation(s) for user reports.
  name: EmailRep User Reports API
  slug: emailrep-user-reports-api
arazzos:
- description: Query an email's reputation and, when the signals show it is malicious, report it back into the reputation graph.
  name: EmailRep Screen and Report Malicious Sender
  slug: emailrep-screen-and-report-malicious-workflow
- description: Pull a human-readable reputation summary for an inbound sender and escalate low-reputation, spoofable senders by reporting them.
  name: EmailRep Triage Inbound Sender
  slug: emailrep-triage-inbound-sender-workflow
- description: Confirm an email's domain resolves and is deliverable before reporting it, so junk addresses never pollute the reputation graph.
  name: EmailRep Verify Before Report
  slug: emailrep-verify-before-report-workflow
artifact_total: 52
collections:
- collection_type: postman
  name: EmailRep API
  slug: postman-emailrep-api
- collection_type: open
  name: EmailRep API
  slug: open-emailrep-api
- collection_type: open
  name: EmailRep Reports API
  slug: open-emailrep-reports-api
- collection_type: open
  name: EmailRep Reports Reputation API
  slug: open-emailrep-reputation-api
common:
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/sublime-security/emailrep.io/issues
- group: agent
  href: https://artifacts.apis.io/emailrep/agentic-access/emailrep-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/emailrep-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/emailrep/security/emailrep-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/emailrep-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/emailrep/authentication/emailrep-authentication.yml
  title: ''
  type: Authentication
  url: authentication/emailrep-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/emailrep/overview
- group: design
  href: https://artifacts.apis.io/emailrep/arazzo/emailrep-screen-and-report-malicious-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/emailrep-screen-and-report-malicious-workflow.yml
- group: design
  href: https://artifacts.apis.io/emailrep/arazzo/emailrep-triage-inbound-sender-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/emailrep-triage-inbound-sender-workflow.yml
- group: design
  href: https://artifacts.apis.io/emailrep/arazzo/emailrep-verify-before-report-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/emailrep-verify-before-report-workflow.yml
- group: company
  title: ''
  type: Website
  url: https://emailrep.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.sublime.security/reference/emailrep-introduction
- group: docs
  title: ''
  type: APIReference
  url: https://docs.sublime.security/reference/emailrep-introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://github.com/sublime-security/emailrep.io#simple-usage
- group: start
  title: ''
  type: SignUp
  url: https://emailrep.io/key
- group: commercial
  title: ''
  type: Pricing
  url: https://emailrep.io/key
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sublimesecurity.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sublimesecurity.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://blog.sublimesecurity.com
- group: operate
  title: ''
  type: Support
  url: https://emailrep.io/contact
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sublime-security
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/sublime-security/emailrep.io
- group: other
  title: ''
  type: Operator
  url: https://sublimesecurity.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sublime-security
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
- group: build
  title: Sublime Platform
  type: Tools
  url: https://github.com/sublime-security/sublime-platform
- group: build
  title: Sublime Rules
  type: Tools
  url: https://github.com/sublime-security/sublime-rules
- group: build
  title: Sublime CLI
  type: Tools
  url: https://github.com/sublime-security/sublime-cli
- group: build
  title: OpenCTI Connectors
  type: Tools
  url: https://github.com/sublime-security/connectors
- group: build
  title: MQL VS Code Extension
  type: Tools
  url: https://github.com/sublime-security/mql-vscode
- group: build
  title: ICS Phishing Toolkit
  type: Tools
  url: https://github.com/sublime-security/ics-phishing-toolkit
- group: build
  title: Strelka File Scanning
  type: Tools
  url: https://github.com/sublime-security/strelka
- group: learn
  title: Detection Engineering Workshop
  type: Tutorials
  url: https://github.com/sublime-security/detection-workshop
- group: commercial
  href: https://artifacts.apis.io/emailrep/plans/emailrep-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/emailrep-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/emailrep/rate-limits/emailrep-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/emailrep-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/emailrep/finops/emailrep-finops.yml
  title: ''
  type: FinOps
  url: finops/emailrep-finops.yml
- group: design
  href: https://artifacts.apis.io/emailrep/vocabulary/emailrep-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/emailrep-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/emailrep/rules/emailrep-spectral-rules.yml
  title: ''
  type: SpectralRuleset
  url: rules/emailrep-spectral-rules.yml
- group: docs
  href: https://artifacts.apis.io/emailrep/json-schema/api-email-reputation-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/api-email-reputation-schema.json
- group: docs
  href: https://artifacts.apis.io/emailrep/json-schema/api-email-reputation-details-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/api-email-reputation-details-schema.json
- group: docs
  href: https://artifacts.apis.io/emailrep/json-schema/api-report-request-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/api-report-request-schema.json
- group: docs
  href: https://artifacts.apis.io/emailrep/json-schema/api-report-response-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/api-report-response-schema.json
- group: design
  href: https://artifacts.apis.io/emailrep/json-structure/api-email-reputation-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/api-email-reputation-structure.json
- group: design
  href: https://artifacts.apis.io/emailrep/json-structure/api-email-reputation-details-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/api-email-reputation-details-structure.json
- group: design
  href: https://artifacts.apis.io/emailrep/json-structure/api-report-request-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/api-report-request-structure.json
- group: design
  href: https://artifacts.apis.io/emailrep/json-structure/api-report-response-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/api-report-response-structure.json
- group: design
  href: https://artifacts.apis.io/emailrep/json-ld/emailrep-api-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/emailrep-api-context.jsonld
- group: build
  href: https://artifacts.apis.io/emailrep/examples/api-email-reputation-example.json
  title: ''
  type: Examples
  url: examples/api-email-reputation-example.json
- group: build
  href: https://artifacts.apis.io/emailrep/examples/api-email-reputation-details-example.json
  title: ''
  type: Examples
  url: examples/api-email-reputation-details-example.json
- group: build
  href: https://artifacts.apis.io/emailrep/examples/api-report-request-example.json
  title: ''
  type: Examples
  url: examples/api-report-request-example.json
- group: build
  href: https://artifacts.apis.io/emailrep/examples/api-report-response-example.json
  title: ''
  type: Examples
  url: examples/api-report-response-example.json
- group: build
  href: https://artifacts.apis.io/emailrep/packages/emailrep-packages.yml
  title: ''
  type: Packages
  url: packages/emailrep-packages.yml
- group: build
  href: https://artifacts.apis.io/emailrep/packages/emailrep-packages.yml
  title: ''
  type: SDKs
  url: packages/emailrep-packages.yml
- group: build
  href: https://artifacts.apis.io/emailrep/cli/emailrep-cli.yml
  title: ''
  type: CLI
  url: cli/emailrep-cli.yml
- group: agent
  href: https://artifacts.apis.io/emailrep/mcp/emailrep-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/emailrep-mcp.yml
- group: build
  href: https://artifacts.apis.io/emailrep/mcp/emailrep-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/emailrep-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/emailrep/llms/emailrep-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/emailrep-llms.txt
- group: design
  href: https://artifacts.apis.io/emailrep/conventions/emailrep-conventions.yml
  title: ''
  type: Conventions
  url: conventions/emailrep-conventions.yml
- group: design
  href: https://artifacts.apis.io/emailrep/errors/emailrep-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/emailrep-problem-types.yml
- group: design
  href: https://artifacts.apis.io/emailrep/lifecycle/emailrep-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/emailrep-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/emailrep/conformance/emailrep-conformance.yml
  title: ''
  type: Conformance
  url: conformance/emailrep-conformance.yml
- group: design
  href: https://artifacts.apis.io/emailrep/data-model/emailrep-data-model.yml
  title: ''
  type: DataModel
  url: data-model/emailrep-data-model.yml
- group: auth
  href: https://artifacts.apis.io/emailrep/security/emailrep-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/emailrep-trust-center.yml
- group: agent
  href: https://artifacts.apis.io/emailrep/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/emailrep/overlays/emailrep-reputation-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/emailrep-reputation-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/emailrep/overlays/emailrep-reports-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/emailrep-reports-api-overlay.yaml
created: '2026-05-28'
description: EmailRep is an email address reputation and threat-intelligence API operated by Sublime Security, Inc. It crawls and enriches data across social media profiles, professional networking sites, dark-web credential leaks, data breaches, phishing kits, phishing emails, spam lists, open mail relays, spam traps, domain age and reputation, and email-deliverability signals to predict the risk associated with any email address. The free, JSON-over-HTTP REST API returns a `reputation`, a `suspicious` flag, a `references` count, and a detailed signal block (blacklisted, malicious_activity, credentials_leaked, data_breach, domain_reputation, deliverable, spoofable, profiles, and more). A POST `/report` endpoint lets analysts contribute observations of malicious email behavior back into the reputation graph.
examples:
- key_count: 23
  name: Api Email Reputation Details Example
  slug: api-email-reputation-details-example
- key_count: 6
  name: Api Email Reputation Example
  slug: api-email-reputation-example
- key_count: 5
  name: Api Report Request Example
  slug: api-report-request-example
- key_count: 2
  name: Api Report Response Example
  slug: api-report-response-example
finops:
- has_sources: true
  method: derived
  name: EmailRep Finops
  primary_unit: ''
  service_category: ''
  slug: emailrep-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/emailrep.png
json_schemas:
- name: EmailReputationDetails
  property_count: 23
  slug: api-email-reputation-details
- name: EmailReputation
  property_count: 6
  slug: api-email-reputation
- name: ReportRequest
  property_count: 5
  slug: api-report-request
- name: ReportResponse
  property_count: 2
  slug: api-report-response
json_structures:
- name: Api Email Reputation Details Structure
  property_count: 23
  slug: api-email-reputation-details-structure
- name: Api Email Reputation Structure
  property_count: 6
  slug: api-email-reputation-structure
- name: Api Report Request Structure
  property_count: 5
  slug: api-report-request-structure
- name: Api Report Response Structure
  property_count: 2
  slug: api-report-response-structure
jsonld:
- class_count: 4
  name: Emailrep Api Context
  property_count: 35
  slug: emailrep-api-context
layout: provider
mcp_servers:
- description: Remote MCP server at docs.sublime.security over HTTP; 6 tools listed.
  name: Sublime Security documentation MCP server (exposes the EmailRep Alpha API spec)
  slug: sublime-security-docs
modified: '2026-08-13'
name: EmailRep
nav: Providers
network: true
overview: 'EmailRep publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 19 APIs, including Bin Explode API, DLP release requests API, Email Bombs API, and 16 more. Tagged areas include Security, Email, Email Reputation, Threat Intelligence, and Phishing.


  The EmailRep catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  EmailRep''s developer surface includes authentication, documentation, API reference, getting-started guide, signup flow, pricing, engineering blog, and 57 more developer resources.'
plans:
- name: EmailRep Plans Pricing
  plan_count: 3
  slug: emailrep-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 5
  name: EmailRep Rate Limits
  slug: emailrep-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: EmailRep — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: emailrep-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: EmailRep API Rules
  rule_count: 47
  severity_counts:
    error: 17
    hint: 0
    info: 3
    warn: 27
  slug: emailrep-spectral-rules
score:
  band: strong
  composite: 58.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.68
      facet: regulatory
      mean: 15.1
      score: 19.6
      weight: 0.15
    - against: peer mean
      contribution: 2.07
      facet: upsert
      mean: 7.06
      score: 27.8
      weight: 0.1
    base: 55.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.27
  coverage:
    artifact_dirs: 36
    catalog_earned: 73.0
    catalog_earned_first_party: 24.0
    catalog_gap: 42.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 50.0
    contract_governance: 31.8
    contract_quality: 66.2
    developer_ergonomics: 70.8
    discoverability: 66.7
    operational_transparency: 33.3
  previous_composite: 58.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 3
      marker_coverage: 87.0
      total: 23
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.6
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 27.8
screenshot: https://apis.io/screenshots/emailrep/emailrep-2026-06-20T180624.png
security:
- kind: authentication
  name: EmailRep Authentication
  slug: emailrep-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: EmailRep Domain Security
  slug: emailrep-domain-security
  summary_line: TLSv1.2 · DMARC
- kind: trust-center
  name: EmailRep Trust Center
  slug: emailrep-trust-center
  summary_line: trust center published
skill_count: 3
skills:
- name: Report a malicious sender to EmailRep
  slug: emailrep-report-malicious-sender
- name: Screen an inbound sender with EmailRep
  slug: emailrep-screen-inbound-sender
- name: Verify an address before reporting it to EmailRep
  slug: emailrep-verify-before-report
slug: emailrep
tags:
- Security
- Email
- Email Reputation
- Threat Intelligence
- Phishing
- Fraud Prevention
- Anti-Abuse
- Deliverability
- Risk Scoring
- Public APIs
website: https://emailrep.io
---
