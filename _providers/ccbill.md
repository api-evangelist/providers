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
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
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
    idempotency: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Provides merchants with endpoints to create payment tokens and process transactions via a RESTful API.
  name: CCBill RESTful Transaction API
  slug: ccbill-restful-transaction-api
- baseURL: https://api.ccbill.com
  baseurl_source: declared
  description: 'Ccbill API as documented publicly: 8 operations. Contract generated from the documentation by API Evangelist (2026-11-16); not the provider''s own document.'
  name: Ccbill API
  slug: ccbill-api
artifact_total: 7
asyncapis:
- description: ''
  name: Ccbill Webhooks
  slug: ccbill-webhooks
common:
- group: other
  href: https://artifacts.apis.io/ccbill/capabilities/ccbill-capability-edges.yml
  title: Ccbill Business Capability Map
  type: CapabilityMap
  url: capabilities/ccbill-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/ccbill/vendors/ccbill-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ccbill-vendors.yml
- group: design
  href: https://artifacts.apis.io/ccbill/rules/ccbill-rules.yml
  title: ''
  type: Spectral
  url: rules/ccbill-rules.yml
- group: design
  href: https://artifacts.apis.io/ccbill/vocabulary/ccbill-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ccbill-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/ccbill/asyncapi/ccbill-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/ccbill-webhooks.yml
- group: auth
  title: ''
  type: Compliance
  url: https://ccbill.com/compliance
- group: auth
  href: https://artifacts.apis.io/ccbill/authentication/ccbill-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ccbill-authentication.yml
- group: build
  href: https://artifacts.apis.io/ccbill/errors/ccbill-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/ccbill-decline-codes.yml
- group: design
  href: https://artifacts.apis.io/ccbill/conformance/ccbill-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ccbill-conformance.yml
- group: other
  href: https://artifacts.apis.io/ccbill/hosts/ccbill-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ccbill-hosts.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.ccbill.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CCBill
- group: auth
  href: https://artifacts.apis.io/ccbill/security/ccbill-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/ccbill-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/ccbill/security/ccbill-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ccbill-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ccbill.com/
- group: docs
  title: ''
  type: Documentation
  url: https://ccbill.com/doc/
- group: docs
  title: ''
  type: APIReference
  url: https://ccbill.com/doc/ccbill-restful-transaction-api
- group: commercial
  title: ''
  type: Pricing
  url: https://ccbill.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://ccbill.com/blog
- group: operate
  title: ''
  type: Support
  url: https://ccbill.com/help
coverage:
  checked: '2026-11-16'
  detail: Documentation pages are rendered via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://ccbill.com/doc/ccbill-restful-transaction-api
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-16'
description: CCBill provides online payment services, offering merchants a comprehensive suite of tools including payment gateway, recurring billing, smart checkout, and omnichannel solutions. Their platform supports various industries such as e‑commerce, subscription services, and high‑risk businesses, emphasizing security, compliance, and customizable checkout experiences.
image: https://ccbill.com/wp-content/uploads/ccbill-logo-social.png
layout: provider
modified: '2026-11-16'
name: Ccbill
nav: Providers
network: true
overview: 'Ccbill is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Payments, Merchant Services, Billing, Subscription, and E-Commerce.


  The Ccbill catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Ccbill''s developer surface includes authentication, documentation, API reference, pricing, engineering blog, support, and 14 more developer resources.'
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: Ccbill API Rules
  rule_count: 36
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 1
  slug: ccbill-rules
score:
  band: thin
  composite: 27.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.59
      facet: regulatory
      mean: 19.5
      score: 15.6
      weight: 0.15
    base: 28.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.49
  coverage:
    artifact_dirs: 18
    catalog_earned: 37.8
    catalog_earned_first_party: 0.0
    catalog_gap: 77.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 22.0
    contract_quality: 20.3
    developer_ergonomics: 34.9
    discoverability: 57.1
    operational_transparency: 26.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.5
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 15.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Ccbill Authentication
  slug: ccbill-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Ccbill Domain Security
  slug: ccbill-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Ccbill Trust Center
  slug: ccbill-trust-center
  summary_line: PCI DSS
slug: ccbill
tags:
- Payments
- Merchant Services
- Billing
- Subscription
- E-Commerce
- Security
website: https://ccbill.com/
---
