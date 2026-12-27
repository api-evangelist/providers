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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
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
    idempotency: verified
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 53.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 16
  human_in_the_loop: 0
  name: Credilinq.ai Agentic Access
  operation_count: 31
  slug: credilinqai-agentic-access
  summary_line: 31 operations · 16 acting
api_count: 1
apis:
- baseURL: https://api.credilinq.ai
  baseurl_source: declared
  description: The Authentication API from Credilinq.ai — 1 operation(s) for authentication.
  name: Credilinq.ai Authentication API
  slug: credilinqai-authentication-api
- baseURL: https://api.credilinq.ai
  baseurl_source: declared
  description: The Customers API from Credilinq.ai — 4 operation(s) for customers.
  name: Credilinq.ai Customers API
  slug: credilinqai-customers-api
- baseURL: https://api.credilinq.ai
  baseurl_source: declared
  description: The KYC API from Credilinq.ai — 8 operation(s) for kyc.
  name: Credilinq.ai KYC API
  slug: credilinqai-kyc-api
- baseURL: https://api.credilinq.ai
  baseurl_source: declared
  description: The Loans API from Credilinq.ai — 4 operation(s) for loans.
  name: Credilinq.ai Loans API
  slug: credilinqai-loans-api
- baseURL: https://api.credilinq.ai
  baseurl_source: declared
  conformant_ops: 3
  description: The Miscellaneous API from Credilinq.ai — 4 operation(s) for miscellaneous.
  name: Credilinq.ai Miscellaneous API
  slug: credilinqai-miscellaneous-api
- baseURL: https://api.credilinq.ai
  baseurl_source: declared
  description: The Onboarding API from Credilinq.ai — 3 operation(s) for onboarding.
  name: Credilinq.ai Onboarding API
  slug: credilinqai-onboarding-api
- baseURL: https://api.credilinq.ai
  baseurl_source: declared
  description: The Payment API from Credilinq.ai — 4 operation(s) for payment.
  name: Credilinq.ai Payment API
  slug: credilinqai-payment-api
- baseURL: https://api.credilinq.ai
  baseurl_source: declared
  description: The Report API from Credilinq.ai — 3 operation(s) for report.
  name: Credilinq.ai Report API
  slug: credilinqai-report-api
arazzos:
- description: Authenticate, confirm the credit line, preview the schedule, create a drawdown, and disburse it.
  name: CrediLinq — Create and disburse a loan
  slug: credilinqai-create-and-disburse-loan
- description: Authenticate, check eligibility, run data processing, capture customer KYC, and send it for review.
  name: CrediLinq — Onboard a customer and complete KYC
  slug: credilinqai-onboard-and-kyc
artifact_total: 28
asyncapis:
- description: AsyncAPI representation of CrediLinq's documented webhook events. CrediLinq delivers server-to-server notifications via HTTP POST to a partner-configured redirect_url. Payloads are signed with HMAC SH
  name: CrediLinq Webhooks
  slug: credilinqai-asyncapi
- description: ''
  name: Credilinqai Webhooks
  slug: credilinqai-webhooks
collections:
- collection_type: open
  name: CrediLinq Authentication API
  slug: open-credilinqai-authentication-api
- collection_type: open
  name: CrediLinq Authentication Customers API
  slug: open-credilinqai-customers-api
- collection_type: open
  name: CrediLinq Authentication KYC API
  slug: open-credilinqai-kyc-api
- collection_type: open
  name: CrediLinq Authentication Loans API
  slug: open-credilinqai-loans-api
- collection_type: open
  name: CrediLinq Authentication Miscellaneous API
  slug: open-credilinqai-miscellaneous-api
- collection_type: open
  name: CrediLinq Authentication Onboarding API
  slug: open-credilinqai-onboarding-api
- collection_type: open
  name: CrediLinq Authentication Payment API
  slug: open-credilinqai-payment-api
- collection_type: open
  name: CrediLinq Authentication Report API
  slug: open-credilinqai-report-api
common:
- group: company
  title: ''
  type: Blog
  url: https://credilinq.ai/news
- group: company
  title: ''
  type: BlogRSS
  url: https://credilinq.ai/feed
- group: other
  href: https://artifacts.apis.io/credilinqai/capabilities/credilinqai-capability-edges.yml
  title: Credilinq.ai Business Capability Map
  type: CapabilityMap
  url: capabilities/credilinqai-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://credilinq.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.credilinq.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.credilinq.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.credilinq.ai/reference/authentication-3
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.credilinq.ai/docs/introduction
- group: company
  title: ''
  type: Blog
  url: https://credilinq.ai/guide
- group: operate
  title: ''
  type: Support
  url: https://credilinq.ai/contact
- group: start
  title: ''
  type: SignUp
  url: https://portal.credilinq.ai/customer-login/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://credilinq.ai/termsandcondition/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://credilinq.ai/privacy-policy/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.credilinq.ai/docs/change-logs
- group: docs
  href: https://artifacts.apis.io/credilinqai/openapi/_original/credilinqai-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/credilinqai-openapi.yml
- group: other
  href: https://artifacts.apis.io/credilinqai/overlays/credilinqai-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/credilinqai-openapi-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/credilinqai/authentication/credilinqai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/credilinqai-authentication.yml
- group: agent
  href: https://artifacts.apis.io/credilinqai/agentic-access/credilinqai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/credilinqai-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/credilinqai/security/credilinqai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/credilinqai-domain-security.yml
- group: design
  href: https://artifacts.apis.io/credilinqai/errors/credilinqai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/credilinqai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/credilinqai/conventions/credilinqai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/credilinqai-conventions.yml
- group: design
  href: https://artifacts.apis.io/credilinqai/lifecycle/credilinqai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/credilinqai-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/credilinqai/changelog/credilinqai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/credilinqai-changelog.yml
- group: design
  href: https://artifacts.apis.io/credilinqai/conformance/credilinqai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/credilinqai-conformance.yml
- group: start
  href: https://artifacts.apis.io/credilinqai/sandbox/credilinqai-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/credilinqai-sandbox.yml
- group: design
  href: https://artifacts.apis.io/credilinqai/data-model/credilinqai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/credilinqai-data-model.yml
- group: design
  href: https://artifacts.apis.io/credilinqai/asyncapi/credilinqai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/credilinqai-webhooks.yml
- group: docs
  href: https://artifacts.apis.io/credilinqai/asyncapi/credilinqai-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/credilinqai-asyncapi.yml
- group: agent
  href: https://artifacts.apis.io/credilinqai/mcp/credilinqai-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/credilinqai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/credilinqai/llms/credilinqai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/credilinqai-llms.txt
- group: agent
  href: https://artifacts.apis.io/credilinqai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/credilinqai/arazzo/credilinqai-onboard-and-kyc.yml
  title: Onboard a customer and complete KYC
  type: Arazzo
  url: arazzo/credilinqai-onboard-and-kyc.yml
- group: design
  href: https://artifacts.apis.io/credilinqai/arazzo/credilinqai-create-and-disburse-loan.yml
  title: Create and disburse a loan (drawdown)
  type: Arazzo
  url: arazzo/credilinqai-create-and-disburse-loan.yml
- group: commercial
  href: https://artifacts.apis.io/credilinqai/terms/credilinqai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/credilinqai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/credilinqai/privacy/credilinqai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/credilinqai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/credilinqai/eligibility/credilinqai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/credilinqai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/credilinqai/ai-preferences/credilinqai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/credilinqai-ai-preferences.yml
created: '2026-07-17'
description: 'CrediLinq is a Singapore-founded embedded-finance and B2B lending fintech that lets platforms and marketplaces offer white-labeled credit to their business customers. Its API-first "Credit as a Service" powers two products: B2B PayLater (buy-now-pay-later for buyers) and GMV Financing (working-capital advances for sellers), with AI/data-driven credit underwriting, automated onboarding and KYC, credit-line management, loan drawdowns, repayments and reconciliation, and partner reporting. The CrediLinq REST API (OpenAPI 3.0, Auth0 client-credentials bearer auth, sandbox/staging/production environments, HMAC-signed webhooks) is documented at docs.credilinq.ai.'
image: https://credilinq.ai/wp-content/uploads/2025/08/Layer_1-1.svg
layout: provider
modified: '2026-10-06'
name: Credilinq.ai
nav: Providers
network: true
overview: 'Credilinq.ai publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Authentication API, Customers API, KYC API, and 5 more. Tagged areas include Company, Fintech, Embedded Finance, Lending, and Buy Now Pay Later.


  The Credilinq.ai catalog on APIs.io includes 2 event-driven AsyncAPI specifications and 1 Spectral governance ruleset.


  Credilinq.ai''s developer surface includes engineering blog, documentation, API reference, getting-started guide, support, signup flow, changelog, and 30 more developer resources.'
random_paper: 37
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Credilinq.ai API Rules
  rule_count: 64
  severity_counts:
    error: 55
    hint: 0
    info: 3
    warn: 6
  slug: credilinqai-rules
score:
  band: developing
  composite: 45.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.3
      facet: regulatory
      mean: 19.5
      score: 21.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.18
  coverage:
    artifact_dirs: 34
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 57.6
    developer_ergonomics: 58.7
    discoverability: 73.2
    operational_transparency: 14.3
  previous_composite: 45.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 21.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/credilinqai/credilinqai-2026-07-25T210714.png
security:
- kind: authentication
  name: Credilinq.ai Authentication
  slug: credilinqai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Credilinq.ai Domain Security
  slug: credilinqai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: Authenticate with CrediLinq
  slug: credilinqai-authenticate
  url: https://artifacts.apis.io/credilinqai/skills/credilinqai-authenticate.md
- name: Collect and reconcile a loan payment
  slug: credilinqai-collect-and-reconcile-payment
  url: https://artifacts.apis.io/credilinqai/skills/credilinqai-collect-and-reconcile-payment.md
- name: Create and disburse a loan (drawdown)
  slug: credilinqai-create-and-disburse-loan
  url: https://artifacts.apis.io/credilinqai/skills/credilinqai-create-and-disburse-loan.md
- name: Onboard a customer and complete KYC
  slug: credilinqai-onboard-and-kyc
  url: https://artifacts.apis.io/credilinqai/skills/credilinqai-onboard-and-kyc.md
slug: credilinqai
tags:
- Company
- Fintech
- Embedded Finance
- Lending
- Buy Now Pay Later
- Credit
- Payments
- KYC
- B2B
website: https://credilinq.ai
---
