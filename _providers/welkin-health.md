---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 31.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.live.welkincloud.io
  baseurl_source: declared
  description: The Welkin Health REST API covers integrations with the Welkin care management platform, from authentication and patient management to assessments, communications (calls, SMS, email, chat), care plans
  name: Welkin Health API
  slug: welkin-health-api
artifact_total: 20
asyncapis:
- description: ''
  name: Welkin Health Webhooks
  slug: welkin-health-webhooks
common:
- group: operate
  href: https://artifacts.apis.io/welkin-health/rate-limits/welkin-health-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/welkin-health-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/welkin-health/plans/welkin-health-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/welkin-health-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/welkin-health/rules/welkin-health-rules.yml
  title: ''
  type: Spectral
  url: rules/welkin-health-rules.yml
- group: design
  href: https://artifacts.apis.io/welkin-health/json-ld/welkin-health-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/welkin-health-context.jsonld
- group: design
  href: https://artifacts.apis.io/welkin-health/vocabulary/welkin-health-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/welkin-health-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/welkin-health/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/welkin-health/asyncapi/welkin-health-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/welkin-health-webhooks.yml
- group: design
  href: https://artifacts.apis.io/welkin-health/data-model/welkin-health-data-model.yml
  title: ''
  type: DataModel
  url: data-model/welkin-health-data-model.yml
- group: operate
  href: https://artifacts.apis.io/welkin-health/changelog/welkin-health-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/welkin-health-changelog.yml
- group: design
  href: https://artifacts.apis.io/welkin-health/conventions/welkin-health-conventions.yml
  title: ''
  type: Conventions
  url: conventions/welkin-health-conventions.yml
- group: start
  href: https://artifacts.apis.io/welkin-health/sandbox/welkin-health-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/welkin-health-sandbox.yml
- group: auth
  title: ''
  type: Compliance
  url: https://security.welkinhealth.com/
- group: auth
  href: https://artifacts.apis.io/welkin-health/authentication/welkin-health-authentication.yml
  title: ''
  type: Authentication
  url: authentication/welkin-health-authentication.yml
- group: operate
  href: https://artifacts.apis.io/welkin-health/lifecycle/welkin-health-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/welkin-health-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/welkin-health/lifecycle/welkin-health-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/welkin-health-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/welkin-health/conformance/welkin-health-conformance.yml
  title: ''
  type: Conformance
  url: conformance/welkin-health-conformance.yml
- group: other
  href: https://artifacts.apis.io/welkin-health/overlays/welkin-health-openapi-generated-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/welkin-health-openapi-generated-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/welkin-health/llms/welkin-health-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/welkin-health-llms.txt
- group: build
  href: https://artifacts.apis.io/welkin-health/mcp/welkin-health-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/welkin-health-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/welkin-health/mcp/welkin-health-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/welkin-health-mcp.yml
- group: agent
  href: https://artifacts.apis.io/welkin-health/well-known/welkin-health-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/welkin-health-well-known.yml
- group: other
  href: https://artifacts.apis.io/welkin-health/hosts/welkin-health-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/welkin-health-hosts.yml
- group: build
  href: https://artifacts.apis.io/welkin-health/integrations/welkin-health-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/welkin-health-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/welkin-health/vendors/welkin-health-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/welkin-health-vendors.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.welkinhealth.com\
- group: auth
  href: https://artifacts.apis.io/welkin-health/security/welkin-health-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/welkin-health-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/welkin-health/security/welkin-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/welkin-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://welkinhealth.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.welkinhealth.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.welkinhealth.com/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.welkinhealth.com/getting-started/getting-started
- group: operate
  title: ''
  type: Support
  url: https://docs.welkinhealth.com/support
- group: operate
  title: ''
  type: HelpCenter
  url: https://docs.welkinhealth.com/help-center
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.welkinhealth.com/release-notes
- group: company
  title: ''
  type: Blog
  url: https://welkinhealth.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://welkinhealth.com/pricing/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/welkinhealth
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/welikan/workspace/public-welkinhealth-api/collection/17392652-1923eb91-b82e-4d5f-845a-f5bd1c750481
- group: commercial
  title: ''
  type: TermsOfService
  url: https://welkinhealth.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://welkinhealth.com/privacy/
- group: agent
  title: ''
  type: LLMsTxt
  url: https://docs.welkinhealth.com/llms.txt
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/welkinhealth
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/welkin-health/
created: '2026-12-25'
description: Welkin Health is a configurable care management platform for healthcare organizations that coordinate complex, ongoing care. It gives care teams a unified workspace to manage patients, communicate securely across channels, run telehealth and remote patient monitoring programs, track clinical outcomes and automate repetitive workflows with codeless care program design. The platform is API-first, with a developer guide and REST APIs documented on its GitBook knowledge base and a public Postman collection for building integrations.
image: https://welkinhealth.com/wp-content/uploads/2021/02/welkin-logo-250.jpg
json_schemas:
- name: GetTenantnameInstancenameFilesFileidResponse
  property_count: 7
  slug: welkin-health-get-tenantname-instancename-files-fileid-response
- name: GetTenantnameInstancenameInvoiceInvoicesInvoiceidResponse
  property_count: 13
  slug: welkin-health-get-tenantname-instancename-invoice-invoices-invoiceid-response
- name: GetTenantnameInstancenameUnrecognizedPatientsEmailsUuidRespo
  property_count: 7
  slug: welkin-health-get-tenantname-instancename-unrecognized-patients-emails-uuid-respo
- name: GetTenantnameInstancenameUnrecognizedPatientsSmsResponse
  property_count: 7
  slug: welkin-health-get-tenantname-instancename-unrecognized-patients-sms-response
- name: GetTenantnameInstancenameUnrecognizedPatientsSmsUuidAttachme
  property_count: 7
  slug: welkin-health-get-tenantname-instancename-unrecognized-patients-sms-uuid-attachme
- name: GetTenantnameInstancenameUnrecognizedPatientsSmsUuidResponse
  property_count: 7
  slug: welkin-health-get-tenantname-instancename-unrecognized-patients-sms-uuid-response
jsonld:
- class_count: 18
  name: Welkin Health Context
  property_count: 40
  slug: welkin-health-context
layout: provider
mcp_servers:
- description: Welkin Health's documentation site (GitBook, docs.welkinhealth.com) advertises a remote MCP server in its own llms.txt ("Agents can also search and read this documentation through its MCP server"). It
  name: Welkin Health Knowledge Base Docs MCP Server
  slug: welkin-health-knowledge-base-docs-mcp-server
modified: '2026-12-25'
name: Welkin Health
nav: Providers
network: true
overview: 'Welkin Health is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Care Management, Telehealth, and Remote Patient Monitoring.


  The Welkin Health catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Welkin Health''s developer surface includes changelog, sandbox, authentication, documentation, API reference, getting-started guide, support, and 36 more developer resources.'
plans:
- name: Welkin Health Plans Pricing
  plan_count: 2
  slug: welkin-health-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 2
  name: Welkin Health Rate Limits
  slug: welkin-health-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Welkin Health API Rules
  rule_count: 53
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 1
  slug: welkin-health-rules
scopes:
- name: Welkin Health Scopes
  scope_count: 0
  slug: welkin-health-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: strong
  composite: 54.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.26
      facet: regulatory
      mean: 12.1
      score: 27.2
      weight: 0.15
    base: 52.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.4
  coverage:
    artifact_dirs: 28
    catalog_earned: 78.8
    catalog_earned_first_party: 16.0
    catalog_gap: 36.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 55.3
    contract_governance: 35.6
    contract_quality: 34.6
    developer_ergonomics: 69.2
    discoverability: 75.0
    operational_transparency: 52.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: tags
    regime: Health
    regime_id: health
    score: 27.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Welkin Health Authentication
  slug: welkin-health-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Welkin Health Domain Security
  slug: welkin-health-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Welkin Health Trust Center
  slug: welkin-health-trust-center
  summary_line: SOC 2, HIPAA, GDPR
skill_count: 3
skills:
- name: manage-email-drafts
  slug: welkin-health-manage-email-drafts
  url: https://artifacts.apis.io/welkin-health/skills/welkin-health-manage-email-drafts.md
- name: review-patient-invoices
  slug: welkin-health-review-patient-invoices
  url: https://artifacts.apis.io/welkin-health/skills/welkin-health-review-patient-invoices.md
- name: triage-unrecognized-messages
  slug: welkin-health-triage-unrecognized-messages
  url: https://artifacts.apis.io/welkin-health/skills/welkin-health-triage-unrecognized-messages.md
slug: welkin-health
tags:
- Company
- Healthcare
- Care Management
- Telehealth
- Remote Patient Monitoring
- Patient Engagement
- Digital Health
website: https://welkinhealth.com/
---
