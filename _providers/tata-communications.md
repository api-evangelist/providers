---
access_model:
  confidence: medium
  gated: partner
  gated_source:
  - tag:Partner Gated
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - security
  - sandbox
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
    error_semantics: verified
    event_surface_described: verified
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Tata Communications Agentic Access
  operation_count: 7
  slug: tata-communications-agentic-access
  summary_line: 7 operations · 1 acting
api_count: 3
apis:
- description: Full-service API for the Tata Communications MOVE platform SIM Connect product, supporting management of a tenancy — its key entities, services, and the products the tenancy avails. Published on the s
  name: MOVE SIM Connect API
  slug: tata-communications-move-sim-connect-api
- description: Tata Communications MOVE platform IOT API, permitting management of a tenancy of the MOVE IOT Connect product including its key entities, services, and subscribed products. Published on the MOVE Azure
  name: MOVE IOT Connect API
  slug: tata-communications-move-iot-connect-api
- description: Issues an OAuth 2.0 bearer access token used to call the other Tata Communications MOVE APIs. Published on the MOVE Azure API Management developer portal; the reference is behind sign-in and no anonym
  name: MOVE Access Token API
  slug: tata-communications-move-access-token-api
- baseURL: https://move-external-apim-prod.azure-api.net
  baseurl_source: declared
  description: The CDR by Customer Message Id API from Tata Communications — 1 operation(s) for cdr by customer message id.
  name: Tata Communications CDR by Customer Message Id API
  phrasing_intents:
  - id: cdr_by_messageId
    intent: Get message logs for a message ID
    question: What was the delivery status of the message my customer sent?
  phrasing_ops: 1
  slug: tata-communications-cdr-by-customer-message-id-api
- baseURL: https://move-external-apim-prod.azure-api.net
  baseurl_source: declared
  description: The Destination API from Tata Communications — 1 operation(s) for destination.
  name: Tata Communications Destination API
  phrasing_intents:
  - id: getdestination
    intent: Look up a mobile network destination
    question: Which MCC and MNC combinations can I send to?
  phrasing_ops: 1
  slug: tata-communications-destination-api
- baseURL: https://move-external-apim-prod.azure-api.net
  baseurl_source: declared
  description: The Number Intelligence API from Tata Communications — 2 operation(s) for number intelligence.
  name: Tata Communications Number Intelligence API
  phrasing_intents:
  - id: numberLookupDetails
    intent: Look up routing details for a number
    question: Is a given number a mobile or fixed line?
  - id: numberLookupRecords
    intent: List my number lookup history
    question: What numbers have I looked up in the last 180 days?
  phrasing_ops: 2
  slug: tata-communications-number-intelligence-api
- baseURL: https://move-external-apim-prod.azure-api.net
  baseurl_source: declared
  description: The Report API from Tata Communications — 1 operation(s) for report.
  name: Tata Communications Report API
  phrasing_intents:
  - id: getreport
    intent: Get an account administration report
    question: How do I pull the account administration report for an account?
  phrasing_ops: 1
  slug: tata-communications-report-api
- baseURL: https://move-external-apim-prod.azure-api.net
  baseurl_source: declared
  description: The TOP 25 CDR by account Id & Time Frame API from Tata Communications — 1 operation(s) for top 25 cdr by account id & time frame.
  name: Tata Communications TOP 25 CDR by account Id & Time Frame API
  phrasing_intents:
  - id: top_25_cdr
    intent: Get the top 25 CDRs for an account
    question: What was the top 25 most expensive SMS messages for my account last month?
  phrasing_ops: 1
  slug: tata-communications-top-25-cdr-by-account-id-time-frame-api
- baseURL: https://move-external-apim-prod.azure-api.net
  baseurl_source: declared
  description: The Sender ID API from Tata Communications — 1 operation(s) for sender id.
  name: Tata Communications Sender ID API
  phrasing_intents:
  - id: postsenderId
    intent: Register a sender ID
    question: How do I register my sender ID with the Mobile Messaging Exchange?
  phrasing_ops: 1
  slug: tata-communications-sender-id-api
artifact_total: 26
asyncapis:
- description: ''
  name: Tata Communications Webhooks
  slug: tata-communications-webhooks
collections:
- collection_type: open
  name: Mobile Messaging Exchange - Account Administration
  slug: open-tata-communications-mobile-messaging-exchange-account-administration
- collection_type: open
  name: Mobile Messaging Exchange - CDR Report API
  slug: open-tata-communications-mobile-messaging-exchange-cdr-report-api
- collection_type: open
  name: Number Intelligence API
  slug: open-tata-communications-number-intelligence-api
common:
- group: commercial
  href: https://artifacts.apis.io/tata-communications/plans/tata-communications-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tata-communications-plans-pricing.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://www.tatacommunications.com/blog/rss.xml
- group: design
  href: https://artifacts.apis.io/tata-communications/rules/tata-communications-rules.yml
  title: ''
  type: Spectral
  url: rules/tata-communications-rules.yml
- group: design
  href: https://artifacts.apis.io/tata-communications/json-ld/tata-communications-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tata-communications-context.jsonld
- group: design
  href: https://artifacts.apis.io/tata-communications/vocabulary/tata-communications-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tata-communications-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/tata-communications/changelog/tata-communications-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/tata-communications-changelog.yml
- group: other
  href: https://artifacts.apis.io/tata-communications/hosts/tata-communications-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tata-communications-hosts.yml
- group: other
  href: https://artifacts.apis.io/tata-communications/vendors/tata-communications-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tata-communications-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.tatacommunications.com/blog/tag/security
- group: company
  title: ''
  type: Newsroom
  url: https://www.tatacommunications.com/knowledge-base/tag/media
- group: other
  title: ''
  type: Leadership
  url: https://www.tatacommunications.com/about/leadership
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.tatacommunications.com/docs/multi-cloud-connectivity/whats-new/2026-release-notes
- group: start
  title: ''
  type: GettingStarted
  url: https://www.tatacommunications.com/use-cases/multi-cloud-connect/reducing-cloud-egress-costs-in-vdi-setup
- group: other
  href: https://artifacts.apis.io/tata-communications/overlays/tata-communications-number-intelligence-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tata-communications-number-intelligence-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/tata-communications/overlays/tata-communications-mobile-messaging-exchange-account-administration-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tata-communications-mobile-messaging-exchange-account-administration-overlay.yaml
- group: other
  href: https://artifacts.apis.io/tata-communications/overlays/tata-communications-mobile-messaging-exchange-cdr-report-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tata-communications-mobile-messaging-exchange-cdr-report-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/tata-communications/llms/tata-communications-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tata-communications-llms.txt
- group: agent
  href: https://artifacts.apis.io/tata-communications/mcp/tata-communications-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/tata-communications-mcp.yml
- group: agent
  href: https://artifacts.apis.io/tata-communications/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/tata-communications/authentication/tata-communications-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tata-communications-authentication.yml
- group: design
  href: https://artifacts.apis.io/tata-communications/conventions/tata-communications-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tata-communications-conventions.yml
- group: design
  href: https://artifacts.apis.io/tata-communications/errors/tata-communications-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tata-communications-problem-types.yml
- group: build
  href: https://artifacts.apis.io/tata-communications/examples/tata-communications-examples.yml
  title: ''
  type: Examples
  url: examples/tata-communications-examples.yml
- group: design
  href: https://artifacts.apis.io/tata-communications/data-model/tata-communications-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tata-communications-data-model.yml
- group: design
  href: https://artifacts.apis.io/tata-communications/lifecycle/tata-communications-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tata-communications-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/tata-communications/conformance/tata-communications-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tata-communications-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.tatacommunications.com/cloud/cloud-compliance
- group: auth
  href: https://artifacts.apis.io/tata-communications/security/tata-communications-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/tata-communications-trust-center.yml
- group: start
  href: https://artifacts.apis.io/tata-communications/sandbox/tata-communications-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/tata-communications-sandbox.yml
- group: build
  href: https://artifacts.apis.io/tata-communications/packages/tata-communications-packages.yml
  title: ''
  type: Packages
  url: packages/tata-communications-packages.yml
- group: design
  href: https://artifacts.apis.io/tata-communications/asyncapi/tata-communications-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/tata-communications-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/tata-communications/agentic-access/tata-communications-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tata-communications-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/tata-communications/security/tata-communications-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tata-communications-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.tatacommunications.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.tatacommunications.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.tatacommunications.com/apis
- group: docs
  title: ''
  type: Documentation
  url: https://move-external-apim-prod.developer.azure-api.net/
- group: docs
  title: ''
  type: Documentation
  url: https://www.tatacommunications.com/api-zone
- group: start
  title: ''
  type: SignUp
  url: https://move-external-apim-prod.developer.azure-api.net/signup
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tata-communication
- group: company
  title: ''
  type: Blog
  url: https://www.tatacommunications.com/blog/
- group: start
  title: ''
  type: Portal
  url: https://www.developer.move.tatacommunications.com/
- group: operate
  title: ''
  type: Support
  url: https://www.tatacommunications.com/support
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.tatacommunications.com/knowledge-base
- group: commercial
  title: ''
  type: Pricing
  url: https://www.tatacommunications.com/cloud/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tatacommunications.com/policies/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tatacommunications.com/policies/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tatacommunications
- group: start
  title: ''
  type: Login
  url: https://developer.tatacommunications.com/login
- group: commercial
  href: https://artifacts.apis.io/tata-communications/terms/tata-communications-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tata-communications-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tata-communications/privacy/tata-communications-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tata-communications-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tata-communications/compliance/tata-communications-compliance.yml
  title: ''
  type: Attestations
  url: compliance/tata-communications-compliance.yml
- group: other
  href: https://artifacts.apis.io/tata-communications/eligibility/tata-communications-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tata-communications-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/tata-communications/ai-preferences/tata-communications-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/tata-communications-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/tata-communications/data-license/tata-communications-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/tata-communications-data-license.yml
coverage:
  detail: API specifications are gated behind sign‑in on the MOVE Azure API Management portal.
  evidence:
  - status: 200
    url: https://move-external-apim-prod.developer.azure-api.net/api-details#api=move-api
  reason: partner-login
  state: gated
created: '2026-07-25'
description: 'Tata Communications is the global wholesale carrier and digital-infrastructure arm of India''s Tata Group, headquartered in Mumbai. It owns one of the world''s largest subsea cable networks, carries a large share of global internet routes, and sells international voice and messaging wholesale, IZO network services, MOVE global IoT and eSIM connectivity, MVNE services, and — through its October 2023 acquisition of Kaleyra — a full CPaaS, UCaaS, and CCaaS stack. It sits in the supply layer of the telecom value chain: a carrier''s carrier whose customers are mostly other operators, enterprises, and aggregators rather than individual developers. Its API posture matches that position and is honestly partner-gated. Tata Communications runs a real first-party developer portal at developer.tatacommunications.com, built on Akana Community Manager, whose catalogue names 49 APIs — but only three are marked Public and return a downloadable Swagger 2.0 document to an anonymous caller; the
  other forty-six answer 401. MOVE IoT has a second, separate Azure API Management portal that lists three API products but gates the reference behind sign-in. The DIGO CPaaS documentation site is HTML-only, sales-gated behind a "we will get in touch" form, and was serving an expired TLS certificate at the time of review. No CAMARA network API and no GSMA Open Gateway participation could be evidenced anywhere on its properties. In practice most developers reach Tata Communications through the separately branded Kaleyra CPaaS portal rather than through Tata Communications itself.'
finops:
- has_sources: true
  method: derived
  name: Tata Communications Finops
  primary_unit: ''
  service_category: ''
  slug: tata-communications-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
json_schemas:
- name: OutputList
  property_count: 3
  slug: tata-communications-output-list
- name: SuccessResponse
  property_count: 13
  slug: tata-communications-success-response
jsonld:
- class_count: 3
  name: Tata Communications Context
  property_count: 18
  slug: tata-communications-context
layout: provider
modified: '2026-10-06'
name: Tata Communications
nav: Providers
network: true
overview: 'Tata Communications publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including CDR by Customer Message Id API, Destination API, Number Intelligence API, and 6 more. Tagged areas include Telecommunications, India, Wholesale Carrier, CPaaS, and Messaging.


  The Tata Communications catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Tata Communications'' developer surface includes changelog, getting-started guide, authentication, code examples, sandbox, documentation, signup flow, and 48 more developer resources.'
plans:
- name: Tata Communications Plans Pricing
  plan_count: 0
  slug: tata-communications-plans-pricing
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 48
  extends:
  - spectral:oas
  name: Tata Communications API Rules
  rule_count: 7
  severity_counts:
    error: 5
    hint: 0
    info: 1
    warn: 1
  slug: tata-communications-rules
score:
  band: strong
  composite: 56.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.95
      facet: regulatory
      mean: 20.4
      score: 26.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.63
  coverage:
    artifact_dirs: 45
    catalog_earned: 59.2
    catalog_earned_first_party: 0.0
    catalog_gap: 55.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 35.6
    contract_quality: 51.0
    developer_ergonomics: 64.5
    discoverability: 82.1
    operational_transparency: 35.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 56.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 26.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/tata-communications/tata-communications-2026-08-17T082254.png
security:
- kind: authentication
  name: Tata Communications Authentication
  slug: tata-communications-authentication
  summary_line: apiKey/oauth2 · 4 schemes
- kind: domain-security
  name: Tata Communications Domain Security
  slug: tata-communications-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Tata Communications Trust Center
  slug: tata-communications-trust-center
  summary_line: ISO/IEC 27001:2013, ISO/IEC 27017:2015, ISO/IEC 27018:2014, ISO/IEC 20000-1:2011, ISO/IEC 20000-9:2015, SOC1, SOC2, PCI DSS, HIPAA, GDPR, BDSG, CSA STAR, MTCS, MeitY, G-Cloud 10
skill_count: 3
skills:
- name: pull-message-cdr-reporting
  slug: tata-communications-message-cdr-reporting
  url: https://artifacts.apis.io/tata-communications/skills/tata-communications-message-cdr-reporting.md
- name: number-lookup
  slug: tata-communications-number-lookup
  url: https://artifacts.apis.io/tata-communications/skills/tata-communications-number-lookup.md
- name: register-sender-id
  slug: tata-communications-sender-id-registration
  url: https://artifacts.apis.io/tata-communications/skills/tata-communications-sender-id-registration.md
slug: tata-communications
tags:
- Telecommunications
- India
- Wholesale Carrier
- CPaaS
- Messaging
- Voice
- IoT
- eSIM
- Number Intelligence
- Connectivity
- Subsea Cable
website: https://www.tatacommunications.com/
---
