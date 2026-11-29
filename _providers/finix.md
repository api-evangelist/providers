---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: derived
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_server: documented
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 47.9
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 39
  human_in_the_loop: 0
  name: Finix Agentic Access
  operation_count: 91
  slug: finix-agentic-access
  summary_line: 91 operations · 39 acting
api_count: 1
apis:
- baseURL: https://finix.live-payments-api.com
  baseurl_source: declared
  description: '{''$ref'': ''api-descriptions/tags/authorizations.md''}'
  name: Finix Authorizations API
  slug: finix-authorizations-api
- baseURL: https://finix.live-payments-api.com
  baseurl_source: declared
  description: '{''$ref'': ''api-descriptions/tags/balance-transfers.md''}'
  name: Finix Balance Transfers API
  slug: finix-balance-transfers-api
- baseURL: https://finix.live-payments-api.com
  baseurl_source: declared
  description: '{''$ref'': ''api-descriptions/tags/compliance-forms.md''}'
  name: Finix Compliance Forms API
  slug: finix-compliance-forms-api
- baseURL: https://finix.live-payments-api.com
  baseurl_source: declared
  description: '{''$ref'': ''api-descriptions/tags/devices.md''}'
  name: Finix Devices API
  slug: finix-devices-api
- baseURL: https://finix.live-payments-api.com
  baseurl_source: declared
  description: '{''$ref'': ''api-descriptions/tags/disputes.md''}'
  name: Finix Disputes API
  slug: finix-disputes-api
- baseURL: https://finix.live-payments-api.com
  baseurl_source: declared
  description: '{''$ref'': ''api-descriptions/tags/fee-profiles.md''}'
  name: Finix Fee Profiles API
  slug: finix-fee-profiles-api
- baseURL: https://finix.live-payments-api.com
  baseurl_source: declared
  description: '{''$ref'': ''api-descriptions/tags/files.md''}'
  name: Finix Files API
  slug: finix-files-api
- baseURL: https://finix.live-payments-api.com
  baseurl_source: declared
  description: '{''$ref'': ''api-descriptions/tags/identities.md''}'
  name: Finix Identities API
  slug: finix-identities-api
- baseURL: https://finix.live-payments-api.com
  baseurl_source: declared
  description: '{''$ref'': ''api-descriptions/tags/instrument-updates.md''}'
  name: Finix Instrument Updates API
  slug: finix-instrument-updates-api
- baseURL: https://finix.live-payments-api.com
  baseurl_source: declared
  description: '{''$ref'': ''api-descriptions/tags/merchant-profiles.md''}'
  name: Finix Merchant Profiles API
  slug: finix-merchant-profiles-api
- baseURL: https://finix.live-payments-api.com
  baseurl_source: declared
  description: '{''$ref'': ''api-descriptions/tags/merchants.md''}'
  name: Finix Merchants API
  slug: finix-merchants-api
- baseURL: https://finix.live-payments-api.com
  baseurl_source: declared
  description: '{''$ref'': ''api-descriptions/tags/onboarding-forms.md''}'
  name: Finix Onboarding Forms API
  slug: finix-onboarding-forms-api
- baseURL: https://finix.live-payments-api.com
  baseurl_source: declared
  description: '{''$ref'': ''api-descriptions/tags/payment-instruments.md''}'
  name: Finix Payment Instruments API
  slug: finix-payment-instruments-api
- baseURL: https://finix.live-payments-api.com
  baseurl_source: declared
  description: '{''$ref'': ''api-descriptions/tags/payout-profiles.md''}'
  name: Finix Payout Profiles API
  slug: finix-payout-profiles-api
- baseURL: https://finix.live-payments-api.com
  baseurl_source: declared
  description: '{''$ref'': ''api-descriptions/tags/settlements.md''}'
  name: Finix Settlements API
  slug: finix-settlements-api
- baseURL: https://finix.live-payments-api.com
  baseurl_source: declared
  description: '{''$ref'': ''api-descriptions/tags/split-transfers.md''}'
  name: Finix Split Transfers API
  slug: finix-split-transfers-api
- baseURL: https://finix.live-payments-api.com
  baseurl_source: declared
  description: '{''$ref'': ''api-descriptions/tags/transfers.md''}'
  name: Finix Transfers API
  slug: finix-transfers-api
- baseURL: https://finix.live-payments-api.com
  baseurl_source: declared
  description: '{''$ref'': ''api-descriptions/tags/verifications.md''}'
  name: Finix Verifications API
  slug: finix-verifications-api
- baseURL: https://finix.live-payments-api.com
  baseurl_source: declared
  description: '{''$ref'': ''api-descriptions/tags/webhooks.md''}'
  name: Finix Webhooks API
  slug: finix-webhooks-api
arazzos:
- description: Create a buyer Identity and card, place an Authorization, then capture it.
  name: Finix Authorize and Capture
  slug: finix-authorize-and-capture-workflow
- description: Create a merchant Identity, attach a bank account, provision the Merchant, and run verification.
  name: Finix Onboard Merchant
  slug: finix-onboard-merchant-workflow
- description: Look up a Transfer and issue a reversal (refund).
  name: Finix Refund Transfer
  slug: finix-refund-transfer-workflow
- description: Convert a finix.js token into a Payment Instrument and create a Transfer (sale).
  name: Finix Tokenize and Charge
  slug: finix-tokenize-and-charge-workflow
artifact_total: 76
asyncapis:
- description: Finix delivers real-time event notifications via webhooks (HTTP POST) when resources change. Subscribe with POST /webhooks. Each delivery carries an envelope { id, type, entity, occurred_at, system_ge
  name: Finix Webhook Events
  slug: finix-events-asyncapi
collections:
- collection_type: postman
  name: Finix Authorizations API
  slug: postman-finix-authorizations-api
- collection_type: postman
  name: Finix Authorizations Balance Transfers API
  slug: postman-finix-balance-transfers-api
- collection_type: postman
  name: Finix Authorizations Compliance Forms API
  slug: postman-finix-compliance-forms-api
- collection_type: postman
  name: Finix Authorizations Devices API
  slug: postman-finix-devices-api
- collection_type: postman
  name: Finix Authorizations Disputes API
  slug: postman-finix-disputes-api
- collection_type: postman
  name: Finix Authorizations Fee Profiles API
  slug: postman-finix-fee-profiles-api
- collection_type: postman
  name: Finix Authorizations Files API
  slug: postman-finix-files-api
- collection_type: postman
  name: Finix Authorizations Identities API
  slug: postman-finix-identities-api
- collection_type: postman
  name: Finix Authorizations Instrument Updates API
  slug: postman-finix-instrument-updates-api
- collection_type: postman
  name: Finix Authorizations Merchant Profiles API
  slug: postman-finix-merchant-profiles-api
- collection_type: postman
  name: Finix Authorizations Merchants API
  slug: postman-finix-merchants-api
- collection_type: postman
  name: Finix Authorizations Onboarding Forms API
  slug: postman-finix-onboarding-forms-api
- collection_type: postman
  name: Finix Authorizations Payment Instruments API
  slug: postman-finix-payment-instruments-api
- collection_type: postman
  name: Finix Authorizations Payout Profiles API
  slug: postman-finix-payout-profiles-api
- collection_type: postman
  name: Finix Authorizations Settlements API
  slug: postman-finix-settlements-api
- collection_type: postman
  name: Finix Authorizations Split Transfers API
  slug: postman-finix-split-transfers-api
- collection_type: postman
  name: Finix Authorizations Transfers API
  slug: postman-finix-transfers-api
- collection_type: postman
  name: Finix Authorizations Verifications API
  slug: postman-finix-verifications-api
- collection_type: postman
  name: Finix Authorizations Webhooks API
  slug: postman-finix-webhooks-api
- collection_type: open
  name: Finix Authorizations API
  slug: open-finix-authorizations-api
- collection_type: open
  name: Finix Authorizations Balance Transfers API
  slug: open-finix-balance-transfers-api
- collection_type: open
  name: Finix Authorizations Compliance Forms API
  slug: open-finix-compliance-forms-api
- collection_type: open
  name: Finix Authorizations Devices API
  slug: open-finix-devices-api
- collection_type: open
  name: Finix Authorizations Disputes API
  slug: open-finix-disputes-api
- collection_type: open
  name: Finix Authorizations Fee Profiles API
  slug: open-finix-fee-profiles-api
- collection_type: open
  name: Finix Authorizations Files API
  slug: open-finix-files-api
- collection_type: open
  name: Finix Authorizations Identities API
  slug: open-finix-identities-api
- collection_type: open
  name: Finix Authorizations Instrument Updates API
  slug: open-finix-instrument-updates-api
- collection_type: open
  name: Finix Authorizations Merchant Profiles API
  slug: open-finix-merchant-profiles-api
- collection_type: open
  name: Finix Authorizations Merchants API
  slug: open-finix-merchants-api
- collection_type: open
  name: Finix Authorizations Onboarding Forms API
  slug: open-finix-onboarding-forms-api
- collection_type: open
  name: Finix Authorizations Payment Instruments API
  slug: open-finix-payment-instruments-api
- collection_type: open
  name: Finix Authorizations Payout Profiles API
  slug: open-finix-payout-profiles-api
- collection_type: open
  name: Finix Authorizations Settlements API
  slug: open-finix-settlements-api
- collection_type: open
  name: Finix Authorizations Split Transfers API
  slug: open-finix-split-transfers-api
- collection_type: open
  name: Finix Authorizations Transfers API
  slug: open-finix-transfers-api
- collection_type: open
  name: Finix Authorizations Verifications API
  slug: open-finix-verifications-api
- collection_type: open
  name: Finix Authorizations Webhooks API
  slug: open-finix-webhooks-api
common:
- group: commercial
  href: https://artifacts.apis.io/finix/plans/finix-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/finix-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/finix/capabilities/finix-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/finix-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/finix/overlays/finix-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/finix-openapi-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://finix.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.finix.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.finix.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.finix.com/api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.finix.com/guides/getting-started
- group: operate
  title: ''
  type: Support
  url: https://docs.finix.com/guides/getting-started/support-at-finix
- group: company
  title: ''
  type: Blog
  url: https://finix.com/resources/blogs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/finix-payments
- group: commercial
  title: ''
  type: Pricing
  url: https://finix.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://finix.payments-dashboard.com/signup
- group: start
  title: ''
  type: Login
  url: https://finix.payments-dashboard.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://finix.com/terms-and-policies
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://finix.com/terms-and-policies/privacy-policy
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/finix/overview
- group: design
  title: ''
  type: Versioning
  url: https://docs.finix.com/additional-resources/developers/authentication-and-api-basics/versioning
- group: operate
  title: ''
  type: StatusPage
  url: https://status.finix.com/
- group: agent
  href: https://artifacts.apis.io/finix/llms/finix-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/finix-llms.txt
- group: auth
  href: https://artifacts.apis.io/finix/authentication/finix-authentication.yml
  title: ''
  type: Authentication
  url: authentication/finix-authentication.yml
- group: design
  href: https://artifacts.apis.io/finix/conventions/finix-conventions.yml
  title: ''
  type: Conventions
  url: conventions/finix-conventions.yml
- group: design
  href: https://artifacts.apis.io/finix/conventions/finix-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/finix-conventions.yml
- group: operate
  href: https://artifacts.apis.io/finix/rate-limits/finix-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/finix-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/finix/packages/finix-packages.yml
  title: ''
  type: Packages
  url: packages/finix-packages.yml
- group: build
  href: https://artifacts.apis.io/finix/packages/finix-packages.yml
  title: ''
  type: SDKs
  url: packages/finix-packages.yml
- group: design
  href: https://artifacts.apis.io/finix/components/finix-components.yml
  title: ''
  type: Components
  url: components/finix-components.yml
- group: start
  href: https://artifacts.apis.io/finix/sandbox/finix-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/finix-sandbox.yml
- group: design
  href: https://artifacts.apis.io/finix/errors/finix-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/finix-problem-types.yml
- group: build
  href: https://artifacts.apis.io/finix/errors/finix-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/finix-decline-codes.yml
- group: design
  href: https://artifacts.apis.io/finix/data-model/finix-data-model.yml
  title: ''
  type: DataModel
  url: data-model/finix-data-model.yml
- group: design
  href: https://artifacts.apis.io/finix/lifecycle/finix-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/finix-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/finix/changelog/finix-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/finix-changelog.yml
- group: design
  href: https://artifacts.apis.io/finix/conformance/finix-conformance.yml
  title: ''
  type: Conformance
  url: conformance/finix-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.finix.com/
- group: auth
  href: https://artifacts.apis.io/finix/security/finix-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/finix-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/finix/security/finix-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/finix-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://trust.finix.com/
- group: auth
  href: https://artifacts.apis.io/finix/security/finix-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/finix-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/finix/agentic-access/finix-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/finix-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/finix/asyncapi/finix-events-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/finix-events-asyncapi.yml
- group: docs
  href: https://artifacts.apis.io/finix/asyncapi/finix-events-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/finix-events-asyncapi.yml
- group: agent
  title: ''
  type: MCPServer
  url: https://docs.finix.com/mcp
- group: agent
  href: https://artifacts.apis.io/finix/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/finix/arazzo/finix-onboard-merchant-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/finix-onboard-merchant-workflow.yml
- group: design
  href: https://artifacts.apis.io/finix/arazzo/finix-authorize-and-capture-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/finix-authorize-and-capture-workflow.yml
- group: design
  href: https://artifacts.apis.io/finix/arazzo/finix-tokenize-and-charge-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/finix-tokenize-and-charge-workflow.yml
- group: design
  href: https://artifacts.apis.io/finix/arazzo/finix-refund-transfer-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/finix-refund-transfer-workflow.yml
- group: docs
  title: ''
  type: APIReference
  url: https://finix.com/docs/api
- group: commercial
  href: https://artifacts.apis.io/finix/terms/finix-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/finix-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/finix/privacy/finix-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/finix-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/finix/eligibility/finix-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/finix-eligibility.yml
created: '2026-07-17'
description: Finix is a full-stack payments technology provider that lets software platforms, marketplaces, and merchants accept and send payments online and in person. The Finix API is a HAL/HATEOAS REST API (HTTP Basic authentication per RFC 7617, date-based Finix-Version header, cursor pagination, idempotency_id) covering Identities, Merchants, Payment Instruments, Authorizations, Transfers, Settlements, Disputes, Fee Profiles, Verifications, Onboarding Forms, Devices, Balance Transfers, Split Transfers, and Webhooks, plus low-code Checkout, Payment Links, Subscriptions, and Payouts. It is Level 1 PCI DSS certified with finix.js browser tokenization, native iOS/Android SDKs, and official Python, Node.js, Java, and PHP client libraries. This profile was enriched from Finix's own public developer surface.
finops:
- has_sources: true
  method: derived
  name: Finix Finops
  primary_unit: ''
  service_category: ''
  slug: finix-finops
  template: true
image: https://images.ctfassets.net/kqru4vgwujx6/3dBfyfPS31FWqFPTwf4dRv/417cc8b5e94029726cffb9aa85230111/OG_Image.png?w=1200&q=90
layout: provider
mcp_servers:
- description: Finix's official remote MCP server (HTTP transport, no auth) exposes live Finix documentation and OpenAPI to MCP clients via tools search, list-apis, get-endpoints, get-endpoint-info, get-security-sch
  name: Finix MCP Server
  slug: finix-mcp-server
modified: '2026-07-19'
name: Finix
nav: Providers
network: true
overview: 'Finix publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 19 APIs, including Authorizations API, Balance Transfers API, Compliance Forms API, and 16 more. Tagged areas include Company, Fintech, Payments, Payment Processing, and Payment Facilitation.


  The Finix catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Finix''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 45 more developer resources.'
plans:
- name: Finix Plans Pricing
  plan_count: 0
  slug: finix-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 2
  name: Finix Rate Limits
  slug: finix-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Finix API Rules
  rule_count: 57
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 5
  slug: finix-rules
score:
  band: strong
  composite: 62.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.77
      facet: regulatory
      mean: 19.5
      score: 44.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.53
  coverage:
    artifact_dirs: 41
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 31.8
    contract_quality: 59.4
    developer_ergonomics: 74.4
    discoverability: 71.7
    operational_transparency: 69.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 62.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 19
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 44.6
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/finix/finix-2026-07-25T214523.png
security:
- kind: authentication
  name: Finix Authentication
  slug: finix-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Finix Domain Security
  slug: finix-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Finix Vulnerability Disclosure
  slug: finix-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Finix Trust Center
  slug: finix-trust-center
  summary_line: SOC 1, SOC 2, PCI DSS
skill_count: 4
skills:
- name: Authorize and capture a card payment
  slug: finix-authorize-and-capture
- name: Onboard a merchant with Finix
  slug: finix-onboard-merchant
- name: Refund a transfer
  slug: finix-refund-transfer
- name: Tokenize and charge a buyer
  slug: finix-tokenize-and-charge
slug: finix
tags:
- Company
- Fintech
- Payments
- Payment Processing
- Payment Facilitation
- Merchant Onboarding
- Payouts
- Marketplace
- Embedded Finance
- ACH
- Card Acceptance
- PCI DSS
website: https://finix.com/
---
