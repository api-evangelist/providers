---
access_model:
  confidence: high
  label: Contact sales
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: derived
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    pagination_ratio: partial
    protected_resource_metadata: verified
    rate_limit_signal: documented
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 53.8
  scored_at: '2026-11-28'
api_count: 1
apis:
- baseURL: https://api.monetizeplatform.com
  baseurl_source: declared
  description: Accounts track all billing and selling details for a customer.
  name: MonetizeNow Account API
  slug: monetizenow-account-api
- baseURL: https://api.monetizeplatform.com
  baseurl_source: declared
  description: The Account Overview API from MonetizeNow — 2 operation(s) for account overview.
  name: MonetizeNow Account Overview API
  slug: monetizenow-account-overview-api
- baseURL: https://api.monetizeplatform.com
  baseurl_source: declared
  description: The AccountDocument API from MonetizeNow — 7 operation(s) for accountdocument.
  name: MonetizeNow Account Document API
  slug: monetizenow-accountdocument-api
- baseURL: https://api.monetizeplatform.com
  baseurl_source: declared
  description: 'Billgroup is an object that allows you to group subscriptions. An account can have multiple bill groups representing different departments, people or groups under the account. The bill group is where '
  name: MonetizeNow Bill Group API
  slug: monetizenow-billgroup-api
- baseURL: https://api.monetizeplatform.com
  baseurl_source: declared
  description: Contacts represent individual, address, and company deatils for your customers.
  name: MonetizeNow Contact API
  slug: monetizenow-contact-api
- baseURL: https://api.monetizeplatform.com
  baseurl_source: declared
  description: The Contract API from MonetizeNow — 6 operation(s) for contract.
  name: MonetizeNow Contract API
  slug: monetizenow-contract-api
- baseURL: https://api.monetizeplatform.com
  baseurl_source: declared
  description: Credits can be used to adjust account balances.
  name: MonetizeNow Credit API
  slug: monetizenow-credit-api
- baseURL: https://api.monetizeplatform.com
  baseurl_source: declared
  description: An invoice is an itemized commercial document that records the products or services delivered to the customer, the total amount due, and the preferred payment method.
  name: MonetizeNow Invoice API
  slug: monetizenow-invoice-api
- baseURL: https://api.monetizeplatform.com
  baseurl_source: declared
  description: Offerings are collections of products that you can sell to customers, they can be subscriptions, one-time, or minimum commit types.
  name: MonetizeNow Offering API
  slug: monetizenow-offering-api
- baseURL: https://api.monetizeplatform.com
  baseurl_source: declared
  description: The Opportunity API from MonetizeNow — 5 operation(s) for opportunity.
  name: MonetizeNow Opportunity API
  slug: monetizenow-opportunity-api
- baseURL: https://api.monetizeplatform.com
  baseurl_source: declared
  description: Payment is an object that represents an amount paid to an invoice.
  name: MonetizeNow Payment API
  slug: monetizenow-payment-api
- baseURL: https://api.monetizeplatform.com
  baseurl_source: declared
  description: Payment gateway is a service that helps customer transfer money to pay for invoices.
  name: MonetizeNow Payment Gateway API
  slug: monetizenow-payment-gateway-api
- baseURL: https://api.monetizeplatform.com
  baseurl_source: declared
  description: The Price Uplift Configuration API from MonetizeNow — 1 operation(s) for price uplift configuration.
  name: MonetizeNow Price Uplift Configuration API
  slug: monetizenow-price-uplift-configuration-api
- baseURL: https://api.monetizeplatform.com
  baseurl_source: declared
  description: A product is an item that a business sells to its customers.
  name: MonetizeNow Products API
  slug: monetizenow-products-api
- baseURL: https://api.monetizeplatform.com
  baseurl_source: declared
  description: The Quote API from MonetizeNow — 18 operation(s) for quote.
  name: MonetizeNow Quote API
  slug: monetizenow-quote-api
- baseURL: https://api.monetizeplatform.com
  baseurl_source: declared
  description: Rates allow you to add prices, pricing logic, currency details, and billing frequency to an offering
  name: MonetizeNow Rate API
  slug: monetizenow-rate-api
- baseURL: https://api.monetizeplatform.com
  baseurl_source: declared
  description: Subscriptions are things your customers have been sold or signed up for that can be billed on a recurring basis.
  name: MonetizeNow Subscription API
  slug: monetizenow-subscription-api
- baseURL: https://api.monetizeplatform.com
  baseurl_source: declared
  description: The Trial API from MonetizeNow — 4 operation(s) for trial.
  name: MonetizeNow Trial API
  slug: monetizenow-trial-api
- baseURL: https://api.monetizeplatform.com
  baseurl_source: declared
  description: APIs to record, update and query usage events
  name: MonetizeNow Usage API
  slug: monetizenow-usage-api
- baseURL: https://api.monetizeplatform.com
  baseurl_source: declared
  description: The Credit Note API from MonetizeNow — 6 operation(s) for credit note.
  name: MonetizeNow Credit Note API
  slug: monetizenow-credit-note-api
- baseURL: https://api.monetizeplatform.com
  baseurl_source: declared
  description: Payment methods are entities representing the instrument used to collect payments for invoices on a bill group. This can be Credit Cards, Direct Debit, ACH Credit etc.
  name: MonetizeNow Payment Method API
  slug: monetizenow-payment-method-api
artifact_total: 34
asyncapis:
- description: ''
  name: Monetizenow Webhooks
  slug: monetizenow-webhooks
common:
- group: other
  href: https://artifacts.apis.io/monetizenow/capabilities/monetizenow-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/monetizenow-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.monetizenow.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.monetizenow.io/docs/welcome
- group: docs
  title: ''
  type: Documentation
  url: https://docs.monetizenow.io/docs/welcome
- group: docs
  title: ''
  type: APIReference
  url: https://docs.monetizenow.io/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.monetizenow.io/reference/getting-started-with-your-api
- group: company
  title: ''
  type: Blog
  url: https://www.monetizenow.ai/blog
- group: operate
  title: ''
  type: Support
  url: https://www.monetizenow.ai/join-our-slack-community
- group: start
  title: ''
  type: Login
  url: https://app.monetizeplatform.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.monetizenow.ai/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.monetizenow.ai/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.monetizeplatform.com
- group: operate
  href: https://artifacts.apis.io/monetizenow/changelog/monetizenow-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/monetizenow-changelog.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.monetizenow.io/reference/api-breaking-change-policy
- group: design
  href: https://artifacts.apis.io/monetizenow/lifecycle/monetizenow-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/monetizenow-lifecycle.yml
- group: docs
  href: https://artifacts.apis.io/monetizenow/openapi/_original/monetizenow-openapi.json
  title: ''
  type: OpenAPI
  url: openapi/_original/monetizenow-openapi.json
- group: other
  href: https://artifacts.apis.io/monetizenow/overlays/monetizenow-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/monetizenow-openapi-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/monetizenow/authentication/monetizenow-authentication.yml
  title: ''
  type: Authentication
  url: authentication/monetizenow-authentication.yml
- group: auth
  href: https://artifacts.apis.io/monetizenow/scopes/monetizenow-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/monetizenow-scopes.yml
- group: design
  href: https://artifacts.apis.io/monetizenow/conventions/monetizenow-conventions.yml
  title: ''
  type: Conventions
  url: conventions/monetizenow-conventions.yml
- group: design
  href: https://artifacts.apis.io/monetizenow/conventions/monetizenow-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/monetizenow-conventions.yml
- group: design
  href: https://artifacts.apis.io/monetizenow/errors/monetizenow-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/monetizenow-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/monetizenow/rate-limits/monetizenow-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/monetizenow-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/monetizenow/plans/monetizenow-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/monetizenow-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/monetizenow/data-model/monetizenow-data-model.yml
  title: ''
  type: DataModel
  url: data-model/monetizenow-data-model.yml
- group: design
  href: https://artifacts.apis.io/monetizenow/asyncapi/monetizenow-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/monetizenow-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/monetizenow/mcp/monetizenow-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/monetizenow-mcp.yml
- group: build
  href: https://artifacts.apis.io/monetizenow/mcp/monetizenow-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/monetizenow-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/monetizenow/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/monetizenow/llms/monetizenow-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/monetizenow-llms.txt
- group: agent
  href: https://artifacts.apis.io/monetizenow/well-known/monetizenow-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/monetizenow-well-known.yml
- group: build
  href: https://artifacts.apis.io/monetizenow/packages/monetizenow-packages.yml
  title: ''
  type: Packages
  url: packages/monetizenow-packages.yml
- group: design
  href: https://artifacts.apis.io/monetizenow/components/monetizenow-components.yml
  title: ''
  type: Components
  url: components/monetizenow-components.yml
- group: design
  href: https://artifacts.apis.io/monetizenow/conformance/monetizenow-conformance.yml
  title: ''
  type: Conformance
  url: conformance/monetizenow-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.monetizenow.ai/information-security-policy
- group: auth
  href: https://artifacts.apis.io/monetizenow/security/monetizenow-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/monetizenow-trust-center.yml
- group: auth
  title: ''
  type: Security
  url: https://www.monetizenow.ai/information-security-policy
- group: auth
  href: https://artifacts.apis.io/monetizenow/security/monetizenow-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/monetizenow-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/monetizenow/security/monetizenow-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/monetizenow-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/monetizenow/terms/monetizenow-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/monetizenow-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/monetizenow/privacy/monetizenow-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/monetizenow-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/monetizenow/deprecation/monetizenow-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/monetizenow-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/monetizenow/compliance/monetizenow-compliance.yml
  title: ''
  type: Attestations
  url: compliance/monetizenow-compliance.yml
- group: other
  href: https://artifacts.apis.io/monetizenow/eligibility/monetizenow-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/monetizenow-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/monetizenow/ai-preferences/monetizenow-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/monetizenow-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/monetizenow/data-license/monetizenow-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/monetizenow-data-license.yml
created: '2026-07-17'
description: 'MonetizeNow is an enterprise monetization platform that unifies quoting, billing, and usage metering into a single quote-to-cash system for B2B SaaS companies. It combines a CPQ/quote builder with guided selling, a billing engine supporting subscriptions, credits, and usage-based pricing, multi-currency payments (via Stripe), dunning, revenue recognition, and real-time usage metering. The platform exposes a REST API (base https://api.monetizeplatform.com) authenticated with an x-api-key header: 156 operations across 124 paths covering accounts, contacts, addresses, bill groups, quotes, opportunities, contracts, subscriptions, invoices, payments, payment methods, credits, credit notes, products, offerings, rates, price uplift, usage events, trials, account documents for e-signature, and a self-service checkout flow, plus a 30-event webhook surface. MonetizeNow publishes OpenAPI 3.0.3 per operation inside its ReadMe reference rather than as one downloadable document, and it operates
  an OAuth-protected hosted MCP server at https://mcp.monetizeplatform.com/mcp that appears nowhere in its documentation. Pre-built connectors integrate Salesforce, HubSpot, Attio, NetSuite, QuickBooks, Xero, DocuSign, Adobe Sign, Anrok, Avalara, and Taxwire. MonetizeNow is backed by Uncork Capital.'
finops:
- has_sources: true
  method: derived
  name: MonetizeNow Finops
  primary_unit: ''
  service_category: ''
  slug: monetizenow-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/monetizenow.png
layout: provider
modified: '2026-09-16'
name: MonetizeNow
nav: Providers
network: true
overview: 'MonetizeNow publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 21 APIs, including Account API, Account Overview API, Account Document API, and 18 more. Tagged areas include Company, Monetization, Billing, Subscription, and Usage-Based Pricing.


  The MonetizeNow catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  MonetizeNow''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, changelog, authentication, and 39 more developer resources.'
plans:
- name: MonetizeNow Plans Pricing
  plan_count: 0
  slug: monetizenow-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 1
  name: MonetizeNow Rate Limits
  slug: monetizenow-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: MonetizeNow API Rules
  rule_count: 45
  severity_counts:
    error: 32
    hint: 0
    info: 2
    warn: 11
  slug: monetizenow-rules
scopes:
- name: MonetizeNow Scopes
  scope_count: 0
  slug: monetizenow-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: strong
  composite: 60.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 19.5
      score: 41.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.8
  coverage:
    artifact_dirs: 40
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 31.8
    contract_quality: 54.1
    developer_ergonomics: 58.9
    discoverability: 73.2
    operational_transparency: 76.2
  previous_composite: 60.8
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 21
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 41.1
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/monetizenow/monetizenow-2026-08-07T184153.png
security:
- kind: authentication
  name: MonetizeNow Authentication
  slug: monetizenow-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: MonetizeNow Domain Security
  slug: monetizenow-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: MonetizeNow Vulnerability Disclosure
  slug: monetizenow-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: MonetizeNow Trust Center
  slug: monetizenow-trust-center
  summary_line: SOC 2 Type II, GDPR, Independent penetration testing
skill_count: 3
skills:
- name: Create an account and build a quote
  slug: monetizenow-create-account-and-quote
- name: Manage the contract lifecycle
  slug: monetizenow-manage-contract-lifecycle
- name: Record usage and bill an invoice
  slug: monetizenow-record-usage-and-bill
slug: monetizenow
tags:
- Company
- Monetization
- Billing
- Subscription
- Usage-Based Pricing
- Quote-to-Cash
- CPQ
- Payments
- Invoicing
- Revenue
- Software-as-a-Service
- Fintech
website: https://www.monetizenow.ai/
---
