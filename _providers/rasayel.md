---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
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
    pagination_ratio: na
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
  score: 29.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 0
  name: Rasayel Agentic Access
  operation_count: 22
  slug: rasayel-agentic-access
  summary_line: 22 operations · 13 acting
api_count: 1
apis:
- baseURL: https://api.rasayel.io/v1/
  baseurl_source: declared
  description: The Channels API from Rasayel — 1 operation(s) for channels.
  name: Rasayel Channels API
  slug: rasayel-channels-api
- baseURL: https://api.rasayel.io/v1/
  baseurl_source: declared
  description: The Contacts API from Rasayel — 5 operation(s) for contacts.
  name: Rasayel Contacts API
  slug: rasayel-contacts-api
- baseURL: https://api.rasayel.io/v1/
  baseurl_source: declared
  description: The Conversations API from Rasayel — 2 operation(s) for conversations.
  name: Rasayel Conversations API
  slug: rasayel-conversations-api
- baseURL: https://api.rasayel.io/v1/
  baseurl_source: declared
  description: The Messages API from Rasayel — 1 operation(s) for messages.
  name: Rasayel Messages API
  slug: rasayel-messages-api
- baseURL: https://api.rasayel.io/v1/
  baseurl_source: declared
  description: The Properties API from Rasayel — 2 operation(s) for properties.
  name: Rasayel Properties API
  slug: rasayel-properties-api
- baseURL: https://api.rasayel.io/v1/
  baseurl_source: declared
  description: The Tags API from Rasayel — 1 operation(s) for tags.
  name: Rasayel Tags API
  slug: rasayel-tags-api
- baseURL: https://api.rasayel.io/v1/
  baseurl_source: declared
  description: The Templates API from Rasayel — 2 operation(s) for templates.
  name: Rasayel Templates API
  slug: rasayel-templates-api
artifact_total: 22
collections:
- collection_type: open
  name: Rasayel REST Channels API
  slug: open-rasayel-channels-api
- collection_type: open
  name: Rasayel REST Channels Contacts API
  slug: open-rasayel-contacts-api
- collection_type: open
  name: Rasayel REST Channels Conversations API
  slug: open-rasayel-conversations-api
- collection_type: open
  name: Rasayel REST Channels Messages API
  slug: open-rasayel-messages-api
- collection_type: open
  name: Rasayel REST Channels Properties API
  slug: open-rasayel-properties-api
- collection_type: open
  name: Rasayel REST Channels Tags API
  slug: open-rasayel-tags-api
- collection_type: open
  name: Rasayel REST Channels Templates API
  slug: open-rasayel-templates-api
common:
- group: docs
  href: https://artifacts.apis.io/rasayel/openapi/_original/rasayel-rest-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/rasayel-rest-openapi.yml
- group: auth
  href: https://artifacts.apis.io/rasayel/authentication/rasayel-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rasayel-authentication.yml
- group: design
  href: https://artifacts.apis.io/rasayel/conventions/rasayel-conventions.yml
  title: ''
  type: Conventions
  url: conventions/rasayel-conventions.yml
- group: operate
  href: https://artifacts.apis.io/rasayel/rate-limits/rasayel-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rasayel-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/rasayel/errors/rasayel-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/rasayel-problem-types.yml
- group: design
  href: https://artifacts.apis.io/rasayel/lifecycle/rasayel-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/rasayel-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.rasayel.io/
- group: operate
  href: https://artifacts.apis.io/rasayel/changelog/rasayel-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/rasayel-changelog.yml
- group: design
  href: https://artifacts.apis.io/rasayel/data-model/rasayel-data-model.yml
  title: ''
  type: DataModel
  url: data-model/rasayel-data-model.yml
- group: design
  href: https://artifacts.apis.io/rasayel/conformance/rasayel-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rasayel-conformance.yml
- group: agent
  href: https://artifacts.apis.io/rasayel/mcp/rasayel-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/rasayel-mcp.yml
- group: agent
  href: https://artifacts.apis.io/rasayel/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/rasayel/llms/rasayel-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rasayel-llms.txt
- group: other
  href: https://artifacts.apis.io/rasayel/overlays/rasayel-rest-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/rasayel-rest-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/rasayel/agentic-access/rasayel-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rasayel-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/rasayel/security/rasayel-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rasayel-domain-security.yml
- group: build
  title: ''
  type: Postman
  url: https://rest.developers.rasayel.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.rasayel.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.rasayel.io/
- group: docs
  title: ''
  type: APIReference
  url: https://rest.developers.rasayel.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.rasayel.io/en/introduction
- group: operate
  title: ''
  type: HelpCenter
  url: https://docs.rasayel.io/
- group: company
  title: ''
  type: Blog
  url: https://learn.rasayel.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/rasayel
- group: commercial
  title: ''
  type: Pricing
  url: https://rasayel.io/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://app.rasayel.io/signup
- group: start
  title: ''
  type: Login
  url: https://app.rasayel.io
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docs.rasayel.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://docs.rasayel.io/privacy
- group: company
  title: ''
  type: Website
  url: https://rasayel.io
- group: commercial
  href: https://artifacts.apis.io/rasayel/terms/rasayel-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/rasayel-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/rasayel/privacy/rasayel-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/rasayel-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/rasayel/eligibility/rasayel-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/rasayel-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/rasayel/ai-preferences/rasayel-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/rasayel-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/rasayel/data-license/rasayel-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/rasayel-data-license.yml
created: '2026-07-17'
description: Rasayel is a WhatsApp platform for B2B sales teams. It combines a shared team inbox, workflow automation and lead qualification, chatbots and AI, WhatsApp message templates and Flows (forms), and campaign broadcasting, alongside CRM integrations (HubSpot, Pipedrive, Salesforce, Zoho) and Zapier. Its public REST API (api.rasayel.io/v1) and GraphQL API let developers manage contacts, message templates, conversations, tags, channels, and custom properties, and send WhatsApp messages programmatically using API-key authentication with Read and Read/Write scopes.
image: https://github.com/rasayel.png
layout: provider
modified: '2026-07-20'
name: Rasayel
nav: Providers
network: true
overview: 'Rasayel publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Channels API, Contacts API, Conversations API, and 4 more. Tagged areas include Company, WhatsApp, Messaging, Business Messaging, and Sales.


  The Rasayel catalog on APIs.io includes 1 Spectral governance ruleset.


  Rasayel''s developer surface includes authentication, changelog, documentation, API reference, getting-started guide, engineering blog, pricing, and 28 more developer resources.'
random_paper: 33
rate_limits:
- limit_count: 1
  name: Rasayel Rate Limits
  slug: rasayel-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Rasayel API Rules
  rule_count: 51
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 2
  slug: rasayel-rules
score:
  band: developing
  composite: 40.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.99
  coverage:
    artifact_dirs: 35
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 16.9
    developer_ergonomics: 57.6
    discoverability: 73.2
    operational_transparency: 50.0
  previous_composite: 40.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 7
      marker_coverage: 100.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/rasayel/rasayel-2026-08-17T081447.png
security:
- kind: authentication
  name: Rasayel Authentication
  slug: rasayel-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Rasayel Domain Security
  slug: rasayel-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Manage Rasayel contacts, tags, and properties
  slug: rasayel-manage-contacts
  url: https://artifacts.apis.io/rasayel/skills/rasayel-manage-contacts.md
- name: Manage Rasayel WhatsApp message templates
  slug: rasayel-manage-templates
  url: https://artifacts.apis.io/rasayel/skills/rasayel-manage-templates.md
- name: Send a WhatsApp message with Rasayel
  slug: rasayel-send-whatsapp-message
  url: https://artifacts.apis.io/rasayel/skills/rasayel-send-whatsapp-message.md
slug: rasayel
tags:
- Company
- WhatsApp
- Messaging
- Business Messaging
- Sales
- CRM
- Customer Communication
- Conversational Commerce
website: https://rasayel.io
---
