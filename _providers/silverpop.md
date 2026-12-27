---
access_model:
  confidence: high
  label: Public docs, sales-gated onboarding
  onboarding: unknown
  pricing: paid
  public: true
  source:
  - https://www.acoustic.com/pricing
  - https://developer.goacoustic.com/acoustic-campaign/reference/api-developers-guide-and-legal-information
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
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
  score: 29.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Silverpop Agentic Access
  operation_count: 17
  slug: silverpop-agentic-access
  summary_line: 17 operations · 7 acting
api_count: 1
apis:
- baseURL: https://api-campaign-us-1.goacoustic.com
  baseurl_source: declared
  description: OAuth 2.0 token management
  name: Silverpop Authentication API
  phrasing_intents:
  - id: createAccessToken
    intent: Get an OAuth access token
    question: How do I get an OAuth access token for Acoustic Campaign?
  phrasing_ops: 1
  slug: silverpop-authentication-api
- baseURL: https://api-campaign-us-1.goacoustic.com
  baseurl_source: declared
  description: Email campaign management
  name: Silverpop Campaigns API
  phrasing_intents:
  - id: listCampaigns
    intent: List email campaigns
    question: Which email campaigns are in my account?
  - id: createCampaign
    intent: Create an email campaign
    question: How do I create a new email campaign?
  - id: getCampaign
    intent: Get an email campaign
    question: What are the details of a specific email campaign?
  - id: scheduleCampaign
    intent: Schedule an email campaign
    question: How do I send an email campaign on a specific date?
  phrasing_ops: 4
  slug: silverpop-campaigns-api
- baseURL: https://api-campaign-us-1.goacoustic.com
  baseurl_source: declared
  description: Contact (recipient) list management
  name: Silverpop Contacts API
  phrasing_intents:
  - id: listDatabases
    intent: List contact databases
    question: Which contact databases exist in my account?
  - id: listContacts
    intent: List contacts in a database
    question: How do I pull the email addresses in one of my lists?
  - id: addContact
    intent: Add a contact to a database
    question: How do I add a new email address to a list?
  - id: getContact
    intent: Get a contact's details
    question: What are the attributes of a specific contact?
  - id: updateContact
    intent: Update a contact's attributes
    question: How do I change an existing contact's email address?
  - id: removeContact
    intent: Remove a contact from a database
    question: How do I opt a contact out of a list?
  phrasing_ops: 6
  slug: silverpop-contacts-api
- baseURL: https://api-campaign-us-1.goacoustic.com
  baseurl_source: declared
  description: Marketing automation program management
  name: Silverpop Programs API
  phrasing_intents:
  - id: listPrograms
    intent: List marketing automation programs
    question: Which marketing automation programs exist in my account?
  - id: getProgram
    intent: Get a marketing automation program
    question: What is the status of a specific marketing automation program?
  phrasing_ops: 2
  slug: silverpop-programs-api
- baseURL: https://api-campaign-us-1.goacoustic.com
  baseurl_source: declared
  description: Campaign reporting and analytics
  name: Silverpop Reports API
  phrasing_intents:
  - id: getCampaignSummary
    intent: Get performance metrics for a sent campaign
    question: What were the overall results of a campaign I already sent?
  - id: getCampaignOpens
    intent: List who opened a sent campaign
    question: Who opened my sent campaign?
  - id: getCampaignClicks
    intent: List who clicked links in a sent campaign
    question: Which recipients clicked links in my sent campaign?
  phrasing_ops: 3
  slug: silverpop-reports-api
- baseURL: https://api-campaign-us-1.goacoustic.com
  baseurl_source: declared
  description: Transactional email and SMS messaging
  name: Silverpop Transactional API
  phrasing_intents:
  - id: sendTransactionalMessage
    intent: Send a transactional email or SMS
    question: How do I send a one-off transactional email to a customer?
  phrasing_ops: 1
  slug: silverpop-transactional-api
artifact_total: 25
collections:
- collection_type: open
  name: Silverpop Engage API (Acoustic Campaign) Authentication API
  slug: open-silverpop-authentication-api
- collection_type: open
  name: Silverpop Engage API (Acoustic Campaign) Authentication Campaigns API
  slug: open-silverpop-campaigns-api
- collection_type: open
  name: Silverpop Engage API (Acoustic Campaign) Authentication Contacts API
  slug: open-silverpop-contacts-api
- collection_type: open
  name: Silverpop Engage API (Acoustic Campaign) Authentication Programs API
  slug: open-silverpop-programs-api
- collection_type: open
  name: Silverpop Engage API (Acoustic Campaign) Authentication Reports API
  slug: open-silverpop-reports-api
- collection_type: open
  name: Silverpop Engage API (Acoustic Campaign) Authentication Transactional API
  slug: open-silverpop-transactional-api
- collection_type: open
  name: Silverpop Engage API (Acoustic Campaign)
  slug: open-silverpop
common:
- group: other
  href: https://artifacts.apis.io/silverpop/capabilities/silverpop-capability-edges.yml
  title: Silverpop Business Capability Map
  type: CapabilityMap
  url: capabilities/silverpop-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/silverpop/agentic-access/silverpop-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/silverpop-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/silverpop/security/silverpop-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/silverpop-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/silverpop/authentication/silverpop-authentication.yml
  title: ''
  type: Authentication
  url: authentication/silverpop-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/silverpop-systems-inc
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Silverpop
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.goacoustic.com
- group: docs
  title: ''
  type: Documentation
  url: https://developer.goacoustic.com/acoustic-campaign/reference/overview
- group: auth
  title: ''
  type: Authentication
  url: https://developer.goacoustic.com/acoustic-campaign/docs/authentication
- group: docs
  title: ''
  type: APIReference
  url: https://developer.goacoustic.com/acoustic-campaign/reference/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.goacoustic.com/acoustic-campaign/reference/getting-started-with-oauth
- group: build
  title: ''
  type: Postman
  url: https://documenter.getpostman.com/view/1643559/2sBXqQEHNz
- group: operate
  title: ''
  type: StatusPage
  url: https://status.goacoustic.com
- group: commercial
  title: ''
  type: Pricing
  url: https://www.acoustic.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.acoustic.com/resources/blog
- group: operate
  title: ''
  type: Support
  url: https://help.goacoustic.com
- group: start
  title: ''
  type: SignUp
  url: https://www.acoustic.com/demo
- group: start
  title: ''
  type: Login
  url: https://login.goacoustic.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.acoustic.com/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.acoustic.com/privacy-notice
- group: build
  href: https://artifacts.apis.io/silverpop/packages/silverpop-packages.yml
  title: ''
  type: Packages
  url: packages/silverpop-packages.yml
- group: build
  href: https://artifacts.apis.io/silverpop/packages/silverpop-packages.yml
  title: ''
  type: SDKs
  url: packages/silverpop-packages.yml
- group: agent
  href: https://artifacts.apis.io/silverpop/well-known/silverpop-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/silverpop-well-known.yml
- group: other
  href: https://artifacts.apis.io/silverpop/well-known/silverpop-api-catalog.json
  title: ''
  type: APICatalog
  url: well-known/silverpop-api-catalog.json
- group: agent
  href: https://artifacts.apis.io/silverpop/mcp/silverpop-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/silverpop-mcp.yml
- group: agent
  href: https://artifacts.apis.io/silverpop/llms/silverpop-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/silverpop-llms.txt
- group: design
  href: https://artifacts.apis.io/silverpop/conformance/silverpop-conformance.yml
  title: ''
  type: Conformance
  url: conformance/silverpop-conformance.yml
- group: auth
  href: https://artifacts.apis.io/silverpop/conformance/silverpop-conformance.yml
  title: ''
  type: Compliance
  url: conformance/silverpop-conformance.yml
- group: design
  href: https://artifacts.apis.io/silverpop/errors/silverpop-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/silverpop-problem-types.yml
- group: design
  href: https://artifacts.apis.io/silverpop/lifecycle/silverpop-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/silverpop-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/silverpop/lifecycle/silverpop-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/silverpop-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/silverpop/conventions/silverpop-conventions.yml
  title: ''
  type: Conventions
  url: conventions/silverpop-conventions.yml
- group: commercial
  href: https://artifacts.apis.io/silverpop/plans/silverpop-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/silverpop-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/silverpop/rate-limits/silverpop-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/silverpop-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/silverpop/finops/silverpop-finops.yml
  title: ''
  type: FinOps
  url: finops/silverpop-finops.yml
- group: commercial
  href: https://artifacts.apis.io/silverpop/terms/silverpop-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/silverpop-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/silverpop/privacy/silverpop-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/silverpop-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/silverpop/data-license/silverpop-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/silverpop-data-license.yml
created: '2026-05-02'
description: 'Silverpop Engage is the email marketing, marketing automation and transactional messaging API now sold as Acoustic Campaign, and one of the longest-lived commercial marketing APIs still in production. The operation names an integrator calls today — AddRecipient, ScheduleMailing, RawRecipientDataExport — are the original Silverpop names, unchanged through acquisition by IBM in 2014 (as Watson Campaign Automation) and the carve-out to Acoustic in 2019; silverpop.com now 301s to acoustic.com and the developer portal lives at developer.goacoustic.com. Two surfaces sit behind one per-tenant host: a single-endpoint XML API at /XMLAPI carrying roughly sixty operations across contact databases, contact lists, relational tables, scoring models, templates and mailings, dynamic content and reporting, and a narrower JSON REST API at /rest with eleven resources including gdpr_jobs. Authentication is OAuth 2.0 with the refresh_token grant only and no scope model; the binding runtime limit
  is a cap of ten concurrent requests per organization rather than a request rate.'
examples:
- key_count: 4
  name: Silverpop Add Contact Example
  slug: silverpop-add-contact-example
finops:
- has_sources: true
  method: derived
  name: Silverpop Finops
  primary_unit: ''
  service_category: ''
  slug: silverpop-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/silverpop.png
json_schemas:
- name: Silverpop Contact
  property_count: 8
  slug: silverpop-contact
json_structures:
- name: Silverpop Contact Structure
  property_count: 0
  slug: silverpop-contact-structure
jsonld:
- class_count: 25
  name: Silverpop Context
  property_count: 4
  slug: silverpop-context
layout: provider
modified: '2026-08-13'
name: Silverpop
nav: Providers
network: true
overview: 'Silverpop publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Authentication API, Campaigns API, Contacts API, and 3 more. Tagged areas include Email Marketing, Marketing Automation, Campaign Management, Digital Marketing, and Transactional Email.


  The Silverpop catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Silverpop''s developer surface includes authentication, documentation, API reference, getting-started guide, pricing, engineering blog, support, and 31 more developer resources.'
plans:
- name: Silverpop Plans Pricing
  plan_count: 3
  slug: silverpop-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 2
  name: Silverpop Rate Limits
  slug: silverpop-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Silverpop — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: silverpop-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 48
  extends:
  - spectral:oas
  name: Silverpop API Rules
  rule_count: 7
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 6
  slug: silverpop-rules
score:
  band: strong
  composite: 61.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.06
      facet: regulatory
      mean: 20.4
      score: 20.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 62.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.46
  coverage:
    artifact_dirs: 35
    catalog_earned: 69.5
    catalog_earned_first_party: 20.0
    catalog_gap: 45.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 31.8
    contract_quality: 59.7
    developer_ergonomics: 67.4
    discoverability: 83.9
    operational_transparency: 45.2
  previous_composite: 61.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 20.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/silverpop/silverpop-2026-06-20T193920.png
security:
- kind: authentication
  name: Silverpop Authentication
  slug: silverpop-authentication
  summary_line: oauth2/http · 2 schemes
- kind: domain-security
  name: Silverpop Domain Security
  slug: silverpop-domain-security
  summary_line: TLSv1.3 · HSTS
slug: silverpop
tags:
- Email Marketing
- Marketing Automation
- Campaign Management
- Digital Marketing
- Transactional Email
- SMS
- Customer Data
- Contact Management
- Mobile Push
- Marketing Analytics
website: https://developer.goacoustic.com
---
