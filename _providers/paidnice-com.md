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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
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
    idempotency: false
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 50.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Paidnice Agentic Access
  operation_count: 19
  slug: paidnice-com-agentic-access
  summary_line: 19 operations · 3 acting
api_count: 1
apis:
- baseURL: https://rest.paidnice.com/rest/v1
  baseurl_source: declared
  description: The Action API from Paidnice — 1 operation(s) for action.
  name: Paidnice Action API
  slug: paidnice-com-action-api
- baseURL: https://rest.paidnice.com/rest/v1
  baseurl_source: declared
  description: The Contact API from Paidnice — 6 operation(s) for contact.
  name: Paidnice Contact API
  slug: paidnice-com-contact-api
- baseURL: https://rest.paidnice.com/rest/v1
  baseurl_source: declared
  description: The Inbound API from Paidnice — 2 operation(s) for inbound.
  name: Paidnice Inbound API
  slug: paidnice-com-inbound-api
- baseURL: https://rest.paidnice.com/rest/v1
  baseurl_source: declared
  description: The Invoice API from Paidnice — 5 operation(s) for invoice.
  name: Paidnice Invoice API
  slug: paidnice-com-invoice-api
- baseURL: https://rest.paidnice.com/rest/v1
  baseurl_source: declared
  description: The Note API from Paidnice — 1 operation(s) for note.
  name: Paidnice Note API
  slug: paidnice-com-note-api
- baseURL: https://rest.paidnice.com/rest/v1
  baseurl_source: declared
  description: The Organisation API from Paidnice — 2 operation(s) for organisation.
  name: Paidnice Organisation API
  slug: paidnice-com-organisation-api
- baseURL: https://rest.paidnice.com/rest/v1
  baseurl_source: declared
  description: The Stripe Payment API from Paidnice — 1 operation(s) for stripe payment.
  name: Paidnice Stripe Payment API
  slug: paidnice-com-stripe-payment-api
- baseURL: https://rest.paidnice.com/rest/v1
  baseurl_source: declared
  description: The User API from Paidnice — 1 operation(s) for user.
  name: Paidnice User API
  slug: paidnice-com-user-api
artifact_total: 22
asyncapis:
- description: ''
  name: Paidnice Com Webhooks
  slug: paidnice-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/paidnice-com/capabilities/paidnice-com-capability-edges.yml
  title: Paidnice Business Capability Map
  type: CapabilityMap
  url: capabilities/paidnice-com-capability-edges.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://help.paidnice.com/getting-started/how-paidnice-works
- group: docs
  title: ''
  type: APIReference
  url: https://docs.paidnice.com/
- group: agent
  href: https://artifacts.apis.io/paidnice-com/agentic-access/paidnice-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/paidnice-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/paidnice-com/plans/paidnice-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/paidnice-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/paidnice-com/rules/paidnice-com-rules.yml
  title: ''
  type: Spectral
  url: rules/paidnice-com-rules.yml
- group: design
  href: https://artifacts.apis.io/paidnice-com/json-ld/paidnice-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/paidnice-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/paidnice-com/vocabulary/paidnice-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/paidnice-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/paidnice-com/asyncapi/paidnice-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/paidnice-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/paidnice-com/data-model/paidnice-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/paidnice-com-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.paidnice.com/security
- group: design
  href: https://artifacts.apis.io/paidnice-com/errors/paidnice-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/paidnice-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/paidnice-com/conformance/paidnice-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/paidnice-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/paidnice-com/llms/paidnice-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/paidnice-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/paidnice-com/well-known/paidnice-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/paidnice-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/paidnice-com/hosts/paidnice-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/paidnice-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/paidnice-com/vendors/paidnice-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/paidnice-com-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://www.paidnice.com/integrations/webhooks
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.paidnice.com/terms
- group: start
  title: ''
  type: SignUp
  url: https://www.paidnice.com/sign-up
- group: auth
  title: ''
  type: Security
  url: https://www.paidnice.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.paidnice.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.paidnice.com/industries/media
- group: auth
  href: https://artifacts.apis.io/paidnice-com/authentication/paidnice-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/paidnice-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/paidnice-com/security/paidnice-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/paidnice-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/paidnice-com/security/paidnice-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/paidnice-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.paidnice.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.paidnice.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.paidnice.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.paidnice.com/contact
created: '2026-11-20'
description: Paidnice provides accounts receivable automation for Xero and QuickBooks, offering features such as automated reminders, AI‑driven reply handling, late‑fee enforcement, shared inboxes, escalation workflows, customer payment portals, and flexible payment plans. The platform helps businesses reduce late payments, streamline collections, and gain actionable cash‑flow insights.
image: https://www.paidnice.com/og/index.png
json_schemas:
- name: Action
  property_count: 18
  slug: paidnice-com-action
- name: ContactPolicyCheck
  property_count: 1
  slug: paidnice-com-contact-policy-check
- name: Contact
  property_count: 13
  slug: paidnice-com-contact
- name: InvoicePolicyCheck
  property_count: 3
  slug: paidnice-com-invoice-policy-check
- name: Invoice
  property_count: 29
  slug: paidnice-com-invoice
- name: StripePayment
  property_count: 16
  slug: paidnice-com-stripe-payment
jsonld:
- class_count: 18
  name: Paidnice Com Context
  property_count: 104
  slug: paidnice-com-context
layout: provider
modified: '2026-11-20'
name: Paidnice
nav: Providers
network: true
overview: 'Paidnice publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Action API, Contact API, Inbound API, and 5 more. Tagged areas include AR Automation, Accounting, Payments, Artificial Intelligence, and Software-as-a-Service.


  The Paidnice catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Paidnice''s developer surface includes getting-started guide, API reference, signup flow, authentication, pricing, engineering blog, support, and 23 more developer resources.'
plans:
- name: Paidnice Plans Pricing
  plan_count: 3
  slug: paidnice-com-plans-pricing
random_paper: 33
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Paidnice API Rules
  rule_count: 58
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 3
  slug: paidnice-com-rules
score:
  band: developing
  composite: 53.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.93
      facet: regulatory
      mean: 19.5
      score: 25.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.5
  coverage:
    artifact_dirs: 24
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 74.5
    developer_ergonomics: 37.2
    discoverability: 75.0
    operational_transparency: 16.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 53.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 25.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Paidnice Authentication
  slug: paidnice-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Paidnice Domain Security
  slug: paidnice-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Paidnice Trust Center
  slug: paidnice-com-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, GDPR
slug: paidnice-com
tags:
- AR Automation
- Accounting
- Payments
- Artificial Intelligence
- Software-as-a-Service
website: https://www.paidnice.com/
---
