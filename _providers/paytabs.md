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
  band: agent-aware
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
    error_semantics: documented
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: PayTabs Agentic Access
  operation_count: 2
  slug: paytabs-agentic-access
  summary_line: 2 operations · 1 acting
api_count: 1
apis:
- baseURL: https://secure.paytabs.com
  baseurl_source: declared
  description: Create and manage transactions.
  name: PayTabs Payments API
  phrasing_intents:
  - id: createPaymentRequest
    intent: Start a payment or act on a transaction
    question: How do I start a hosted card payment page for a cart with PayTabs?
  phrasing_ops: 1
  slug: paytabs-payments-api
- baseURL: https://secure.paytabs.com
  baseurl_source: declared
  description: Query and manage existing transactions.
  name: PayTabs Transactions API
  phrasing_intents:
  - id: queryTransaction
    intent: Check the status of a transaction
    question: What is the current state of a transaction I already ran?
  phrasing_ops: 1
  slug: paytabs-transactions-api
artifact_total: 19
asyncapis:
- description: 'PayTabs delivers transaction outcomes to merchants via server-to-server HTTP POST notifications. There are two flavors of the same payload: the Callback (a one-time notification whose URL is passed pe'
  name: PayTabs IPN / Callback Notifications
  slug: paytabs-webhooks-asyncapi
collections:
- collection_type: postman
  name: PayTabs PT2 Payments API
  slug: postman-paytabs-payments-api
- collection_type: postman
  name: PayTabs PT2 Payments Transactions API
  slug: postman-paytabs-transactions-api
- collection_type: open
  name: PayTabs PT2 Payments API
  slug: open-paytabs-payments-api
- collection_type: open
  name: PayTabs PT2 Payments Transactions API
  slug: open-paytabs-transactions-api
common:
- group: other
  href: https://artifacts.apis.io/paytabs/capabilities/paytabs-capability-edges.yml
  title: PayTabs Business Capability Map
  type: CapabilityMap
  url: capabilities/paytabs-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/paytabs/overview
- group: agent
  href: https://artifacts.apis.io/paytabs/agentic-access/paytabs-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/paytabs-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/paytabs/security/paytabs-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/paytabs-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/paytabs/security/paytabs-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/paytabs-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/paytabs/security/paytabs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/paytabs-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/paytabs/authentication/paytabs-authentication.yml
  title: ''
  type: Authentication
  url: authentication/paytabs-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/paytabscom
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/paytabs
- group: company
  title: ''
  type: Website
  url: https://paytabs.com/en/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.paytabs.com/
- group: commercial
  href: https://artifacts.apis.io/paytabs/plans/paytabs-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/paytabs-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/paytabs/rate-limits/paytabs-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/paytabs-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/paytabs/finops/paytabs-finops.yml
  title: ''
  type: FinOps
  url: finops/paytabs-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://paytabs.com/news/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.paytabs.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.paytabs.com/PT2-API-Endpoints/Introduction/
- group: docs
  title: ''
  type: APIReference
  url: https://documenter.getpostman.com/view/14575178/TWDRtfWG
- group: build
  title: ''
  type: Postman
  url: https://documenter.getpostman.com/view/14575178/TWDRtfWG
- group: operate
  title: ''
  type: Support
  url: https://support.paytabs.com/en/support/home
- group: commercial
  title: ''
  type: Pricing
  url: https://paytabs.com/en/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://merchant.paytabs.com/merchant/register
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ai.paytabs.com/en/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ai.paytabs.com/en/privacy-policy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.paytabs.com/
- group: auth
  title: ''
  type: Security
  url: https://ai.paytabs.com/en/security-compliance/
- group: auth
  title: ''
  type: Compliance
  url: https://ai.paytabs.com/en/security-compliance/
- group: build
  href: https://artifacts.apis.io/paytabs/packages/paytabs-packages.yml
  title: ''
  type: Packages
  url: packages/paytabs-packages.yml
- group: build
  href: https://artifacts.apis.io/paytabs/packages/paytabs-packages.yml
  title: ''
  type: SDKs
  url: packages/paytabs-packages.yml
- group: agent
  href: https://artifacts.apis.io/paytabs/mcp/paytabs-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/paytabs-mcp.yml
- group: agent
  href: https://artifacts.apis.io/paytabs/llms/paytabs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/paytabs-llms.txt
- group: other
  href: https://artifacts.apis.io/paytabs/overlays/paytabs-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/paytabs-openapi-overlay.yaml
- group: design
  href: https://artifacts.apis.io/paytabs/conformance/paytabs-conformance.yml
  title: ''
  type: Conformance
  url: conformance/paytabs-conformance.yml
- group: design
  href: https://artifacts.apis.io/paytabs/errors/paytabs-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/paytabs-problem-types.yml
- group: build
  href: https://artifacts.apis.io/paytabs/errors/paytabs-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/paytabs-decline-codes.yml
- group: design
  href: https://artifacts.apis.io/paytabs/lifecycle/paytabs-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/paytabs-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/paytabs/conventions/paytabs-conventions.yml
  title: ''
  type: Conventions
  url: conventions/paytabs-conventions.yml
- group: design
  href: https://artifacts.apis.io/paytabs/conventions/paytabs-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/paytabs-conventions.yml
- group: design
  href: https://artifacts.apis.io/paytabs/data-model/paytabs-data-model.yml
  title: ''
  type: DataModel
  url: data-model/paytabs-data-model.yml
- group: docs
  href: https://artifacts.apis.io/paytabs/asyncapi/paytabs-webhooks-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/paytabs-webhooks-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/paytabs/asyncapi/paytabs-webhooks-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/paytabs-webhooks-asyncapi.yml
- group: start
  href: https://artifacts.apis.io/paytabs/sandbox/paytabs-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/paytabs-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/paytabs/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/paytabs/terms/paytabs-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/paytabs-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/paytabs/privacy/paytabs-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/paytabs-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/paytabs/compliance/paytabs-compliance.yml
  title: ''
  type: Attestations
  url: compliance/paytabs-compliance.yml
- group: other
  href: https://artifacts.apis.io/paytabs/eligibility/paytabs-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/paytabs-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/paytabs/data-license/paytabs-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/paytabs-data-license.yml
created: '2026-07-17'
description: PayTabs is a Saudi-built payment orchestration and gateway provider serving merchants across MENA. The PT2 REST API accepts cards and local methods (mada, Meeza, KNET, OmanNet, Benefit, STC Pay, urpay) plus Apple Pay, Google Pay and Samsung Pay through hosted, managed and own-form flows, with tokenization, recurring billing and invoicing. The API is served on region-specific hosts and authenticated with a merchant server key.
finops:
- has_sources: true
  method: derived
  name: PayTabs Finops
  primary_unit: transaction
  service_category: ''
  slug: paytabs-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/paytabs.png
layout: provider
modified: '2026-07-17'
name: PayTabs
nav: Providers
network: true
overview: 'PayTabs publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Payments API and Transactions API. Tagged areas include Payments, Payment Gateway, Fintech, MENA, and Saudi Arabia.


  The PayTabs catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  PayTabs'' developer surface includes authentication, documentation, engineering blog, getting-started guide, API reference, support, pricing, and 41 more developer resources.'
plans:
- name: PayTabs Plans Pricing
  plan_count: 5
  slug: paytabs-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 2
  name: PayTabs Rate Limits
  slug: paytabs-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: PayTabs API Rules
  rule_count: 55
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 1
  slug: paytabs-rules
score:
  band: strong
  composite: 59.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.08
      facet: regulatory
      mean: 19.5
      score: 33.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.46
  coverage:
    artifact_dirs: 41
    catalog_earned: 58.5
    catalog_earned_first_party: 12.0
    catalog_gap: 56.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 31.8
    contract_quality: 55.2
    developer_ergonomics: 76.2
    discoverability: 66.1
    operational_transparency: 28.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - saudi-arabia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  previous_composite: 59.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 33.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/paytabs/paytabs-2026-08-07T191705.png
security:
- kind: authentication
  name: PayTabs Authentication
  slug: paytabs-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: PayTabs Domain Security
  slug: paytabs-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: PayTabs Vulnerability Disclosure
  slug: paytabs-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: PayTabs Trust Center
  slug: paytabs-trust-center
  summary_line: PCI DSS Level 1, EMV 3-D Secure 2 (Modirum), mada / Saudi National Payment Gateway certified
skill_count: 3
skills:
- name: Accept a hosted-page payment
  slug: paytabs-accept-hosted-payment
  url: https://artifacts.apis.io/paytabs/skills/paytabs-accept-hosted-payment.md
- name: Query a transaction and refund it
  slug: paytabs-query-and-refund
  url: https://artifacts.apis.io/paytabs/skills/paytabs-query-and-refund.md
- name: Tokenize a card and charge it recurringly
  slug: paytabs-tokenize-and-recurring-charge
  url: https://artifacts.apis.io/paytabs/skills/paytabs-tokenize-and-recurring-charge.md
slug: paytabs
tags:
- Payments
- Payment Gateway
- Fintech
- MENA
- Saudi Arabia
- Cards
- mada
website: https://paytabs.com/en/
---
