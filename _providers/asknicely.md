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
  - scopes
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
    agentic_access: false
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
    mcp_server: verified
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 60.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: AskNicely's remote Model Context Protocol server, exposing Ask NiceAI's tools — NPS summaries, survey responses, leaderboards and more — to external AI clients such as Claude. Served per tenant at htt
  name: AskNicely MCP Server (Ask NiceAI)
  slug: asknicely-mcp-server-ask-niceai
- baseURL: https://demo.asknice.ly/api/v1
  baseurl_source: declared
  description: Import, look up, deactivate and privacy-delete contacts.
  name: AskNicely Contacts API
  phrasing_intents:
  - id: triggerSurvey
    intent: Import a contact and send a survey
    question: How do I add a new customer and send them an NPS survey in one call?
  - id: bulkAddContacts
    intent: Bulk import contacts and optionally trigger surveys
    question: How do I import a large list of contacts from a CSV file and have surveys sent to those who qualify?
  - id: getContact
    intent: Look up a contact by email or ID
    question: How do I check whether a particular customer is already in my contact list?
  - id: removeContact
    intent: Deactivate a contact without deleting them
    question: How do I stop a customer from being surveyed again without removing them from my account?
  - id: privacyRemoveContacts
    intent: Delete a contact's personal data under GDPR
    question: How do I honor a GDPR erasure request and remove a customer's personal data?
  - id: getUnsubscribedContacts
    intent: List contacts who unsubscribed from surveys
    question: Which contacts have unsubscribed from my survey emails?
  - id: deactivateAllContacts
    intent: Deactivate every active contact in the account
    question: How do I pause all surveys for every customer in my account at once?
  - id: uploadContactsCsv
    intent: Upload a CSV to a configured CSV importer
    question: How do I import contacts from a CSV file using a CSV Importer I set up earlier?
  phrasing_ops: 8
  slug: asknicely-contacts-api
- baseURL: https://demo.asknice.ly/api/v1
  baseurl_source: declared
  description: Server-to-server negotiation of an in-app survey slug.
  name: AskNicely In-App Surveys API
  phrasing_intents:
  - id: requestSurveySlug
    intent: Get an in-app survey slug for a contact
    question: How do I show an in-app survey to a customer inside my web app?
  phrasing_ops: 1
  slug: asknicely-in-app-surveys-api
- baseURL: https://demo.asknice.ly/api/v1
  baseurl_source: declared
  description: Retrieve survey responses.
  name: AskNicely Responses API
  phrasing_intents:
  - id: getResponses
    intent: List survey responses
    question: How do I pull all the NPS or CSAT survey responses I've sent?
  phrasing_ops: 1
  slug: asknicely-responses-api
- baseURL: https://demo.asknice.ly/api/v1
  baseurl_source: declared
  description: NPS, sent and historical survey statistics.
  name: AskNicely Statistics API
  phrasing_intents:
  - id: getNps
    intent: Get the rolling NPS score
    question: What is my account's Net Promoter Score over the last 30 days?
  - id: getSentStats
    intent: Get survey sent statistics
    question: How many surveys have been sent and responded to in the last 30 days?
  - id: getHistoricalStats
    intent: Get day-by-day survey statistics
    question: What were my sending, delivery and response rates each day last month?
  phrasing_ops: 3
  slug: asknicely-statistics-api
- baseURL: https://demo.asknice.ly/api/v1
  baseurl_source: declared
  description: Trigger NPS/CSAT/5-Star surveys to contacts.
  name: AskNicely Surveys API
  phrasing_intents:
  - id: triggerSurvey
    intent: Import a contact and trigger a survey
    question: How do I send a survey to a single customer right now?
  - id: bulkAddContacts
    intent: Bulk import contacts and optionally trigger surveys
    question: How do I import a large list of contacts in one request?
  phrasing_ops: 2
  slug: asknicely-surveys-api
artifact_total: 27
asyncapis:
- description: ''
  name: Asknicely Webhooks
  slug: asknicely-webhooks
collections:
- collection_type: open
  name: AskNicely Contacts API
  slug: open-asknicely-contacts-api
- collection_type: open
  name: AskNicely In-App Survey In-App Surveys API
  slug: open-asknicely-in-app-surveys-api
- collection_type: open
  name: AskNicely Responses API
  slug: open-asknicely-responses-api
- collection_type: open
  name: AskNicely Statistics API
  slug: open-asknicely-statistics-api
- collection_type: open
  name: AskNicely Surveys API
  slug: open-asknicely-surveys-api
common:
- group: agent
  href: https://artifacts.apis.io/asknicely/mcp/asknicely-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/asknicely-hosted-mcp.yml
- group: commercial
  href: https://artifacts.apis.io/asknicely/plans/asknicely-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/asknicely-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/asknicely/capabilities/asknicely-capability-edges.yml
  title: AskNicely Business Capability Map
  type: CapabilityMap
  url: capabilities/asknicely-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/asknicely/overlays/asknicely-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/asknicely-openapi-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/asknicely/security/asknicely-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/asknicely-trust-center.yml
- group: company
  title: ''
  type: Website
  url: https://www.asknicely.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://demo.asknice.ly/help/apidocs
- group: docs
  title: ''
  type: Documentation
  url: https://demo.asknice.ly/help/apidocs
- group: docs
  title: ''
  type: APIReference
  url: https://demo.asknice.ly/help/apidocs
- group: start
  title: ''
  type: GettingStarted
  url: https://demo.asknice.ly/help/apidocs/auth
- group: operate
  title: ''
  type: Support
  url: https://asknicely.zendesk.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://www.asknicely.com/resource-hub
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/asknicely
- group: commercial
  title: ''
  type: Pricing
  url: https://www.asknicely.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://start.asknice.ly/findlogin/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.asknicely.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.asknicely.com/privacy
- group: auth
  title: ''
  type: Compliance
  url: https://www.asknicely.com/security
- group: operate
  title: ''
  type: StatusPage
  url: https://status.asknicely.com/
- group: build
  title: ''
  type: Integrations
  url: https://www.asknicely.com/integrations
- group: operate
  href: https://artifacts.apis.io/asknicely/changelog/asknicely-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/asknicely-changelog.yml
- group: design
  href: https://artifacts.apis.io/asknicely/lifecycle/asknicely-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/asknicely-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://demo.asknice.ly/help/apidocs/changelog
- group: auth
  href: https://artifacts.apis.io/asknicely/authentication/asknicely-authentication.yml
  title: ''
  type: Authentication
  url: authentication/asknicely-authentication.yml
- group: auth
  href: https://artifacts.apis.io/asknicely/scopes/asknicely-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/asknicely-scopes.yml
- group: design
  href: https://artifacts.apis.io/asknicely/conventions/asknicely-conventions.yml
  title: ''
  type: Conventions
  url: conventions/asknicely-conventions.yml
- group: design
  href: https://artifacts.apis.io/asknicely/errors/asknicely-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/asknicely-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/asknicely/rate-limits/asknicely-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/asknicely-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/asknicely/conformance/asknicely-conformance.yml
  title: ''
  type: Conformance
  url: conformance/asknicely-conformance.yml
- group: agent
  href: https://artifacts.apis.io/asknicely/well-known/asknicely-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/asknicely-well-known.yml
- group: auth
  href: https://artifacts.apis.io/asknicely/security/asknicely-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/asknicely-domain-security.yml
- group: design
  href: https://artifacts.apis.io/asknicely/data-model/asknicely-data-model.yml
  title: ''
  type: DataModel
  url: data-model/asknicely-data-model.yml
- group: design
  href: https://artifacts.apis.io/asknicely/asyncapi/asknicely-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/asknicely-webhooks.yml
- group: build
  href: https://artifacts.apis.io/asknicely/packages/asknicely-packages.yml
  title: ''
  type: Packages
  url: packages/asknicely-packages.yml
- group: design
  href: https://artifacts.apis.io/asknicely/components/asknicely-components.yml
  title: ''
  type: Components
  url: components/asknicely-components.yml
- group: agent
  href: https://artifacts.apis.io/asknicely/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/asknicely/llms/asknicely-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/asknicely-llms.txt
- group: commercial
  href: https://artifacts.apis.io/asknicely/terms/asknicely-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/asknicely-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/asknicely/privacy/asknicely-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/asknicely-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/asknicely/compliance/asknicely-compliance.yml
  title: ''
  type: Attestations
  url: compliance/asknicely-compliance.yml
- group: other
  href: https://artifacts.apis.io/asknicely/eligibility/asknicely-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/asknicely-eligibility.yml
created: '2026-08-06'
description: AskNicely is a customer-experience (CX) platform for service businesses, built around Net Promoter Score, CSAT and 5-Star surveys delivered by email, SMS, web badge and in-app. It collects frontline feedback, routes it to managers and staff through leaderboards, coaching and case management, and syndicates positive responses to review sites through its Reputation/Review Manager. Founded in Auckland, New Zealand in 2014, AskNicely serves franchise, home-services, healthcare, fitness and professional-services operators. Its public REST API (`https://{domain}.asknice.ly/api/v1`) covers contact import, survey triggering, response and statistics retrieval, unsubscribe lists and GDPR erasure, authenticated with a single `X-apikey` header, and it ships a per-tenant remote MCP server for its Ask NiceAI assistant.
finops:
- has_sources: true
  method: derived
  name: AskNicely Finops
  primary_unit: add-on
  service_category: ''
  slug: asknicely-finops
  template: false
image: https://cdn.prod.website-files.com/5e55a51f5f18f823ee05f445/5ec34b022aca806dce613ba4_AN_logo_white.png
layout: provider
mcp_servers:
- description: AskNicely ships a first-party remote MCP server that exposes Ask NiceAI — its in-product AI assistant — to external MCP clients. It is served per tenant at https://{domain}.asknice.ly/mcp and is docum
  name: AskNicely MCP Server
  slug: asknicely
modified: '2026-08-06'
name: AskNicely
nav: Providers
network: true
overview: 'AskNicely publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Contacts API, In-App Surveys API, Responses API, and 3 more. Tagged areas include Company, Customer Experience, NPS, Surveys, and Feedback.


  The AskNicely catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  AskNicely''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 34 more developer resources.'
plans:
- name: AskNicely Plans Pricing
  plan_count: 4
  slug: asknicely-plans-pricing
- name: AskNicely Price Estimates
  plan_count: 0
  slug: asknicely-price-estimates
random_paper: 3
rate_limits:
- limit_count: 4
  name: AskNicely Rate Limits
  slug: asknicely-rate-limits
rules:
- authorship: generated
  effective_rule_count: 113
  extends:
  - spectral:oas
  name: AskNicely API Rules
  rule_count: 72
  severity_counts:
    error: 59
    hint: 0
    info: 7
    warn: 6
  slug: asknicely-rules
scopes:
- name: AskNicely Scopes
  scope_count: 1
  slug: asknicely-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: exemplar
  composite: 68.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.28
      facet: regulatory
      mean: 20.4
      score: 28.9
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 65.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 68.74
  coverage:
    artifact_dirs: 40
    catalog_earned: 68.5
    catalog_earned_first_party: 24.0
    catalog_gap: 46.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 95.7
    contract_governance: 18.2
    contract_quality: 65.5
    developer_ergonomics: 57.6
    discoverability: 68.3
    operational_transparency: 76.2
  previous_composite: 68.7
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 28.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/asknicely/asknicely-2026-08-07T161800.png
security:
- kind: authentication
  name: AskNicely Authentication
  slug: asknicely-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: AskNicely Domain Security
  slug: asknicely-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: AskNicely Trust Center
  slug: asknicely-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, GDPR, CSA STAR (CAIQ), New Zealand Privacy Act
skill_count: 5
skills:
- name: Embed an AskNicely survey in your own app
  slug: asknicely-embed-in-app-survey
  url: https://artifacts.apis.io/asknicely/skills/asknicely-embed-in-app-survey.md
- name: Export AskNicely responses and read scores
  slug: asknicely-export-responses-and-scores
  url: https://artifacts.apis.io/asknicely/skills/asknicely-export-responses-and-scores.md
- name: Honour an AskNicely privacy or unsubscribe request
  slug: asknicely-honor-privacy-requests
  url: https://artifacts.apis.io/asknicely/skills/asknicely-honor-privacy-requests.md
- name: Survey an AskNicely customer
  slug: asknicely-survey-a-customer
  url: https://artifacts.apis.io/asknicely/skills/asknicely-survey-a-customer.md
- name: Bulk load AskNicely contacts and survey them
  slug: asknicely-survey-customers-in-bulk
  url: https://artifacts.apis.io/asknicely/skills/asknicely-survey-customers-in-bulk.md
slug: asknicely
tags:
- Company
- Customer Experience
- NPS
- Surveys
- Feedback
- Reputation Management
- Software-as-a-Service
- Customer Success
- Reviews
- SMS
website: https://www.asknicely.com/
---
