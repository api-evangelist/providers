---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 27.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: Socure Agentic Access
  operation_count: 12
  slug: socure-agentic-access
  summary_line: 12 operations · 9 acting
api_count: 3
apis:
- description: RiskOS is Socure's identity and fraud orchestration platform that combines ID+ modules, customer-configured workflows, case management, and a no-code rules editor under a unified API. RiskOS Enterpris
  name: Socure RiskOS API
  slug: socure-riskos-api
- baseURL: https://api.socure.com
  baseurl_source: spec
  description: The Alerts API from socure — 2 operation(s) for alerts.
  name: socure Alerts API
  phrasing_intents:
  - id: listMonitoringAlerts
    intent: List watchlist monitoring alerts
    question: Which profiles triggered a watchlist match alert?
  - id: updateMonitoringAlert
    intent: Update a monitoring alert disposition
    question: How do I mark a watchlist match alert as reviewed?
  phrasing_ops: 2
  slug: socure-alerts-api
- baseURL: https://api.socure.com
  baseurl_source: spec
  description: The Monitoring API from socure — 2 operation(s) for monitoring.
  name: socure Monitoring API
  phrasing_intents:
  - id: enrollMonitoringProfile
    intent: Enroll an identity for watchlist monitoring
    question: How do I keep a customer's identity under continuous watchlist monitoring?
  - id: getMonitoringProfile
    intent: Get a watchlist monitoring profile
    question: What is the current status of a profile I enrolled for monitoring?
  - id: removeMonitoringProfile
    intent: Stop monitoring a profile
    question: How do I stop monitoring an identity I enrolled?
  phrasing_ops: 3
  slug: socure-monitoring-api
- baseURL: https://api.socure.com
  baseurl_source: spec
  description: DocV session orchestration
  name: socure Transactions API
  phrasing_intents:
  - id: createDocvTransaction
    intent: Start a document verification transaction
    question: How do I start a government ID verification session with a selfie?
  - id: verifyDocvDocument
    intent: Finalize a document verification transaction
    question: How do I trigger the document and selfie verification once the user uploads them?
  - id: getDocvTransaction
    intent: Get a document verification transaction
    question: Has the document verification finished for a transaction?
  phrasing_ops: 3
  slug: socure-transactions-api
- baseURL: https://api.socure.com
  baseurl_source: spec
  description: Document and selfie upload management
  name: socure Uploads API
  phrasing_intents:
  - id: uploadDocvDocument
    intent: Upload a document image for a DocV transaction
    question: How do I upload a driver's license front for a DocV transaction?
  phrasing_ops: 1
  slug: socure-uploads-api
arazzos:
- description: Validate a funding bank account, then run a decision evaluation on the account owner when the account is open.
  name: Socure Bank Account Onboarding
  slug: socure-bank-account-onboarding-workflow
- description: Score email, phone, and address risk for an applicant, then run a decision when all contact signals are low risk.
  name: Socure Contact Risk Then Decision
  slug: socure-contact-risk-then-decision-workflow
- description: Verify a government ID through DocV, then fold the document result into an ID+ identity evaluation.
  name: Socure DocV Then Identity
  slug: socure-docv-then-identity-workflow
- description: Create a document verification transaction, upload the ID and selfie, finalize verification, and poll for the outcome.
  name: Socure DocV Verify And Poll
  slug: socure-docv-verify-and-poll-workflow
- description: Screen an applicant for identity fraud, synthetic fraud, and device risk, then enroll watchlist monitoring on a clean result.
  name: Socure Fraud And Device Risk Screen
  slug: socure-fraud-device-risk-screen-workflow
- description: Run a multi-module ID+ evaluation and branch onboarding on the returned decision outcome.
  name: Socure Identity Decision Branch
  slug: socure-identity-decision-branch-workflow
- description: Screen an identity against KYC and global watchlist, then enroll it for ongoing monitoring and confirm the profile.
  name: Socure KYC Watchlist Enroll
  slug: socure-kyc-watchlist-enroll-workflow
- description: Confirm a watchlist monitoring profile is active, then remove it when a customer is offboarded.
  name: Socure Monitoring Offboard
  slug: socure-monitoring-offboard-workflow
- description: List open watchlist monitoring alerts for a profile and move a selected alert through its disposition.
  name: Socure Watchlist Alert Triage
  slug: socure-watchlist-alert-triage-workflow
artifact_total: 72
asyncapis:
- description: Webhook event stream emitted by the Socure Predictive DocV service to notify the integrator of session lifecycle events. The customer registers a webhook URL when creating a DocV transaction; Socure P
  name: Socure DocV Webhooks
  slug: socure-docv-asyncapi
- description: Webhook event stream emitted by the Socure Global Watchlist Monitoring service. Once a profile is enrolled for continuous monitoring, Socure POSTs alert events to the integrator's registered webhook U
  name: Socure Global Watchlist Monitoring Webhooks
  slug: socure-watchlist-asyncapi
- description: ''
  name: Socure Webhooks
  slug: socure-webhooks
collections:
- collection_type: postman
  name: Socure Account Intelligence API
  slug: postman-socure-account-intelligence-api
- collection_type: postman
  name: Socure Decision API
  slug: postman-socure-decision-api
- collection_type: postman
  name: Socure Predictive DocV API
  slug: postman-socure-docv-api
- collection_type: postman
  name: Socure ID+ API
  slug: postman-socure-idplus-api
- collection_type: postman
  name: Socure Global Watchlist Monitoring API
  slug: postman-socure-watchlist-monitoring-api
- collection_type: open
  name: Socure Account Intelligence API
  slug: open-socure-account-intelligence-api
- collection_type: open
  name: Socure Account Intelligence Alerts API
  slug: open-socure-alerts-api
- collection_type: open
  name: Socure Account Intelligence Decision API
  slug: open-socure-decision-api
- collection_type: open
  name: Socure Predictive DocV API
  slug: open-socure-docv-api
- collection_type: open
  name: Socure Account Intelligence ID+ API
  slug: open-socure-id-api
- collection_type: open
  name: Socure ID+ API
  slug: open-socure-idplus-api
- collection_type: open
  name: Socure Account Intelligence Monitoring API
  slug: open-socure-monitoring-api
- collection_type: open
  name: Socure Account Intelligence Transactions API
  slug: open-socure-transactions-api
- collection_type: open
  name: Socure Account Intelligence Uploads API
  slug: open-socure-uploads-api
- collection_type: open
  name: Socure Global Watchlist Monitoring API
  slug: open-socure-watchlist-monitoring-api
common:
- group: agent
  href: https://artifacts.apis.io/socure/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/socure/asyncapi/socure-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/socure-webhooks.yml
- group: operate
  href: https://artifacts.apis.io/socure/changelog/socure-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/socure-changelog.yml
- group: start
  title: ''
  type: Login
  url: https://dashboard.socure.com/?redirect_url=%2Fdocs&redirect=%2Fidplus#/login
- group: design
  href: https://artifacts.apis.io/socure/rules/socure-rules.yml
  title: ''
  type: Spectral
  url: rules/socure-rules.yml
- group: design
  href: https://artifacts.apis.io/socure/rules/socure-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/socure-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/socure/rules/socure-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/socure-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/socure/data-model/socure-data-model.yml
  title: ''
  type: DataModel
  url: data-model/socure-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.socure.com/
- group: design
  href: https://artifacts.apis.io/socure/conformance/socure-conformance.yml
  title: ''
  type: Conformance
  url: conformance/socure-conformance.yml
- group: other
  href: https://artifacts.apis.io/socure/overlays/socure-alerts-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/socure-alerts-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/socure/llms/socure-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/socure-llms.txt
- group: agent
  href: https://artifacts.apis.io/socure/well-known/socure-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/socure-well-known.yml
- group: other
  href: https://artifacts.apis.io/socure/hosts/socure-hosts.yml
  title: ''
  type: Hosts
  url: hosts/socure-hosts.yml
- group: build
  href: https://artifacts.apis.io/socure/integrations/socure-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/socure-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/socure/vendors/socure-vendors.yml
  title: ''
  type: Vendors
  url: vendors/socure-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.socure.com/security
- group: operate
  title: ''
  type: ChangeLog
  url: https://help.socure.com/riskos/page/release-notes
- group: docs
  title: ''
  type: APIReference
  url: https://help.socure.com/riskos/reference
- group: auth
  href: https://artifacts.apis.io/socure/security/socure-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/socure-trust-center.yml
- group: other
  href: https://artifacts.apis.io/socure/capabilities/socure-capability-edges.yml
  title: Socure Business Capability Map
  type: CapabilityMap
  url: capabilities/socure-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.socure.com/
- group: agent
  href: https://artifacts.apis.io/socure/agentic-access/socure-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/socure-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/socure/security/socure-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/socure-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/socure/security/socure-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/socure-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/socure/authentication/socure-authentication.yml
  title: ''
  type: Authentication
  url: authentication/socure-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/socure/overview
- group: design
  href: https://artifacts.apis.io/socure/arazzo/socure-bank-account-onboarding-workflow.yml
  title: Socure Bank Account Onboarding
  type: Arazzo
  url: arazzo/socure-bank-account-onboarding-workflow.yml
- group: design
  href: https://artifacts.apis.io/socure/arazzo/socure-contact-risk-then-decision-workflow.yml
  title: Socure Contact Risk Then Decision
  type: Arazzo
  url: arazzo/socure-contact-risk-then-decision-workflow.yml
- group: design
  href: https://artifacts.apis.io/socure/arazzo/socure-docv-then-identity-workflow.yml
  title: Socure DocV Then Identity
  type: Arazzo
  url: arazzo/socure-docv-then-identity-workflow.yml
- group: design
  href: https://artifacts.apis.io/socure/arazzo/socure-docv-verify-and-poll-workflow.yml
  title: Socure DocV Verify And Poll
  type: Arazzo
  url: arazzo/socure-docv-verify-and-poll-workflow.yml
- group: design
  href: https://artifacts.apis.io/socure/arazzo/socure-fraud-device-risk-screen-workflow.yml
  title: Socure Fraud And Device Risk Screen
  type: Arazzo
  url: arazzo/socure-fraud-device-risk-screen-workflow.yml
- group: design
  href: https://artifacts.apis.io/socure/arazzo/socure-identity-decision-branch-workflow.yml
  title: Socure Identity Decision Branch
  type: Arazzo
  url: arazzo/socure-identity-decision-branch-workflow.yml
- group: design
  href: https://artifacts.apis.io/socure/arazzo/socure-kyc-watchlist-enroll-workflow.yml
  title: Socure KYC Watchlist Enroll
  type: Arazzo
  url: arazzo/socure-kyc-watchlist-enroll-workflow.yml
- group: design
  href: https://artifacts.apis.io/socure/arazzo/socure-monitoring-offboard-workflow.yml
  title: Socure Monitoring Offboard
  type: Arazzo
  url: arazzo/socure-monitoring-offboard-workflow.yml
- group: design
  href: https://artifacts.apis.io/socure/arazzo/socure-watchlist-alert-triage-workflow.yml
  title: Socure Watchlist Alert Triage
  type: Arazzo
  url: arazzo/socure-watchlist-alert-triage-workflow.yml
- group: start
  title: ''
  type: Portal
  url: https://www.socure.com
- group: start
  title: Socure DevHub
  type: Portal
  url: https://developer.socure.com
- group: docs
  title: ''
  type: Documentation
  url: https://developer.socure.com/docs
- group: docs
  title: ''
  type: Documentation
  url: https://developer.socure.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.socure.com/docs/id-plus/getting-started
- group: start
  title: ID+ Quick Start Guide
  type: GettingStarted
  url: https://developer.socure.com/docs/id-plus/getting-started/quick-start-guide
- group: auth
  title: API Authentication
  type: Authentication
  url: https://developer.socure.com/reference/authentication
- group: other
  title: Products
  type: ProductsPage
  url: https://www.socure.com/products
- group: commercial
  title: ''
  type: Pricing
  url: https://www.socure.com/pricing
- group: company
  title: ''
  type: AboutUs
  url: https://www.socure.com/company/about
- group: operate
  title: ''
  type: ContactUs
  url: https://www.socure.com/company/contact
- group: company
  title: ''
  type: Blog
  url: https://www.socure.com/blog
- group: company
  title: News
  type: Blog
  url: https://www.socure.com/news
- group: other
  title: Resource Center
  type: ResourceCenter
  url: https://www.socure.com/resources
- group: other
  title: Customer Stories
  type: CaseStudies
  url: https://www.socure.com/customers
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.socure.com/legal/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.socure.com/legal/terms
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.socure.com
- group: operate
  title: ''
  type: StatusPage
  url: https://status.socure.com
- group: company
  title: ''
  type: Careers
  url: https://www.socure.com/careers
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/socure-inc
- group: build
  title: DocV iOS SDK
  type: SDKs
  url: https://github.com/socure-inc/socure-docv-sdk-ios
- group: build
  title: DocV Android SDK
  type: SDKs
  url: https://github.com/socure-inc/socure-docv-sdk-android
- group: build
  title: DocV React Native Demo App
  type: SDKs
  url: https://github.com/socure-inc/socure-docv-demo-app-react-native
- group: build
  title: SigmaDevice iOS SDK (Digital Intelligence)
  type: SDKs
  url: https://github.com/socure-inc/socure-sigmadevice-sdk-ios
- group: build
  title: SigmaDevice Android SDK (Digital Intelligence)
  type: SDKs
  url: https://github.com/socure-inc/socure-sigmadevice-sdk-android
- group: build
  title: SigmaDevice React Native Demo App
  type: SDKs
  url: https://github.com/socure-inc/socure-sigmadevice-demo-app-react-native
- group: build
  title: RiskOS Integration Skill
  type: Tools
  url: https://github.com/socure-inc/riskos-integration-skill
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/socure-inc-
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/socure
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/c/Socure
- group: design
  title: DocV Webhooks
  type: Webhooks
  url: https://developer.socure.com/docs/webhooks/docv-events
- group: operate
  title: Customer Help Center
  type: Support
  url: https://help.socure.com
- group: docs
  title: RiskOS Documentation
  type: Documentation
  url: https://help.socure.com/riskos/docs
- group: docs
  title: GovCloud Developer Portal
  type: Documentation
  url: https://developer.socure.us
- group: commercial
  href: https://artifacts.apis.io/socure/plans/socure-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/socure-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/socure/rate-limits/socure-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/socure-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/socure/finops/socure-finops.yml
  title: ''
  type: FinOps
  url: finops/socure-finops.yml
- group: design
  href: https://artifacts.apis.io/socure/vocabulary/socure-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/socure-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/socure/rules/socure-rules.yml
  title: ''
  type: SpectralRules
  url: rules/socure-rules.yml
created: '2026-05-25'
description: Socure is the leading vertically-integrated digital identity verification and fraud-prevention platform, used by 3,000+ banks, fintechs, crypto exchanges, marketplaces, gaming operators, and public-sector agencies. The ID+ API exposes Socure's KYC, document verification (DocV), Sigma fraud models, RiskScore (email / phone / address), Global Watchlist screening, Deceased Check, eCBSV, Digital Intelligence (SigmaDevice), Graph Intelligence, Account Intelligence, Prefill, and Decision modules through a single multi-module REST call, complemented by the RiskOS orchestration platform, native mobile SDKs, and webhook event streams. Socure is headquartered in Incline Village, Nevada with origins in New York City.
examples:
- key_count: 2
  name: Socure Docv Create Transaction Example
  slug: socure-docv-create-transaction-example
- key_count: 5
  name: Socure Docv Webhook Example
  slug: socure-docv-webhook-example
- key_count: 2
  name: Socure Idplus Kyc Example
  slug: socure-idplus-kyc-example
features:
- Vertically integrated digital identity verification and fraud prevention platform
- ID+ unified multi-module REST API — pass `modules` array in one request to combine KYC, fraud, risk, and document verification
- Socure Verify (KYC) with industry-leading auto-approval rates and inclusive coverage
- Sigma Identity Fraud, Sigma Synthetic Fraud, and Sigma First-Party Fraud risk scores
- Email RiskScore, Phone RiskScore, and Address RiskScore for low-friction risk signals
- Predictive DocV with biometric face match, liveness detection, and webhook-driven session lifecycle
- Global Watchlist Screening with continuous Monitoring across OFAC, UN, EU, HMT, DFAT, PEP, and adverse media
- Deceased Check against SSA Death Master File and proprietary deceased records
- eCBSV — instant electronic Consent Based SSN Verification with the Social Security Administration
- Digital Intelligence (SigmaDevice SDK) for device fingerprinting and behavioral biometrics
- Graph Intelligence — Network Identity Graph features surfaced as request-time attributes
- Account Intelligence — bank account ownership and status verification
- Prefill — SSN/ITIN autofill to reduce onboarding friction
- Decision module — deterministic rule-based accept/reject/review/refer/resubmit outcomes
- RiskOS orchestration platform (Enterprise and Launch deployment models)
- Native iOS, Android, Web, and React Native SDKs for DocV and SigmaDevice
- Webhook event streams for DocV session lifecycle and Watchlist Monitoring alerts
- SOC 2 Type II, ISO 27001, PCI-DSS, and US FedRAMP-aligned GovCloud environment (developer.socure.us)
- Available globally with country-specific coverage across US, Canada, UK, EU, and LATAM
finops:
- has_sources: true
  method: derived
  name: Socure Finops
  primary_unit: evaluation
  service_category: ''
  slug: socure-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/socure.png
json_schemas:
- name: Socure ID+ Request
  property_count: 18
  slug: socure-idplus-request
- name: Socure ID+ Response
  property_count: 9
  slug: socure-idplus-response
json_structures:
- name: Socure Idplus Structure
  property_count: 0
  slug: socure-idplus-structure
jsonld:
- class_count: 32
  name: Socure Context
  property_count: 2
  slug: socure-context
layout: provider
modified: '2026-09-16'
name: Socure
nav: Providers
network: true
overview: 'Socure publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Alerts API, Monitoring API, Transactions API, and 2 more. Tagged areas include Orchestration, Workflows, Identity Verification, Fraud Prevention, and Alerts.


  The Socure catalog on APIs.io includes 3 event-driven AsyncAPI specifications, 1 JSON-LD context, and 3 Spectral governance rulesets.


  Socure''s developer surface includes changelog, API reference, authentication, developer portal, documentation, getting-started guide, pricing, and 69 more developer resources.'
plans:
- name: Socure Plans Pricing
  plan_count: 6
  slug: socure-plans-pricing
- name: Socure Price Estimates
  plan_count: 0
  slug: socure-price-estimates
random_paper: 17
rate_limits:
- limit_count: 4
  name: Socure Rate Limits
  slug: socure-rate-limits
rules:
- authorship: generated
  effective_rule_count: 32
  extends:
  - spectral:asyncapi
  name: Socure — asyncapi rules
  rule_count: 5
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 4
  slug: socure-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Socure — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: socure-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 48
  extends:
  - spectral:oas
  name: Socure API Rules
  rule_count: 7
  severity_counts:
    error: 3
    hint: 0
    info: 1
    warn: 3
  slug: socure-rules
score:
  band: exemplar
  composite: 68.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.57
      facet: regulatory
      mean: 15.1
      score: 38.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 65.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 68.14
  coverage:
    artifact_dirs: 41
    catalog_earned: 79.0
    catalog_earned_first_party: 12.0
    catalog_gap: 36.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 80.9
    contract_governance: 31.8
    contract_quality: 63.6
    developer_ergonomics: 75.0
    discoverability: 69.6
    operational_transparency: 57.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 68.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 38.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/socure/socure-2026-06-20T194123.png
security:
- kind: authentication
  name: Socure Authentication
  slug: socure-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Socure Domain Security
  slug: socure-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Socure Vulnerability Disclosure
  slug: socure-vulnerability-disclosure
  summary_line: Bugcrowd
- kind: trust-center
  name: Socure Trust Center
  slug: socure-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018, FedRAMP
skill_count: 2
skills:
- name: socure-create-verify-get-transaction
  slug: socure-create-verify-get-transaction
  url: https://artifacts.apis.io/socure/skills/socure-create-verify-get-transaction.md
- name: socure-monitoring-profile-lifecycle
  slug: socure-monitoring-profile-lifecycle
  url: https://artifacts.apis.io/socure/skills/socure-monitoring-profile-lifecycle.md
slug: socure
tags:
- Orchestration
- Workflows
- Identity Verification
- Fraud Prevention
- Alerts
- Monitoring
- KYC
website: https://www.socure.com/
---
