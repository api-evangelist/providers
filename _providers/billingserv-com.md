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
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: verified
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
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 47.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 64
  human_in_the_loop: 0
  name: BillingServ Agentic Access
  operation_count: 118
  slug: billingserv-com-agentic-access
  summary_line: 118 operations · 64 acting
api_count: 1
apis:
- baseURL: https://demo.onlinebillingform.com/api/v2
  baseurl_source: declared
  description: The Checkout API from BillingServ, for checkout.
  name: BillingServ Checkout API
  slug: billingserv-com-checkout-api
- baseURL: https://demo.onlinebillingform.com/api/v2
  baseurl_source: declared
  description: The Country API from BillingServ, for country.
  name: BillingServ Country API
  slug: billingserv-com-country-api
- baseURL: https://demo.onlinebillingform.com/api/v2
  baseurl_source: declared
  description: The County API from BillingServ, for county.
  name: BillingServ County API
  slug: billingserv-com-county-api
- baseURL: https://demo.onlinebillingform.com/api/v2
  baseurl_source: declared
  description: The Currency API from BillingServ, for currency.
  name: BillingServ Currency API
  slug: billingserv-com-currency-api
- baseURL: https://demo.onlinebillingform.com/api/v2
  baseurl_source: declared
  description: The Customer API from BillingServ, for customer.
  name: BillingServ Customer API
  slug: billingserv-com-customer-api
- baseURL: https://demo.onlinebillingform.com/api/v2
  baseurl_source: declared
  description: Search enabled domain extensions and check domain availability.
  name: BillingServ Domain API
  slug: billingserv-com-domain-api
- baseURL: https://demo.onlinebillingform.com/api/v2
  baseurl_source: declared
  description: The Group API from BillingServ, for group.
  name: BillingServ Group API
  slug: billingserv-com-group-api
- baseURL: https://demo.onlinebillingform.com/api/v2
  baseurl_source: declared
  description: The Invoice API from BillingServ, for invoice.
  name: BillingServ Invoice API
  slug: billingserv-com-invoice-api
- baseURL: https://demo.onlinebillingform.com/api/v2
  baseurl_source: declared
  description: The Licensing API from BillingServ, for licensing.
  name: BillingServ Licensing API
  slug: billingserv-com-licensing-api
- baseURL: https://demo.onlinebillingform.com/api/v2
  baseurl_source: declared
  description: The Marketing API from BillingServ, for marketing.
  name: BillingServ Marketing API
  slug: billingserv-com-marketing-api
- baseURL: https://demo.onlinebillingform.com/api/v2
  baseurl_source: declared
  description: The Module API from BillingServ, for module.
  name: BillingServ Module API
  slug: billingserv-com-module-api
- baseURL: https://demo.onlinebillingform.com/api/v2
  baseurl_source: declared
  description: The Order API from BillingServ, for order.
  name: BillingServ Order API
  slug: billingserv-com-order-api
- baseURL: https://demo.onlinebillingform.com/api/v2
  baseurl_source: declared
  description: The Package API from BillingServ, for package.
  name: BillingServ Package API
  slug: billingserv-com-package-api
- baseURL: https://demo.onlinebillingform.com/api/v2
  baseurl_source: declared
  description: The Report API from BillingServ, for report.
  name: BillingServ Report API
  slug: billingserv-com-report-api
- baseURL: https://demo.onlinebillingform.com/api/v2
  baseurl_source: declared
  description: The Setting API from BillingServ, for setting.
  name: BillingServ Setting API
  slug: billingserv-com-setting-api
- baseURL: https://demo.onlinebillingform.com/api/v2
  baseurl_source: declared
  description: The Support API from BillingServ, for support.
  name: BillingServ Support API
  slug: billingserv-com-support-api
- baseURL: https://demo.onlinebillingform.com/api/v2
  baseurl_source: declared
  description: The Usage API from BillingServ, for usage.
  name: BillingServ Usage API
  slug: billingserv-com-usage-api
- baseURL: https://demo.onlinebillingform.com/api/v2
  baseurl_source: declared
  description: The VPN API from BillingServ, for vpn.
  name: BillingServ VPN API
  slug: billingserv-com-vpn-api
- baseURL: https://demo.onlinebillingform.com/api/v2
  baseurl_source: declared
  description: Outbound events sent by BillingServ to a configured customer endpoint.
  name: BillingServ Webhooks API
  slug: billingserv-com-webhooks-api
artifact_total: 37
asyncapis:
- description: ''
  name: Billingserv Com Webhooks
  slug: billingserv-com-webhooks
common:
- group: start
  title: ''
  type: GettingStarted
  url: https://www.billingserv.com/blog/how-to-start-a-white-label-vpn-business/
- group: agent
  href: https://artifacts.apis.io/billingserv-com/agentic-access/billingserv-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/billingserv-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/billingserv-com/plans/billingserv-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/billingserv-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/billingserv-com/rules/billingserv-com-rules.yml
  title: ''
  type: Spectral
  url: rules/billingserv-com-rules.yml
- group: design
  href: https://artifacts.apis.io/billingserv-com/json-ld/billingserv-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/billingserv-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/billingserv-com/vocabulary/billingserv-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/billingserv-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/billingserv-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/billingserv-com/asyncapi/billingserv-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/billingserv-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/billingserv-com/data-model/billingserv-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/billingserv-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/billingserv-com/changelog/billingserv-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/billingserv-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/billingserv-com/conventions/billingserv-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/billingserv-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/billingserv-com/conventions/billingserv-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/billingserv-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/billingserv-com/security/billingserv-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/billingserv-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/billingserv-com/errors/billingserv-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/billingserv-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/billingserv-com/conformance/billingserv-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/billingserv-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/billingserv-com/llms/billingserv-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/billingserv-com-llms.txt
- group: other
  href: https://artifacts.apis.io/billingserv-com/a2a/billingserv-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/billingserv-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/billingserv-com/mcp/billingserv-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/billingserv-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/billingserv-com/hosts/billingserv-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/billingserv-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/billingserv-com/packages/billingserv-com-packages.yml
  title: ''
  type: SDKs
  url: packages/billingserv-com-packages.yml
- group: build
  href: https://artifacts.apis.io/billingserv-com/packages/billingserv-com-packages.yml
  title: ''
  type: Packages
  url: packages/billingserv-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.billingserv.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.billingserv.com/privacy/
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.billingserv.com/docs/changelog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/BillingServ
- group: auth
  href: https://artifacts.apis.io/billingserv-com/authentication/billingserv-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/billingserv-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/billingserv-com/security/billingserv-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/billingserv-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/billingserv-com/security/billingserv-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/billingserv-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.billingserv.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.billingserv.com/docs/
- group: company
  title: ''
  type: Blog
  url: https://www.billingserv.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.billingserv.com/pricing/
- group: docs
  title: ''
  type: APIReference
  url: https://www.billingserv.com/docs/api-reference/openapi.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.billingserv.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.billingserv.com/.well-known/skills/index.json
created: '2026-12-07'
description: BillingServ provides cloud‑based billing and invoicing software for SaaS, hosting, VPN and service businesses. Its platform automates recurring billing, subscription management, payment collection, affiliate programs, digital‑product delivery and software licensing. Users can migrate from legacy systems like WHMCS, integrate with Stripe, PayPal, GoCardless and many other gateways, and customize white‑label solutions. BillingServ has been operating since 2014 and serves thousands of customers worldwide, offering a scalable, self‑service portal with usage‑based pricing and extensive integrations.
image: https://i.b-cdn.uk/BSWRegBigger2.png
json_schemas:
- name: CheckoutDomainRequest
  property_count: 4
  slug: billingserv-com-checkout-domain-request
- name: CheckoutPackageRequest
  property_count: 5
  slug: billingserv-com-checkout-package-request
- name: DigitalDeliverySettings
  property_count: 16
  slug: billingserv-com-digital-delivery-settings
- name: LicenseActivationRequest
  property_count: 8
  slug: billingserv-com-license-activation-request
- name: LicenseValidationResponse
  property_count: 9
  slug: billingserv-com-license-validation-response
- name: UsageEventRequest
  property_count: 5
  slug: billingserv-com-usage-event-request
jsonld:
- class_count: 52
  name: Billingserv Com Context
  property_count: 149
  slug: billingserv-com-context
layout: provider
mcp_servers:
- description: ''
  name: BillingServ MCP Server
  slug: billingserv-com-mcp-yml
modified: '2026-12-07'
name: BillingServ
nav: Providers
network: true
overview: 'BillingServ publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 19 APIs, including Checkout API, Country API, County API, and 16 more. Tagged areas include Billing, Invoicing, Software-as-a-Service, Payments, and Automation.


  The BillingServ catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  BillingServ''s developer surface includes getting-started guide, changelog, authentication, documentation, engineering blog, pricing, API reference, and 28 more developer resources.'
plans:
- name: BillingServ Plans Pricing
  plan_count: 10
  slug: billingserv-com-plans-pricing
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: BillingServ API Rules
  rule_count: 61
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 7
  slug: billingserv-com-rules
score:
  band: strong
  composite: 55.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.32
      facet: regulatory
      mean: 19.5
      score: 28.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.71
  coverage:
    artifact_dirs: 27
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 35.6
    contract_quality: 74.7
    developer_ergonomics: 50.6
    discoverability: 71.7
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 55.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 19
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 28.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: BillingServ Authentication
  slug: billingserv-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: BillingServ Domain Security
  slug: billingserv-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: BillingServ Vulnerability Disclosure
  slug: billingserv-com-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 3
skills:
- name: billingserv-com-add-and-accept-order
  slug: billingserv-com-add-and-accept-order
  url: https://artifacts.apis.io/billingserv-com/skills/billingserv-com-add-and-accept-order.md
- name: billingserv-com-create-and-send-invoice
  slug: billingserv-com-create-and-send-invoice
  url: https://artifacts.apis.io/billingserv-com/skills/billingserv-com-create-and-send-invoice.md
- name: billingserv-com-record-usage
  slug: billingserv-com-record-usage
  url: https://artifacts.apis.io/billingserv-com/skills/billingserv-com-record-usage.md
slug: billingserv-com
tags:
- Billing
- Invoicing
- Software-as-a-Service
- Payments
- Automation
website: https://www.billingserv.com
---
