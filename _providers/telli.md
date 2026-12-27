---
access_model:
  confidence: high
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 59.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 19
  human_in_the_loop: 0
  name: telli Agentic Access
  operation_count: 34
  slug: telli-agentic-access
  summary_line: 34 operations · 19 acting
api_count: 2
apis:
- description: Remote Model Context Protocol server that lets Claude, ChatGPT, Cursor, Codex and other AI tools look up and change agents, calls, contacts, workflows, knowledge bases, analytics and settings in a tel
  name: telli MCP Server
  slug: telli-mcp
- baseURL: https://api.telli.com
  baseurl_source: declared
  description: The Account API from telli, for account.
  name: telli Account API
  slug: telli-account-api
- baseURL: https://api.telli.com
  baseurl_source: declared
  description: The Add Contact API from telli, for add contact.
  name: telli Add Contact API
  slug: telli-add-contact-api
- baseURL: https://api.telli.com
  baseurl_source: declared
  description: The Add Contacts Batch API from telli, for add contacts batch.
  name: telli Add Contacts Batch API
  slug: telli-add-contacts-batch-api
- baseURL: https://api.telli.com
  baseurl_source: declared
  description: The Agents API from telli, for agents.
  name: telli Agents API
  slug: telli-agents-api
- baseURL: https://api.telli.com
  baseurl_source: declared
  description: The Contacts API from telli, for contacts.
  name: telli Contacts API
  slug: telli-contacts-api
- baseURL: https://api.telli.com
  baseurl_source: declared
  description: The Delete Contact API from telli, for delete contact.
  name: telli Delete Contact API
  slug: telli-delete-contact-api
- baseURL: https://api.telli.com
  baseurl_source: declared
  description: The External API from telli, for external.
  name: telli External API
  slug: telli-external-api
- baseURL: https://api.telli.com
  baseurl_source: declared
  description: The Get Call API from telli, for get call.
  name: telli Get Call API
  slug: telli-get-call-api
- baseURL: https://api.telli.com
  baseurl_source: declared
  description: The Get Contact API from telli, for get contact.
  name: telli Get Contact API
  slug: telli-get-contact-api
- baseURL: https://api.telli.com
  baseurl_source: declared
  description: The Get Contact By External Id API from telli, for get contact by external id.
  name: telli Get Contact By External Id API
  slug: telli-get-contact-by-external-id-api
- baseURL: https://api.telli.com
  baseurl_source: declared
  description: The Get Contacts Batch API from telli, for get contacts batch.
  name: telli Get Contacts Batch API
  slug: telli-get-contacts-batch-api
- baseURL: https://api.telli.com
  baseurl_source: declared
  description: The Initiate Call API from telli, for initiate call.
  name: telli Initiate Call API
  slug: telli-initiate-call-api
- baseURL: https://api.telli.com
  baseurl_source: declared
  description: The List Calls API from telli, for list calls.
  name: telli List Calls API
  slug: telli-list-calls-api
- baseURL: https://api.telli.com
  baseurl_source: declared
  description: The Phone Numbers API from telli, for phone numbers.
  name: telli Phone Numbers API
  slug: telli-phone-numbers-api
- baseURL: https://api.telli.com
  baseurl_source: declared
  description: The Properties API from telli, for properties.
  name: telli Properties API
  slug: telli-properties-api
- baseURL: https://api.telli.com
  baseurl_source: declared
  description: The Remove From Auto Dialer API from telli, for remove from auto dialer.
  name: telli Remove From Auto Dialer API
  slug: telli-remove-from-auto-dialer-api
- baseURL: https://api.telli.com
  baseurl_source: declared
  description: The Remove From Auto Dialer Batch API from telli, for remove from auto dialer batch.
  name: telli Remove From Auto Dialer Batch API
  slug: telli-remove-from-auto-dialer-batch-api
- baseURL: https://api.telli.com
  baseurl_source: declared
  description: The Schedule Call API from telli, for schedule call.
  name: telli Schedule Call API
  slug: telli-schedule-call-api
- baseURL: https://api.telli.com
  baseurl_source: declared
  description: The Schedule Calls Batch API from telli, for schedule calls batch.
  name: telli Schedule Calls Batch API
  slug: telli-schedule-calls-batch-api
- baseURL: https://api.telli.com
  baseurl_source: declared
  description: The Update Contact API from telli, for update contact.
  name: telli Update Contact API
  slug: telli-update-contact-api
- baseURL: https://api.telli.com
  baseurl_source: declared
  description: The Update Contacts Batch API from telli, for update contacts batch.
  name: telli Update Contacts Batch API
  slug: telli-update-contacts-batch-api
- baseURL: https://api.telli.com
  baseurl_source: declared
  description: The Verify Api Key API from telli, for verify api key.
  name: telli Verify Api Key API
  slug: telli-verify-api-key-api
artifact_total: 38
asyncapis:
- description: ''
  name: Telli Webhooks
  slug: telli-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/telli/agentic-access/telli-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/telli-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/telli/rate-limits/telli-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/telli-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/telli/plans/telli-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/telli-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/telli/rules/telli-rules.yml
  title: ''
  type: Spectral
  url: rules/telli-rules.yml
- group: design
  href: https://artifacts.apis.io/telli/json-ld/telli-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/telli-context.jsonld
- group: design
  href: https://artifacts.apis.io/telli/vocabulary/telli-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/telli-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/telli/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/telli/asyncapi/telli-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/telli-webhooks.yml
- group: design
  href: https://artifacts.apis.io/telli/data-model/telli-data-model.yml
  title: ''
  type: DataModel
  url: data-model/telli-data-model.yml
- group: operate
  href: https://artifacts.apis.io/telli/changelog/telli-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/telli-changelog.yml
- group: design
  href: https://artifacts.apis.io/telli/conventions/telli-conventions.yml
  title: ''
  type: Conventions
  url: conventions/telli-conventions.yml
- group: start
  href: https://artifacts.apis.io/telli/sandbox/telli-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/telli-sandbox.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.telli.com
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.telli.com/v2-migration-guide.md
- group: operate
  title: ''
  type: StatusPage
  url: https://status.telli.com/
- group: design
  href: https://artifacts.apis.io/telli/lifecycle/telli-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/telli-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/telli/errors/telli-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/telli-problem-types.yml
- group: design
  href: https://artifacts.apis.io/telli/conformance/telli-conformance.yml
  title: ''
  type: Conformance
  url: conformance/telli-conformance.yml
- group: other
  href: https://artifacts.apis.io/telli/overlays/telli-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/telli-v1-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/telli/llms/telli-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/telli-llms.txt
- group: other
  href: https://artifacts.apis.io/telli/a2a/telli-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/telli-a2a.yml
- group: build
  href: https://artifacts.apis.io/telli/mcp/telli-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/telli-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/telli/well-known/telli-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/telli-app-security.txt
- group: agent
  href: https://artifacts.apis.io/telli/well-known/telli-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/telli-well-known.yml
- group: other
  href: https://artifacts.apis.io/telli/hosts/telli-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/telli-hosts.yml
- group: build
  href: https://artifacts.apis.io/telli/integrations/telli-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/telli-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/telli/vendors/telli-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/telli-vendors.yml
- group: build
  href: https://artifacts.apis.io/telli/packages/telli-packages.yml
  title: ''
  type: SDKs
  url: packages/telli-packages.yml
- group: build
  href: https://artifacts.apis.io/telli/packages/telli-packages.yml
  title: ''
  type: Packages
  url: packages/telli-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://www.telli.com/security
- group: auth
  href: https://artifacts.apis.io/telli/authentication/telli-authentication.yml
  title: ''
  type: Authentication
  url: authentication/telli-authentication.yml
- group: auth
  href: https://artifacts.apis.io/telli/security/telli-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/telli-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/telli/security/telli-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/telli-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.telli.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.telli.com
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.telli.com/en/get-started
- group: docs
  title: ''
  type: APIReference
  url: https://docs.telli.com/api-getting-started
- group: commercial
  title: ''
  type: Pricing
  url: https://www.telli.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://help.telli.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://trust.telli.com/resources?s=elmconw189zh0t55k8494q&name=terms-of-service-en
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.telli.com/data-privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/telli-ai
- group: start
  title: ''
  type: Login
  url: https://app.telli.com
- group: company
  title: ''
  type: Newsroom
  url: https://www.telli.com/resources?tab=Press
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.telli.com/changelog
- group: build
  title: ''
  type: Integrations
  url: https://www.telli.com/integrations
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tellitechnologies/
- group: other
  title: ''
  type: X
  url: https://x.com/tellicom
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UCcAqn8RFu8fx8bfhuEYOH3A
- group: other
  title: ''
  type: Subprocessors
  url: https://trust.telli.com/subprocessors
- group: other
  title: ''
  type: AITransparency
  url: https://www.telli.com/data-privacy
created: '2026-12-24'
description: telli (telli technologies GmbH, Berlin) builds AI agents that resolve customer interactions end to end across voice, chat, SMS and WhatsApp. Teams build, test and publish multilingual agents, connect CRMs such as Salesforce and HubSpot and calendars, and automate follow-up with workflows. Developers integrate through the telli REST API (V2 contacts, contact properties and agents; V1 calls, phone numbers and batch contact operations), Svix-delivered webhooks for call, chat and dialer events, and a remote OAuth-protected MCP server for AI tools.
image: https://www.telli.com/images/og-home.jpg
json_schemas:
- name: Contact
  property_count: 9
  slug: telli-contact
- name: PhoneNumber
  property_count: 7
  slug: telli-phone-number
jsonld:
- class_count: 3
  name: Telli Context
  property_count: 17
  slug: telli-context
layout: provider
mcp_servers:
- description: Official remote MCP server that lets AI tools such as Claude, ChatGPT, Cursor, Codex and Claude Code look up and change agents, calls, contacts, workflows, knowledge bases, analytics, simulations, tel
  name: telli MCP server
  slug: telli-mcp-server
modified: '2026-12-24'
name: telli
nav: Providers
network: true
overview: 'telli publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 23 APIs, including Account API, Add Contact API, Add Contacts Batch API, and 20 more. Tagged areas include AI Agents, Voice AI, Customer Experience, Conversational AI, and CRM Integration.


  The telli catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  telli''s developer surface includes changelog, sandbox, authentication, documentation, getting-started guide, API reference, pricing, and 44 more developer resources.'
plans:
- name: telli Plans Pricing
  plan_count: 1
  slug: telli-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 4
  name: telli Rate Limits
  slug: telli-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: telli API Rules
  rule_count: 46
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 7
  slug: telli-rules
score:
  band: strong
  composite: 65.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 17.9
      score: 34.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 63.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.42
  coverage:
    artifact_dirs: 30
    catalog_earned: 76.2
    catalog_earned_first_party: 20.0
    catalog_gap: 38.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 57.4
    contract_governance: 22.0
    contract_quality: 74.7
    developer_ergonomics: 59.9
    discoverability: 76.7
    operational_transparency: 85.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 22
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 34.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: telli Authentication
  slug: telli-authentication
  summary_line: apiKey/http/oauth2 · 3 schemes
- kind: domain-security
  name: telli Domain Security
  slug: telli-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: telli Trust Center
  slug: telli-trust-center
  summary_line: SOC 2 Type II, ISO/IEC 27001:2022, HIPAA, GDPR, Digital Operational Resilience Act (DORA)
skill_count: 3
skills:
- name: telli-define-contact-properties
  slug: telli-define-contact-properties
  url: https://artifacts.apis.io/telli/skills/telli-define-contact-properties.md
- name: telli-inspect-agents
  slug: telli-inspect-agents
  url: https://artifacts.apis.io/telli/skills/telli-inspect-agents.md
- name: telli-manage-contacts
  slug: telli-manage-contacts
  url: https://artifacts.apis.io/telli/skills/telli-manage-contacts.md
slug: telli
tags:
- AI Agents
- Voice AI
- Customer Experience
- Conversational AI
- CRM Integration
- Call Automation
- MCP
website: https://www.telli.com/
---
