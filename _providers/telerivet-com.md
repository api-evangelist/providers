---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 52.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 90
  human_in_the_loop: 2
  name: Telerivet Agentic Access
  operation_count: 173
  slug: telerivet-com-agentic-access
  summary_line: 173 operations · 90 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.telerivet.com
  baseurl_source: declared
  description: Airtime transactions record mobile airtime/data top-ups sent to contacts.
  name: Telerivet Airtime Transaction API
  slug: telerivet-com-airtimetransaction-api
- baseURL: https://api.telerivet.com
  baseurl_source: declared
  description: The Campaign API from Telerivet — 4 operation(s) for campaign.
  name: Telerivet Campaign API
  slug: telerivet-com-campaign-api
- baseURL: https://api.telerivet.com
  baseurl_source: declared
  description: Contacts represent people you communicate with. Each contact has a phone number and can store custom variables.
  name: Telerivet Contact API
  slug: telerivet-com-contact-api
- baseURL: https://api.telerivet.com
  baseurl_source: declared
  description: The Dashboard API from Telerivet — 5 operation(s) for dashboard.
  name: Telerivet Dashboard API
  slug: telerivet-com-dashboard-api
- baseURL: https://api.telerivet.com
  baseurl_source: declared
  description: Data tables store structured data that can be queried and updated via the API or automation rules.
  name: Telerivet Data Table API
  slug: telerivet-com-datatable-api
- baseURL: https://api.telerivet.com
  baseurl_source: declared
  description: Groups are collections of contacts used for organizing and bulk messaging.
  name: Telerivet Group API
  slug: telerivet-com-group-api
- baseURL: https://api.telerivet.com
  baseurl_source: declared
  description: Labels categorize and organize messages for filtering and reporting.
  name: Telerivet Label API
  slug: telerivet-com-label-api
- baseURL: https://api.telerivet.com
  baseurl_source: declared
  description: Messages are SMS, MMS, voice calls, or other communications sent or received through Telerivet.
  name: Telerivet Message API
  slug: telerivet-com-message-api
- baseURL: https://api.telerivet.com
  baseurl_source: declared
  description: The MessageTemplate API from Telerivet — 2 operation(s) for messagetemplate.
  name: Telerivet Message Template API
  slug: telerivet-com-messagetemplate-api
- baseURL: https://api.telerivet.com
  baseurl_source: declared
  description: Organizations group multiple projects under a single billing account.
  name: Telerivet Organization API
  slug: telerivet-com-organization-api
- baseURL: https://api.telerivet.com
  baseurl_source: declared
  description: Phones (basic routes) are channels for sending/receiving messages via specific providers or phone numbers.
  name: Telerivet Phone API
  slug: telerivet-com-phone-api
- baseURL: https://api.telerivet.com
  baseurl_source: declared
  description: Projects are workspaces that contain contacts, messages, and automation rules. Most API operations require a project_id.
  name: Telerivet Project API
  slug: telerivet-com-project-api
- baseURL: https://api.telerivet.com
  baseurl_source: declared
  description: Scheduled messages are queued to be sent at a future time.
  name: Telerivet Scheduled Message API
  slug: telerivet-com-scheduledmessage-api
- baseURL: https://api.telerivet.com
  baseurl_source: declared
  description: Services are automation rules that trigger actions when messages are received or other events occur.
  name: Telerivet Service API
  slug: telerivet-com-service-api
- baseURL: https://api.telerivet.com
  baseurl_source: declared
  description: The Solution API from Telerivet — 2 operation(s) for solution.
  name: Telerivet Solution API
  slug: telerivet-com-solution-api
- baseURL: https://api.telerivet.com
  baseurl_source: declared
  description: The StoredFile API from Telerivet — 2 operation(s) for storedfile.
  name: Telerivet Stored File API
  slug: telerivet-com-storedfile-api
- baseURL: https://api.telerivet.com
  baseurl_source: declared
  description: Tasks represent background operations like imports, exports, or bulk updates.
  name: Telerivet Task API
  slug: telerivet-com-task-api
- baseURL: https://api.telerivet.com
  baseurl_source: declared
  description: The Webhook API from Telerivet — 2 operation(s) for webhook.
  name: Telerivet Webhook API
  slug: telerivet-com-webhook-api
- baseURL: https://api.telerivet.com
  baseurl_source: declared
  description: Webhooks are HTTP POST requests that Telerivet sends to YOUR server when events occur. Unlike the REST API (where you call Telerivet), webhooks allow Telerivet to notify you of events in real-time. Co
  name: Telerivet Webhooks API
  slug: telerivet-com-webhooks-api
artifact_total: 34
asyncapis:
- description: ''
  name: Telerivet Com Webhooks
  slug: telerivet-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/telerivet-com/capabilities/telerivet-com-capability-edges.yml
  title: Telerivet Business Capability Map
  type: CapabilityMap
  url: capabilities/telerivet-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/telerivet-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/telerivet-com/agentic-access/telerivet-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/telerivet-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/telerivet-com/rules/telerivet-com-rules.yml
  title: ''
  type: Spectral
  url: rules/telerivet-com-rules.yml
- group: design
  href: https://artifacts.apis.io/telerivet-com/json-ld/telerivet-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/telerivet-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/telerivet-com/vocabulary/telerivet-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/telerivet-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/telerivet-com/asyncapi/telerivet-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/telerivet-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/telerivet-com/data-model/telerivet-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/telerivet-com-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.telerivet.com/security
- group: auth
  title: ''
  type: Security
  url: https://telerivet.com/security
- group: design
  href: https://artifacts.apis.io/telerivet-com/errors/telerivet-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/telerivet-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/telerivet-com/conformance/telerivet-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/telerivet-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/telerivet-com/llms/telerivet-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/telerivet-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/telerivet-com/well-known/telerivet-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/telerivet-com-security.txt
- group: auth
  href: https://artifacts.apis.io/telerivet-com/well-known/telerivet-com-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/telerivet-com-app-security.txt
- group: agent
  href: https://artifacts.apis.io/telerivet-com/well-known/telerivet-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/telerivet-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/telerivet-com/hosts/telerivet-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/telerivet-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/telerivet-com/vendors/telerivet-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/telerivet-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/telerivet-com/packages/telerivet-com-packages.yml
  title: ''
  type: SDKs
  url: packages/telerivet-com-packages.yml
- group: build
  href: https://artifacts.apis.io/telerivet-com/packages/telerivet-com-packages.yml
  title: ''
  type: Packages
  url: packages/telerivet-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.telerivet.com/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://status.telerivet.com
- group: start
  title: ''
  type: SignUp
  url: https://telerivet.com/register
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.telerivet.com/privacy?hsLang=en
- group: commercial
  title: ''
  type: Pricing
  url: https://app.telerivet.com/Pricing
- group: company
  title: ''
  type: Newsroom
  url: https://app.telerivet.com/solutions/media
- group: company
  title: ''
  type: Blog
  url: https://app.telerivet.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Telerivet
- group: auth
  href: https://artifacts.apis.io/telerivet-com/scopes/telerivet-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/telerivet-com-scopes.yml
- group: auth
  href: https://artifacts.apis.io/telerivet-com/authentication/telerivet-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/telerivet-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/telerivet-com/security/telerivet-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/telerivet-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/telerivet-com/security/telerivet-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/telerivet-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/telerivet-com/security/telerivet-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/telerivet-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://telerivet.com/
created: '2026-11-26'
description: Telerivet provides a global mobile messaging platform that enables organizations to reach customers, employees, and communities via SMS, WhatsApp, Viber, voice, USSD, and more. Trusted by enterprises, governments, NGOs, and universities across 150+ countries, it offers a cloud platform for programmable communication, AI‑connected services, and extensive channel integrations, supporting both outbound and inbound messaging workflows.
image: https://www.telerivet.com/hubfs/Telerivet%20Dashboard-1.png
json_schemas:
- name: Broadcast
  property_count: 38
  slug: telerivet-com-broadcast
- name: Campaign
  property_count: 38
  slug: telerivet-com-campaign
- name: DashboardCard
  property_count: 11
  slug: telerivet-com-dashboard-card
- name: Phone
  property_count: 44
  slug: telerivet-com-phone
- name: RelativeScheduledMessage
  property_count: 29
  slug: telerivet-com-relative-scheduled-message
- name: ScheduledMessage
  property_count: 33
  slug: telerivet-com-scheduled-message
jsonld:
- class_count: 111
  name: Telerivet Com Context
  property_count: 291
  slug: telerivet-com-context
layout: provider
modified: '2026-11-26'
name: Telerivet
nav: Providers
network: true
overview: 'Telerivet publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 19 APIs, including Airtime Transaction API, Campaign API, Contact API, and 16 more. Tagged areas include Messaging, Communications, Mobile, and Platform.


  The Telerivet catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Telerivet''s developer surface includes signup flow, pricing, engineering blog, authentication, and 30 more developer resources.'
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: Telerivet API Rules
  rule_count: 68
  severity_counts:
    error: 57
    hint: 0
    info: 2
    warn: 9
  slug: telerivet-com-rules
scopes:
- name: Telerivet Scopes
  scope_count: 18
  slug: telerivet-com-scopes
  summary_line: 18 scopes · authorizationCode/deviceAuthorization
score:
  band: strong
  composite: 56.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.29
      facet: regulatory
      mean: 15.1
      score: 43.7
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 49.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.73
  coverage:
    artifact_dirs: 25
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 22.0
    contract_quality: 76.3
    developer_ergonomics: 27.2
    discoverability: 76.8
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 56.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 19
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 43.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
security:
- kind: authentication
  name: Telerivet Authentication
  slug: telerivet-com-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Telerivet Domain Security
  slug: telerivet-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Telerivet Vulnerability Disclosure
  slug: telerivet-com-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Telerivet Trust Center
  slug: telerivet-com-trust-center
  summary_line: SOC 2, ISO 27001
slug: telerivet-com
tags:
- Messaging
- Communications
- Mobile
- Platform
website: https://telerivet.com/
---
