---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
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
  score: 47.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 20
  human_in_the_loop: 0
  name: Saturn Agentic Access
  operation_count: 31
  slug: saturnos-com-agentic-access
  summary_line: 31 operations · 20 acting
api_count: 1
apis:
- baseURL: https://<provided-by-saturn>
  baseurl_source: declared
  description: The accounts API from Saturn, for accounts.
  name: Saturn Accounts API
  slug: saturnos-com-accounts-api
- baseURL: https://<provided-by-saturn>
  baseurl_source: declared
  description: The contacts API from Saturn, for contacts.
  name: Saturn Contacts API
  slug: saturnos-com-contacts-api
- baseURL: https://<provided-by-saturn>
  baseurl_source: declared
  description: The employees API from Saturn, for employees.
  name: Saturn Employees API
  slug: saturnos-com-employees-api
- baseURL: https://<provided-by-saturn>
  baseurl_source: declared
  description: The meetingNotes API from Saturn, for meetingnotes.
  name: Saturn Meeting Notes API
  slug: saturnos-com-meetingnotes-api
- baseURL: https://<provided-by-saturn>
  baseurl_source: declared
  description: The webhooks API from Saturn, for webhooks.
  name: Saturn Webhooks API
  slug: saturnos-com-webhooks-api
artifact_total: 23
common:
- group: agent
  href: https://artifacts.apis.io/saturnos-com/agentic-access/saturnos-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/saturnos-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/saturnos-com/rate-limits/saturnos-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/saturnos-com-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/saturnos-com/rules/saturnos-com-rules.yml
  title: ''
  type: Spectral
  url: rules/saturnos-com-rules.yml
- group: design
  href: https://artifacts.apis.io/saturnos-com/json-ld/saturnos-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/saturnos-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/saturnos-com/vocabulary/saturnos-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/saturnos-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/saturnos-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/saturnos-com/data-model/saturnos-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/saturnos-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/saturnos-com/conventions/saturnos-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/saturnos-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/saturnos-com/conventions/saturnos-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/saturnos-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/saturnos-com/lifecycle/saturnos-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/saturnos-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/saturnos-com/errors/saturnos-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/saturnos-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/saturnos-com/conformance/saturnos-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/saturnos-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/saturnos-com/overlays/saturnos-com-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/saturnos-com-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/saturnos-com/llms/saturnos-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/saturnos-com-llms.txt
- group: build
  href: https://artifacts.apis.io/saturnos-com/mcp/saturnos-com-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/saturnos-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/saturnos-com/mcp/saturnos-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/saturnos-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/saturnos-com/well-known/saturnos-com-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/saturnos-com-help-security.txt
- group: auth
  href: https://artifacts.apis.io/saturnos-com/well-known/saturnos-com-developer-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/saturnos-com-developer-security.txt
- group: agent
  href: https://artifacts.apis.io/saturnos-com/well-known/saturnos-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/saturnos-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/saturnos-com/hosts/saturnos-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/saturnos-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/saturnos-com/integrations/saturnos-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/saturnos-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/saturnos-com/vendors/saturnos-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/saturnos-com-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://help.saturnos.com/en/collections/1451581-capture-suite
- group: auth
  href: https://artifacts.apis.io/saturnos-com/authentication/saturnos-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/saturnos-com-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.saturnos.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.saturnos.com/partner
- group: docs
  title: ''
  type: Documentation
  url: https://developer.saturnos.com/partner
- group: docs
  title: ''
  type: APIReference
  url: https://developer.saturnos.com/partner/accounts
- group: operate
  title: ''
  type: Support
  url: https://help.saturnos.com/en/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.saturnos.com/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.saturnos.com/
- group: auth
  title: ''
  type: Security
  url: https://www.saturnos.com/security/
- group: auth
  title: ''
  type: Compliance
  url: https://www.saturnos.com/compliance/
- group: company
  title: ''
  type: Newsroom
  url: https://www.saturnos.com/press/
- group: start
  title: ''
  type: Login
  url: https://secure.saturnos.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.saturnos.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.saturnos.com/legal/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.saturnos.com/legal/privacy
- group: auth
  href: https://artifacts.apis.io/saturnos-com/security/saturnos-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/saturnos-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/saturnos-com/security/saturnos-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/saturnos-com-domain-security.yml
created: '2026-12-23'
description: 'Saturn (Saturn Fintech Ltd) builds AI software for UK financial advice firms: Capture Suite records and transcribes client meetings from Teams, Zoom and the CoPlanner app, drafts meeting notes, fact finds and suitability letters, and pushes approved records to adviser CRMs such as Xplan, Plannr and Intelliflo, while FirmCore automates the work around advice. Its Partner API lets firms integrate their own systems with Saturn''s accounts, contacts, employees, adviser assignments, meeting notes and fact finds, and subscribe to signed webhooks. Backed by Y Combinator.'
image: https://www.saturnos.com/icon.svg
json_schemas:
- name: Accounts_List accounts_Response_200
  property_count: 4
  slug: saturnos-com-accounts-list-accounts-response-200
- name: Contacts_List contacts_Response_200
  property_count: 4
  slug: saturnos-com-contacts-list-contacts-response-200
- name: Employees_Get client manager assignments_Response_200
  property_count: 3
  slug: saturnos-com-employees-get-client-manager-assignments-response-200
- name: Employees_List employees_Response_200
  property_count: 4
  slug: saturnos-com-employees-list-employees-response-200
- name: Meeting notes_Get Meeting Artifacts_Response_200
  property_count: 3
  slug: saturnos-com-meeting-notes-get-meeting-artifacts-response-200
- name: Meeting notes_List meeting notes_Response_200
  property_count: 4
  slug: saturnos-com-meeting-notes-list-meeting-notes-response-200
jsonld:
- class_count: 42
  name: Saturnos Com Context
  property_count: 44
  slug: saturnos-com-context
layout: provider
mcp_servers:
- description: Saturn advertises an MCP server for its developer documentation in llms.txt and on every docs page ("For AI client integration (Claude Code, Cursor, etc.), connect to the MCP server at https://develop
  name: Saturn developer docs MCP server
  slug: saturn-developer-docs-mcp-server
modified: '2026-12-23'
name: Saturn
nav: Providers
network: true
overview: 'Saturn publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Accounts API, Contacts API, Employees API, and 2 more. Tagged areas include Company, Financial Advice, Wealth Management, Artificial Intelligence, and Meeting Notes.


  The Saturn catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Saturn''s developer surface includes getting-started guide, authentication, documentation, API reference, support, and 35 more developer resources.'
plans:
- name: Saturn Plans Pricing
  plan_count: 0
  slug: saturnos-com-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 1
  name: Saturn Rate Limits
  slug: saturnos-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Saturn API Rules
  rule_count: 52
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 3
  slug: saturnos-com-rules
score:
  band: strong
  composite: 54.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.28
      facet: regulatory
      mean: 15.1
      score: 30.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.73
  coverage:
    artifact_dirs: 25
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 40.4
    contract_governance: 22.0
    contract_quality: 68.6
    developer_ergonomics: 55.2
    discoverability: 86.7
    operational_transparency: 42.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 5
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Saturn Authentication
  slug: saturnos-com-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Saturn Domain Security
  slug: saturnos-com-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Saturn Trust Center
  slug: saturnos-com-trust-center
  summary_line: SOC 2 Type II, ISO 27001:2022, UK Cyber Essentials 3.3, UK GDPR
skill_count: 3
skills:
- name: saturn-collect-meeting-outputs
  slug: saturnos-com-collect-meeting-outputs
  url: https://artifacts.apis.io/saturnos-com/skills/saturnos-com-collect-meeting-outputs.md
- name: saturn-manage-adviser-assignments
  slug: saturnos-com-manage-adviser-assignments
  url: https://artifacts.apis.io/saturnos-com/skills/saturnos-com-manage-adviser-assignments.md
- name: saturn-sync-client-accounts
  slug: saturnos-com-sync-client-accounts
  url: https://artifacts.apis.io/saturnos-com/skills/saturnos-com-sync-client-accounts.md
slug: saturnos-com
tags:
- Company
- Financial Advice
- Wealth Management
- Artificial Intelligence
- Meeting Notes
- Fintech
- CRM
- United Kingdom
website: https://www.saturnos.com/
---
