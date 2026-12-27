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
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 50.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: SEON Agentic Access
  operation_count: 7
  slug: seon-tech-agentic-access
  summary_line: 7 operations · 5 acting
api_count: 11
apis:
- description: SEON Device Intelligence is the device-fingerprinting product surfaced through JavaScript, iOS, Android, Flutter, React Native, Cordova, and Unity SDKs. Captured device signals (True Device ID, hashes
  name: SEON Device Intelligence
  slug: device-intelligence
- description: SEON Identity Verification (IDV) is an AI-powered identity verification product combining document checks, biometric liveness, and enriched fraud signals. Integration is via native iOS and Android SDK
  name: SEON Identity Verification
  slug: idv
- description: SEON Orchestration lets customers compose multi-step fraud, KYC, and risk workflows that combine SEON enrichment with third-party providers. Integration is via the Orchestration SDKs for iOS, Android,
  name: SEON Orchestration
  slug: orchestration
- description: User Session Monitoring streams in-session behavioral, device, and risk signals for continuous account-takeover and session-hijacking detection across web, iOS, and Android. Delivered via dedicated St
  name: SEON User Session Monitoring
  slug: user-session-monitoring
- baseURL: https://api.seon.io/SeonRestService/fraud-api/v2/
  baseurl_source: declared
  description: The AML API from SEON — 1 operation(s) for aml.
  name: SEON AML API
  phrasing_intents:
  - id: submitAmlCheck
    intent: Screen a user against PEP and sanctions lists
    question: How do I screen a customer against Politically Exposed Persons and sanctions lists?
  phrasing_ops: 1
  slug: seon-tech-aml-api
- baseURL: https://api.seon.io/SeonRestService/fraud-api/v2/
  baseurl_source: declared
  description: The BIN API from SEON — 1 operation(s) for bin.
  name: SEON BIN API
  phrasing_intents:
  - id: lookupBin
    intent: Look up a card's bank and country from its BIN
    question: Which bank issued a card starting with a given BIN?
  phrasing_ops: 1
  slug: seon-tech-bin-api
- baseURL: https://api.seon.io/SeonRestService/fraud-api/v2/
  baseurl_source: declared
  description: The Email API from SEON — 1 operation(s) for email.
  name: SEON Email API
  phrasing_intents:
  - id: enrichEmail
    intent: Get insights about an email address
    question: What is the digital footprint of an email address?
  phrasing_ops: 1
  slug: seon-tech-email-api
- baseURL: https://api.seon.io/SeonRestService/fraud-api/v2/
  baseurl_source: declared
  description: The Fraud API from SEON — 1 operation(s) for fraud.
  name: SEON Fraud API
  phrasing_intents:
  - id: submitFraudCheck
    intent: Evaluate a transaction for fraud
    question: Can I get a fraud risk score for a transaction in one call?
  phrasing_ops: 1
  slug: seon-tech-fraud-api
- baseURL: https://api.seon.io/SeonRestService/fraud-api/v2/
  baseurl_source: declared
  description: The IP API from SEON — 1 operation(s) for ip.
  name: SEON IP API
  phrasing_intents:
  - id: lookupIp
    intent: Get intelligence on an IP address
    question: What flags and history does a given IP address have?
  phrasing_ops: 1
  slug: seon-tech-ip-api
- baseURL: https://api.seon.io/SeonRestService/fraud-api/v2/
  baseurl_source: declared
  description: The Phone API from SEON — 1 operation(s) for phone.
  name: SEON Phone API
  phrasing_intents:
  - id: enrichPhone
    intent: Get phone number intelligence
    question: How risky is a phone number?
  phrasing_ops: 1
  slug: seon-tech-phone-api
- baseURL: https://api.seon.io/SeonRestService/fraud-api/v2/
  baseurl_source: declared
  description: Transaction outcome labeling for machine-learning feedback.
  name: SEON Labels API
  phrasing_intents:
  - id: labelTransactions
    intent: Label scored transactions with fraud outcomes
    question: How do I tell SEON which of my scored transactions were actually fraudulent?
  phrasing_ops: 1
  slug: seon-tech-labels-api
artifact_total: 36
asyncapis:
- description: ''
  name: Seon Tech Webhooks
  slug: seon-tech-webhooks
collections:
- collection_type: open
  name: SEON AML API
  slug: open-seon-tech-aml-api
- collection_type: open
  name: SEON AML BIN API
  slug: open-seon-tech-bin-api
- collection_type: open
  name: SEON AML Email API
  slug: open-seon-tech-email-api
- collection_type: open
  name: SEON AML Fraud API
  slug: open-seon-tech-fraud-api
- collection_type: open
  name: SEON AML IP API
  slug: open-seon-tech-ip-api
- collection_type: open
  name: SEON REST AML Labels API
  slug: open-seon-tech-labels-api
- collection_type: open
  name: SEON AML Phone API
  slug: open-seon-tech-phone-api
- collection_type: open
  name: SEON API
  slug: open-seon-tech
- collection_type: open
  name: SEON REST API
  slug: open-seon
common:
- group: agent
  href: https://artifacts.apis.io/seon-tech/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://seon.io/legal-and-security/terms-conditions-for-in-person-events/
- group: design
  href: https://artifacts.apis.io/seon-tech/rules/seon-tech-rules.yml
  title: ''
  type: Spectral
  url: rules/seon-tech-rules.yml
- group: design
  href: https://artifacts.apis.io/seon-tech/json-ld/seon-tech-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/seon-tech-context.jsonld
- group: design
  href: https://artifacts.apis.io/seon-tech/vocabulary/seon-tech-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/seon-tech-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/seon-tech/asyncapi/seon-tech-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/seon-tech-webhooks.yml
- group: design
  href: https://artifacts.apis.io/seon-tech/data-model/seon-tech-data-model.yml
  title: ''
  type: DataModel
  url: data-model/seon-tech-data-model.yml
- group: operate
  href: https://artifacts.apis.io/seon-tech/changelog/seon-tech-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/seon-tech-changelog.yml
- group: start
  href: https://artifacts.apis.io/seon-tech/sandbox/seon-tech-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/seon-tech-sandbox.yml
- group: design
  href: https://artifacts.apis.io/seon-tech/errors/seon-tech-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/seon-tech-problem-types.yml
- group: design
  href: https://artifacts.apis.io/seon-tech/conformance/seon-tech-conformance.yml
  title: ''
  type: Conformance
  url: conformance/seon-tech-conformance.yml
- group: agent
  href: https://artifacts.apis.io/seon-tech/llms/seon-tech-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/seon-tech-llms.txt
- group: other
  href: https://artifacts.apis.io/seon-tech/a2a/seon-tech-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/seon-tech-a2a.yml
- group: agent
  href: https://artifacts.apis.io/seon-tech/mcp/seon-tech-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/seon-tech-mcp.yml
- group: agent
  href: https://artifacts.apis.io/seon-tech/well-known/seon-tech-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/seon-tech-well-known.yml
- group: other
  href: https://artifacts.apis.io/seon-tech/hosts/seon-tech-hosts.yml
  title: ''
  type: Hosts
  url: hosts/seon-tech-hosts.yml
- group: other
  href: https://artifacts.apis.io/seon-tech/vendors/seon-tech-vendors.yml
  title: ''
  type: Vendors
  url: vendors/seon-tech-vendors.yml
- group: build
  href: https://artifacts.apis.io/seon-tech/packages/seon-tech-packages.yml
  title: ''
  type: Packages
  url: packages/seon-tech-packages.yml
- group: company
  title: ''
  type: Newsroom
  url: https://seon.io/resources/news/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/seon/overview
- group: other
  href: https://artifacts.apis.io/seon-tech/capabilities/seon-tech-capability-edges.yml
  title: SEON Business Capability Map
  type: CapabilityMap
  url: capabilities/seon-tech-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/seon-tech/agentic-access/seon-tech-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/seon-tech-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/seon-tech/security/seon-tech-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/seon-tech-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/seon-tech/security/seon-tech-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/seon-tech-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/seon-tech/authentication/seon-tech-authentication.yml
  title: ''
  type: Authentication
  url: authentication/seon-tech-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://seon.io/
- group: start
  title: ''
  type: Portal
  url: https://docs.seon.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.seon.io/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.seon.io/getting-started
- group: auth
  title: ''
  type: Authentication
  url: https://docs.seon.io/api-reference/introduction
- group: start
  title: ''
  type: Login
  url: https://admin.seon.io/
- group: commercial
  title: ''
  type: Pricing
  url: https://seon.io/pricing/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.seon.io/
- group: company
  title: ''
  type: Blog
  url: https://seon.io/resources/
- group: company
  title: ''
  type: BlogRSS
  url: https://seon.io/resources/feed/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://seon.io/privacy-policy/
- group: auth
  title: ''
  type: ResponsibleDisclosure
  url: https://seon.io/rdp/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/seontechnologies
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/seon-tech
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/seon_tech
- group: company
  title: ''
  type: Crunchbase
  url: https://www.crunchbase.com/organization/seon-technologies
- group: build
  title: ''
  type: Integrations
  url: https://seon.io/partners/
- group: company
  title: ''
  type: Careers
  url: https://seon.io/careers/
- group: operate
  title: ''
  type: ContactUs
  url: https://seon.io/contact-us/
- group: operate
  title: ''
  type: Support
  url: https://seon.io/contact-us/
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.seon.io/llms.txt
- group: commercial
  href: https://artifacts.apis.io/seon-tech/plans/seon-tech-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/seon-tech-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/seon-tech/rate-limits/seon-tech-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/seon-tech-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/seon-tech/finops/seon-tech-finops.yml
  title: ''
  type: FinOps
  url: finops/seon-tech-finops.yml
- group: other
  href: https://artifacts.apis.io/seon-tech/privacy/seon-tech-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/seon-tech-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/seon-tech/compliance/seon-tech-compliance.yml
  title: ''
  type: Attestations
  url: compliance/seon-tech-compliance.yml
coverage:
  checked: '2026-12-11'
  detail: SEON's API documentation at https://docs.seon.io is served as a Mintlify JavaScript app, with no accessible OpenAPI/AsyncAPI/GraphQL spec.
  evidence:
  - status: 308
    url: https://docs.seon.io/api-reference
  reason: js-rendered-docs
  state: unreadable
created: '2026-05-25'
description: SEON is a Budapest-headquartered fraud prevention, AML compliance, and digital footprint analysis platform that exposes a modular REST API for fraud scoring, identity verification, email enrichment, phone enrichment, IP intelligence, BIN lookup, AML screening, device intelligence, and identity verification (IDV). SEON combines real-time enrichment of email, phone, IP, BIN, and device signals with customer-defined rules and machine learning to score risk and prevent fraud, account takeover, multi-accounting, and money laundering across digital channels.
finops:
- has_sources: true
  method: derived
  name: SEON Finops
  primary_unit: subscription
  service_category: ''
  slug: seon-tech-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/seon-tech.png
json_schemas:
- name: GenericRequest
  property_count: 0
  slug: seon-tech-generic-request
- name: GenericResponse
  property_count: 0
  slug: seon-tech-generic-response
- name: LabelRequest
  property_count: 1
  slug: seon-tech-label-request
jsonld:
- class_count: 3
  name: Seon Tech Context
  property_count: 5
  slug: seon-tech-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.seon.io over HTTP.
  name: SEON MCP Server
  slug: seon-tech
modified: '2026-08-08'
name: SEON
nav: Providers
network: true
overview: 'SEON is listed with 11 APIs on the [APIs.io](https://apis.io/) network, including AML API, BIN API, Email API, and 8 more. Tagged areas include AML Compliance, Device Intelligence, Digital Footprint, Fraud Prevention, and Identity Verification.


  The SEON catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  SEON''s developer surface includes changelog, sandbox, authentication, developer portal, documentation, getting-started guide, pricing, and 44 more developer resources.'
plans:
- name: SEON Plans Pricing
  plan_count: 2
  slug: seon-tech-plans-pricing
- name: SEON Price Estimates
  plan_count: 0
  slug: seon-tech-price-estimates
random_paper: 22
rate_limits:
- limit_count: 5
  name: SEON Rate Limits
  slug: seon-tech-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: SEON API Rules
  rule_count: 60
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 1
  slug: seon-tech-rules
score:
  band: strong
  composite: 64.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.14
      facet: regulatory
      mean: 15.1
      score: 22.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 63.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.24
  coverage:
    artifact_dirs: 43
    catalog_earned: 68.8
    catalog_earned_first_party: 8.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 66.0
    contract_governance: 35.6
    contract_quality: 68.9
    developer_ergonomics: 79.5
    discoverability: 73.3
    operational_transparency: 45.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - hungary
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - cee
    - europe
  previous_composite: 64.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/seon-tech/seon-tech-2026-06-20T193713.png
security:
- kind: authentication
  name: SEON Authentication
  slug: seon-tech-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: SEON Domain Security
  slug: seon-tech-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: SEON Trust Center
  slug: seon-tech-trust-center
  summary_line: trust center published
skill_count: 1
skills:
- name: fraud-check
  slug: seon-tech-fraud-check
  url: https://artifacts.apis.io/seon-tech/skills/seon-tech-fraud-check.md
slug: seon-tech
tags:
- AML Compliance
- Device Intelligence
- Digital Footprint
- Fraud Prevention
- Identity Verification
- Risk Scoring
website: https://seon.io/
---
