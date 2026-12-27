---
access_model:
  confidence: high
  label: Enterprise · contact sales
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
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
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://api-sandbox.c008-m008-us.fraud.net
  baseurl_source: declared
  description: The Banking / Fintech API from Fraud.net — 3 operation(s) for banking / fintech.
  name: Fraud.net Banking / Fintech API
  phrasing_intents:
  - id: check-transaction-bank
    intent: Score a bank transaction for fraud
    question: What risk score does a bank transaction get before I approve it?
  - id: update-bank-transaction
    intent: Update a bank transaction
    question: Can I update a bank transaction after scoring it?
  - id: POST_v2-risk-account-loan
    intent: Score a loan application
    question: What risk score does a loan application get?
  - id: PATCH_v2-risk-account-loan
    intent: Update a loan application
    question: Can I update a loan application after scoring it?
  - id: post-v2-risk-transaction-banking_marketplace
    intent: Score a marketplace transaction
    question: What risk score does a marketplace transaction get?
  - id: patch-v2-risk-transaction-banking_marketplace
    intent: Update a marketplace transaction
    question: Can I update a marketplace transaction after scoring it?
  phrasing_ops: 6
  slug: fraud-net-banking-fintech-api
- baseURL: https://api-sandbox.c008-m008-us.fraud.net
  baseurl_source: declared
  description: The Commerce API from Fraud.net — 4 operation(s) for commerce.
  name: Fraud.net Commerce API
  phrasing_intents:
  - id: POST_v2-risk-order-ecommerce
    intent: Check the fraud risk of an ecommerce order
    question: Is this ecommerce order a fraud risk?
  - id: PATCH_risk-order
    intent: Update an order's status
    question: How do I tell Fraud.net the status of an order changed?
  - id: POST_v2-risk-order-marketplace
    intent: Check the fraud risk of a marketplace order
    question: Is this peer-to-peer marketplace order a fraud risk?
  - id: POST_travel-check
    intent: Check the fraud risk of a travel order
    question: Is this travel ticket order a fraud risk?
  phrasing_ops: 4
  slug: fraud-net-commerce-api
- baseURL: https://api-sandbox.c008-m008-us.fraud.net
  baseurl_source: declared
  description: The Identity API from Fraud.net — 2 operation(s) for identity.
  name: Fraud.net Identity API
  phrasing_intents:
  - id: POST_v2-transaction-account-application
    intent: Check an account application for fraud
    question: How do I check a new account application for fraud risk?
  - id: PATCH_v2-transaction-account-application
    intent: Update an account application
    question: How do I update an account application after a fraud check?
  - id: POST_v2-account-login
    intent: Check a login for fraud
    question: How do I check a login for fraud risk?
  phrasing_ops: 3
  slug: fraud-net-identity-api
artifact_total: 15
asyncapis:
- description: ''
  name: Fraud Net Webhooks
  slug: fraud-net-webhooks
common:
- group: other
  href: https://artifacts.apis.io/fraud-net/capabilities/fraud-net-capability-edges.yml
  title: Fraud.net Business Capability Map
  type: CapabilityMap
  url: capabilities/fraud-net-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/fraud-net/plans/fraud-net-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fraud-net-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/fraud-net/rate-limits/fraud-net-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fraud-net-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/fraud-net/finops/fraud-net-finops.yml
  title: ''
  type: FinOps
  url: finops/fraud-net-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.fraud.net/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api-docs.fraud.net/
- group: docs
  title: ''
  type: Documentation
  url: https://api-docs.fraud.net/docs/public-apis/b2edb775739e6-api-documentation
- group: docs
  title: ''
  type: APIReference
  url: https://api-docs.fraud.net/docs/public-apis/b95a796f3265e-api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://www.fraud.net/onboarding
- group: operate
  title: ''
  type: Support
  url: https://www.fraud.net/company/contact
- group: company
  title: ''
  type: Blog
  url: https://www.fraud.net/resource-center
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/fraudnet
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/fraud-net
- group: start
  title: ''
  type: SignUp
  url: https://www.fraud.net/demo-request
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.fraud.net/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fraud.net/privacy-policy
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.fraud.net/trust-center
- group: auth
  title: ''
  type: Compliance
  url: https://www.fraud.net/trust-center
- group: operate
  title: ''
  type: StatusPage
  url: https://status.fraud.net/
- group: operate
  title: ''
  type: ChangeLog
  url: https://releasenotes.fraud.net/
- group: auth
  href: https://artifacts.apis.io/fraud-net/authentication/fraud-net-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fraud-net-authentication.yml
- group: design
  href: https://artifacts.apis.io/fraud-net/conventions/fraud-net-conventions.yml
  title: ''
  type: Conventions
  url: conventions/fraud-net-conventions.yml
- group: design
  href: https://artifacts.apis.io/fraud-net/conventions/fraud-net-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/fraud-net-conventions.yml
- group: design
  href: https://artifacts.apis.io/fraud-net/errors/fraud-net-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fraud-net-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fraud-net/lifecycle/fraud-net-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/fraud-net-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/fraud-net/conformance/fraud-net-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fraud-net-conformance.yml
- group: design
  href: https://artifacts.apis.io/fraud-net/data-model/fraud-net-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fraud-net-data-model.yml
- group: other
  href: https://artifacts.apis.io/fraud-net/overlays/fraud-net-public-apis-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/fraud-net-public-apis-overlay.yaml
- group: build
  href: https://artifacts.apis.io/fraud-net/packages/fraud-net-packages.yml
  title: ''
  type: Packages
  url: packages/fraud-net-packages.yml
- group: build
  href: https://artifacts.apis.io/fraud-net/packages/fraud-net-packages.yml
  title: ''
  type: SDKs
  url: packages/fraud-net-packages.yml
- group: design
  href: https://artifacts.apis.io/fraud-net/components/fraud-net-components.yml
  title: ''
  type: Components
  url: components/fraud-net-components.yml
- group: agent
  href: https://artifacts.apis.io/fraud-net/llms/fraud-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fraud-net-llms.txt
- group: agent
  href: https://artifacts.apis.io/fraud-net/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/fraud-net/asyncapi/fraud-net-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/fraud-net-webhooks.yml
- group: start
  href: https://artifacts.apis.io/fraud-net/sandbox/fraud-net-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/fraud-net-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/fraud-net/security/fraud-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fraud-net-domain-security.yml
- group: operate
  href: https://artifacts.apis.io/fraud-net/changelog/fraud-net-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/fraud-net-changelog.yml
- group: commercial
  href: https://artifacts.apis.io/fraud-net/terms/fraud-net-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/fraud-net-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/fraud-net/privacy/fraud-net-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/fraud-net-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/fraud-net/compliance/fraud-net-compliance.yml
  title: ''
  type: Attestations
  url: compliance/fraud-net-compliance.yml
- group: docs
  href: https://artifacts.apis.io/fraud-net/ai-preferences/fraud-net-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/fraud-net-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/fraud-net/data-license/fraud-net-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/fraud-net-data-license.yml
created: '2024-11-13'
description: 'Fraud.net (FraudNet) is an enterprise fraud, risk and compliance platform used by payment processors, acquirers, PSPs, fintechs, banks and digital commerce platforms. Its Public API is a risk-decisioning surface: Check operations submit a transaction, order, loan application, account application or login for real-time scoring, and Update operations relay the eventual outcome (approved, declined, chargeback, fraud disposition) back so the models keep learning. Every Check returns a 0-100 risk score, a risk group and rule tags, drawn from supervised models, anomaly detection and a global anti-fraud network, alongside device fingerprinting, identity, entity screening and AML/KYC-adjacent compliance workflows.'
finops:
- has_sources: true
  method: derived
  name: Fraud.net Finops
  primary_unit: ''
  service_category: ''
  slug: fraud-net-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fraud-net.png
layout: provider
modified: '2026-09-10'
name: Fraud.net
nav: Providers
network: true
overview: 'Fraud.net publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Banking / Fintech API, Commerce API, and Identity API. Tagged areas include Fraud Prevention, Risk Management, Commerce, Payments, and Security.


  The Fraud.net catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Fraud.net''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, signup flow, changelog, and 35 more developer resources.'
plans:
- name: Fraud.net Plans Pricing
  plan_count: 0
  slug: fraud-net-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 0
  name: Fraud.net Rate Limits
  slug: fraud-net-rate-limits
rules:
- authorship: unmarked
  effective_rule_count: 0
  extends: []
  name: Fraud.net API Rules
  rule_count: 0
  severity_counts:
    error: 0
    hint: 0
    info: 0
    warn: 0
  slug: fraud-net-rules
score:
  band: developing
  composite: 51.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.39
      facet: regulatory
      mean: 20.4
      score: 23.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.52
  coverage:
    artifact_dirs: 38
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 18.2
    contract_quality: 52.6
    developer_ergonomics: 71.5
    discoverability: 73.2
    operational_transparency: 26.2
  previous_composite: 51.5
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 23.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/fraud-net/fraud-net-2026-06-20T181510.png
security:
- kind: authentication
  name: Fraud.net Authentication
  slug: fraud-net-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Fraud.net Domain Security
  slug: fraud-net-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Fraud.net Vulnerability Disclosure
  slug: fraud-net-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: Fraud.net Trust Center
  slug: fraud-net-trust-center
  summary_line: SOC 2 Type II, ISO 27001, PCI DSS, HIPAA, GDPR, NIST 800-53, NTIS
skill_count: 3
skills:
- name: Score a bank or processor transaction and report its outcome
  slug: fraud-net-score-bank-transaction
  url: https://artifacts.apis.io/fraud-net/skills/fraud-net-score-bank-transaction.md
- name: Score an ecommerce order and report its outcome
  slug: fraud-net-score-ecommerce-order
  url: https://artifacts.apis.io/fraud-net/skills/fraud-net-score-ecommerce-order.md
- name: Screen an account application and its logins
  slug: fraud-net-screen-identity-events
  url: https://artifacts.apis.io/fraud-net/skills/fraud-net-screen-identity-events.md
slug: fraud-net
tags:
- Fraud Prevention
- Risk Management
- Commerce
- Payments
- Security
- Compliance
- Identity
- Banking
- Machine Learning
website: https://www.fraud.net/
---
