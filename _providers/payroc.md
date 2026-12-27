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
  band: agent-native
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
    event_surface_described: false
    idempotency: documented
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 39.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 74
  human_in_the_loop: 0
  name: Payroc Agentic Access
  operation_count: 143
  slug: payroc-agentic-access
  summary_line: 143 operations · 74 acting
api_count: 2
apis:
- baseURL: https://api.payroc.com/v1
  baseurl_source: declared
  description: An Apple Pay session authenticates the merchant's domain with Apple. After you start an Apple Pay session, you can use the Apple Pay JS API to retrieve the cardholder's encrypted payment details.
  name: Payroc Apple Pay session API
  slug: payroc-apple-pay-session-api
- baseURL: https://api.payroc.com/v1
  baseurl_source: declared
  description: Upload files as attachments.
  name: Payroc Attachments API
  slug: payroc-attachments-api
- baseURL: https://api.payroc.com/v1
  baseurl_source: declared
  description: Validate bank account information.
  name: Payroc Bank accounts API
  slug: payroc-bank-accounts-api
- baseURL: https://api.payroc.com/v1
  baseurl_source: declared
  description: Take bank-transfer payments.
  name: Payroc Bank transfer payments API
  slug: payroc-bank-transfer-payments-api
- baseURL: https://api.payroc.com/v1
  baseurl_source: declared
  description: Return payments to customers' bank accounts.
  name: Payroc Bank transfer refunds API
  slug: payroc-bank-transfer-refunds-api
- baseURL: https://api.payroc.com/v1
  baseurl_source: declared
  description: Validate card information.
  name: Payroc Cards API
  slug: payroc-cards-api
- baseURL: https://api.payroc.com/v1
  baseurl_source: declared
  description: Retrieve closed-loop read data.
  name: Payroc Closed-loop reads API
  slug: payroc-closed-loop-reads-api
- baseURL: https://api.payroc.com/v1
  baseurl_source: declared
  description: Individuals who serve as points of contact for the business.
  name: Payroc Contacts API
  slug: payroc-contacts-api
- baseURL: https://api.payroc.com/v1
  baseurl_source: declared
  description: Offer dynamic currency conversion to customers.
  name: Payroc Currency conversion API
  slug: payroc-currency-conversion-api
- baseURL: https://api.payroc.com/v1
  baseurl_source: declared
  description: Manage devices.
  name: Payroc Devices API
  slug: payroc-devices-api
- baseURL: https://api.payroc.com/v1
  baseurl_source: declared
  description: Retrieve the acknowledgements that a device recorded for a disclosure instruction.
  name: Payroc Disclosure acknowledgements API
  slug: payroc-disclosure-acknowledgements-api
- baseURL: https://api.payroc.com/v1
  baseurl_source: declared
  description: Submit instructions for presenting terms and conditions or consent documents on physical devices running semi-integrated apps.
  name: Payroc Disclosure instructions API
  slug: payroc-disclosure-instructions-api
- baseURL: https://api.payroc.com/v1
  baseurl_source: declared
  description: Create an event subscription so that we notify you when certain events occur, for example, when we change the status of a processing account. When you subscribe to an event, provide the following info
  name: Payroc Event Subscriptions API
  slug: payroc-event-subscriptions-api
- baseURL: https://api.payroc.com/v1
  baseurl_source: declared
  description: Financial accounts associated with entities.
  name: Payroc Funding accounts API
  slug: payroc-funding-accounts-api
- baseURL: https://api.payroc.com/v1
  baseurl_source: declared
  description: Activity associated with a payfac account.
  name: Payroc Funding activity API
  slug: payroc-funding-activity-api
- baseURL: https://api.payroc.com/v1
  baseurl_source: declared
  description: Instructions on how to split fund between recipients.
  name: Payroc Funding instructions API
  slug: payroc-funding-instructions-api
- baseURL: https://api.payroc.com/v1
  baseurl_source: declared
  description: Entities that can receive funding but not take payments
  name: Payroc Funding recipients API
  slug: payroc-funding-recipients-api
- baseURL: https://api.payroc.com/v1
  baseurl_source: declared
  description: Create a Hosted Fields session.
  name: Payroc Hosted Fields API
  slug: payroc-hosted-fields-api
- baseURL: https://api.payroc.com/v1
  baseurl_source: declared
  description: A merchant platform is an entity that represents a business and includes its legal information and all processing accounts.<br/><br/> After you create a merchant platform for a business, you can do th
  name: Payroc Merchant platforms API
  slug: payroc-merchant-platforms-api
- baseURL: https://api.payroc.com/v1
  baseurl_source: declared
  description: Individuals who own or control the business.
  name: Payroc Owners API
  slug: payroc-owners-api
- baseURL: https://api.payroc.com/v1
  baseurl_source: declared
  description: Submit instructions for initiating payments on physical devices running semi-integrated apps.
  name: Payroc Payment instructions API
  slug: payroc-payment-instructions-api
- baseURL: https://api.payroc.com/v1
  baseurl_source: declared
  description: Retrieve payment intents.
  name: Payroc Payment intents API
  slug: payroc-payment-intents-api
- baseURL: https://api.payroc.com/v1
  baseurl_source: declared
  description: Create and share payment links.
  name: Payroc Payment links API
  slug: payroc-payment-links-api
- baseURL: https://api.payroc.com/v1
  baseurl_source: declared
  description: Create and manage payment plans.
  name: Payroc Payment plans API
  slug: payroc-payment-plans-api
- baseURL: https://api.payroc.com/v1
  baseurl_source: declared
  description: Take card payments.
  name: Payroc Payments API
  slug: payroc-payments-api
- baseURL: https://api.payroc.com/v1
  baseurl_source: declared
  description: Create and manage pricing intents.
  name: Payroc Pricing intents API
  slug: payroc-pricing-intents-api
- baseURL: https://api.payroc.com/v1
  baseurl_source: declared
  description: Create and manage processing accounts.
  name: Payroc Processing accounts API
  slug: payroc-processing-accounts-api
- baseURL: https://api.payroc.com/v1
  baseurl_source: declared
  description: Retrieve processing terminals
  name: Payroc Processing terminals API
  slug: payroc-processing-terminals-api
- baseURL: https://api.payroc.com/v1
  baseurl_source: declared
  description: Submit instructions for initiating refunds on physical devices running semi-integrated apps.
  name: Payroc Refund instructions API
  slug: payroc-refund-instructions-api
- baseURL: https://api.payroc.com/v1
  baseurl_source: declared
  description: Return payments to customers.
  name: Payroc Refunds API
  slug: payroc-refunds-api
- baseURL: https://api.payroc.com/v1
  baseurl_source: declared
  description: Save customers' payment details.
  name: Payroc Secure tokens API
  slug: payroc-secure-tokens-api
- baseURL: https://api.payroc.com/v1
  baseurl_source: declared
  description: Settlement information
  name: Payroc Settlement API
  slug: payroc-settlement-api
- baseURL: https://api.payroc.com/v1
  baseurl_source: declared
  description: Submit instructions for capturing signatures on physical devices running semi-integrated apps.
  name: Payroc Signature instructions API
  slug: payroc-signature-instructions-api
- baseURL: https://api.payroc.com/v1
  baseurl_source: declared
  description: Retrieve signatures.
  name: Payroc Signatures API
  slug: payroc-signatures-api
- baseURL: https://api.payroc.com/v1
  baseurl_source: declared
  description: Create temporary single-use tokens.
  name: Payroc Single use tokens API
  slug: payroc-single-use-tokens-api
- baseURL: https://api.payroc.com/v1
  baseurl_source: declared
  description: Subscribe customers to payment plans.
  name: Payroc Subscriptions API
  slug: payroc-subscriptions-api
- baseURL: https://api.payroc.com/v1
  baseurl_source: declared
  description: Place and retrieve terminal orders.
  name: Payroc Terminal orders API
  slug: payroc-terminal-orders-api
artifact_total: 50
common:
- group: agent
  href: https://artifacts.apis.io/payroc/agentic-access/payroc-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/payroc-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/payroc/plans/payroc-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/payroc-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/payroc/rules/payroc-rules.yml
  title: ''
  type: Spectral
  url: rules/payroc-rules.yml
- group: design
  href: https://artifacts.apis.io/payroc/json-ld/payroc-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/payroc-context.jsonld
- group: design
  href: https://artifacts.apis.io/payroc/vocabulary/payroc-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/payroc-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/payroc/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/payroc/data-model/payroc-data-model.yml
  title: ''
  type: DataModel
  url: data-model/payroc-data-model.yml
- group: design
  href: https://artifacts.apis.io/payroc/components/payroc-components.yml
  title: ''
  type: Components
  url: components/payroc-components.yml
- group: operate
  href: https://artifacts.apis.io/payroc/changelog/payroc-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/payroc-changelog.yml
- group: design
  href: https://artifacts.apis.io/payroc/conventions/payroc-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/payroc-conventions.yml
- group: design
  href: https://artifacts.apis.io/payroc/conventions/payroc-conventions.yml
  title: ''
  type: Conventions
  url: conventions/payroc-conventions.yml
- group: start
  href: https://artifacts.apis.io/payroc/sandbox/payroc-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/payroc-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/payroc/authentication/payroc-authentication.yml
  title: ''
  type: Authentication
  url: authentication/payroc-authentication.yml
- group: operate
  href: https://artifacts.apis.io/payroc/lifecycle/payroc-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/payroc-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/payroc/lifecycle/payroc-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/payroc-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/payroc/errors/payroc-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/payroc-problem-types.yml
- group: design
  href: https://artifacts.apis.io/payroc/conformance/payroc-conformance.yml
  title: ''
  type: Conformance
  url: conformance/payroc-conformance.yml
- group: other
  href: https://artifacts.apis.io/payroc/overlays/payroc-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/payroc-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/payroc/llms/payroc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/payroc-llms.txt
- group: auth
  href: https://artifacts.apis.io/payroc/well-known/payroc-developers-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/payroc-developers-security.txt
- group: agent
  href: https://artifacts.apis.io/payroc/well-known/payroc-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/payroc-well-known.yml
- group: other
  href: https://artifacts.apis.io/payroc/hosts/payroc-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/payroc-hosts.yml
- group: other
  href: https://artifacts.apis.io/payroc/vendors/payroc-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/payroc-vendors.yml
- group: build
  href: https://artifacts.apis.io/payroc/packages/payroc-packages.yml
  title: ''
  type: SDKs
  url: packages/payroc-packages.yml
- group: build
  href: https://artifacts.apis.io/payroc/packages/payroc-packages.yml
  title: ''
  type: Packages
  url: packages/payroc-packages.yml
- group: auth
  href: https://artifacts.apis.io/payroc/security/payroc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/payroc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://payroc.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.payroc.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.payroc.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.payroc.com/api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.payroc.com/knowledge/api-basics/getting-started
- group: company
  title: ''
  type: Blog
  url: https://blog.payroc.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.payroc.com/
- group: operate
  title: ''
  type: Support
  url: https://support.payroc.com/en-US
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/payroc
- group: commercial
  title: ''
  type: Pricing
  url: https://payroc.com/payment-processing-options/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://payroc.com/legal/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://payroc.com/legal/privacy-policy/
created: '2026-12-22'
description: Payroc (legal entity Payroc WorldAccess, LLC) is an integrated payments and merchant services provider that delivers payment processing, an omnicommerce gateway, payment devices and terminals, point-of-sale systems, invoicing and billing, pricing programs, merchant financing, and global payment orchestration for software providers, ISOs and agents, financial institutions, and merchants. Its developer platform exposes a REST API with JWT bearer authentication covering merchant boarding, in-person and online card and bank transfer payments, tokenization, recurring billing, payment links, hosted fields, Apple Pay sessions, funding, reporting, and notifications.
image: https://payroc.com/apple-touch-icon.png
jsonld:
- class_count: 120
  name: Payroc Context
  property_count: 188
  slug: payroc-context
layout: provider
modified: '2026-12-25'
name: Payroc
nav: Providers
network: true
overview: 'Payroc publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 37 APIs, including Apple Pay session API, Attachments API, Bank accounts API, and 34 more. Tagged areas include Payments, Payment Processing, Merchant Services, Payment Gateway, and Point-of-Sale.


  The Payroc catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Payroc''s developer surface includes changelog, sandbox, authentication, documentation, API reference, getting-started guide, engineering blog, and 31 more developer resources.'
plans:
- name: Payroc Plans Pricing
  plan_count: 6
  slug: payroc-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 0
  name: Payroc Rate Limits
  slug: payroc-rate-limits
rules:
- authorship: generated
  effective_rule_count: 112
  extends:
  - spectral:oas
  name: Payroc API Rules
  rule_count: 71
  severity_counts:
    error: 55
    hint: 0
    info: 4
    warn: 12
  slug: payroc-rules
score:
  band: strong
  composite: 63.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.85
      facet: regulatory
      mean: 19.5
      score: 38.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 61.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.83
  coverage:
    artifact_dirs: 28
    catalog_earned: 65.8
    catalog_earned_first_party: 12.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 35.6
    contract_quality: 78.8
    developer_ergonomics: 71.5
    discoverability: 83.9
    operational_transparency: 50.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 37
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 38.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Payroc Authentication
  slug: payroc-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Payroc Domain Security
  slug: payroc-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 6
skills:
- name: payroc-send-a-payment-link
  slug: payroc-send-a-payment-link
  url: https://artifacts.apis.io/payroc/skills/payroc-send-a-payment-link.md
- name: payroc-start-a-subscription
  slug: payroc-start-a-subscription
  url: https://artifacts.apis.io/payroc/skills/payroc-start-a-subscription.md
- name: payroc-subscribe-to-webhook-events
  slug: payroc-subscribe-to-webhook-events
  url: https://artifacts.apis.io/payroc/skills/payroc-subscribe-to-webhook-events.md
- name: payroc-take-a-bank-transfer-payment
  slug: payroc-take-a-bank-transfer-payment
  url: https://artifacts.apis.io/payroc/skills/payroc-take-a-bank-transfer-payment.md
- name: payroc-take-a-card-payment
  slug: payroc-take-a-card-payment
  url: https://artifacts.apis.io/payroc/skills/payroc-take-a-card-payment.md
- name: payroc-tokenize-a-card
  slug: payroc-tokenize-a-card
  url: https://artifacts.apis.io/payroc/skills/payroc-tokenize-a-card.md
slug: payroc
tags:
- Payments
- Payment Processing
- Merchant Services
- Payment Gateway
- Point-of-Sale
- Payment Terminals
- Omnicommerce
- Tokenization
- Merchant Boarding
- ISO
website: https://payroc.com/
---
