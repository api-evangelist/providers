---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: The NexPay API provides payment processing, invoicing, and reconciliation endpoints for education sector payments. Documentation is at https://nexpay.com.au/api/.
  name: NexPay API
  slug: nexpay-api
- baseURL: https://auth-sandbox.nexpay.com.au
  baseurl_source: declared
  description: 'NexPay API as documented publicly: 111 operations. Contract generated from the documentation by API Evangelist (2026-11-19); not the provider''s own document.'
  name: NexPay API
  slug: nexpay-com-au-api
artifact_total: 15
common:
- group: operate
  href: https://artifacts.apis.io/nexpay-com-au/rate-limits/nexpay-com-au-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nexpay-com-au-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/nexpay-com-au/rules/nexpay-com-au-rules.yml
  title: ''
  type: Spectral
  url: rules/nexpay-com-au-rules.yml
- group: design
  href: https://artifacts.apis.io/nexpay-com-au/json-ld/nexpay-com-au-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/nexpay-com-au-context.jsonld
- group: design
  href: https://artifacts.apis.io/nexpay-com-au/vocabulary/nexpay-com-au-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nexpay-com-au-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/nexpay-com-au/data-model/nexpay-com-au-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nexpay-com-au-data-model.yml
- group: design
  href: https://artifacts.apis.io/nexpay-com-au/conventions/nexpay-com-au-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/nexpay-com-au-conventions.yml
- group: design
  href: https://artifacts.apis.io/nexpay-com-au/conventions/nexpay-com-au-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nexpay-com-au-conventions.yml
- group: start
  href: https://artifacts.apis.io/nexpay-com-au/sandbox/nexpay-com-au-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/nexpay-com-au-sandbox.yml
- group: auth
  title: ''
  type: Compliance
  url: https://nexpay.com.au/trust/
- group: auth
  title: ''
  type: Security
  url: https://nexpay.com.au/trust/
- group: auth
  href: https://artifacts.apis.io/nexpay-com-au/authentication/nexpay-com-au-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nexpay-com-au-authentication.yml
- group: design
  href: https://artifacts.apis.io/nexpay-com-au/conformance/nexpay-com-au-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nexpay-com-au-conformance.yml
- group: agent
  href: https://artifacts.apis.io/nexpay-com-au/llms/nexpay-com-au-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nexpay-com-au-llms.txt
- group: auth
  href: https://artifacts.apis.io/nexpay-com-au/well-known/nexpay-com-au-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/nexpay-com-au-security.txt
- group: agent
  href: https://artifacts.apis.io/nexpay-com-au/well-known/nexpay-com-au-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nexpay-com-au-well-known.yml
- group: other
  href: https://artifacts.apis.io/nexpay-com-au/hosts/nexpay-com-au-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nexpay-com-au-hosts.yml
- group: other
  href: https://artifacts.apis.io/nexpay-com-au/vendors/nexpay-com-au-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nexpay-com-au-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://nexpay1.statuspage.io/
- group: company
  title: ''
  type: Newsroom
  url: https://nexpay.com.au/media/
- group: start
  title: ''
  type: SignUp
  url: https://app.nexpay.com.au/auth/signup
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.nexpay.com.au/docs/guides/quick-start
- group: auth
  href: https://artifacts.apis.io/nexpay-com-au/security/nexpay-com-au-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/nexpay-com-au-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/nexpay-com-au/security/nexpay-com-au-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/nexpay-com-au-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/nexpay-com-au/security/nexpay-com-au-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nexpay-com-au-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nexpay.com.au/
- group: docs
  title: ''
  type: Documentation
  url: https://nexpay.com.au/api/
- group: docs
  title: ''
  type: APIReference
  url: https://nexpay.com.au/api/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nexpay.com.au/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nexpay.com.au/privacy-policy/
- group: company
  title: ''
  type: Blog
  url: https://nexpay.com.au/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://nexpay.com.au/pricing/
- group: auth
  href: https://artifacts.apis.io/nexpay-com-au/security/nexpay-com-au-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/nexpay-com-au-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/nexpay-com-au/security/nexpay-com-au-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/nexpay-com-au-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/nexpay-com-au/security/nexpay-com-au-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nexpay-com-au-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nexpay.com.au/
coverage:
  checked: '2026-11-19'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL contract could be found despite public documentation.
  evidence:
  - status: 404
    url: https://api.nexpay.com.au/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-19'
description: NexPay provides international payment solutions for the education sector, enabling students to pay tuition in their own currency while schools, agents, and partners receive funds across borders. The platform offers invoicing, payment plans, reconciliation, and commission payouts, integrating with Xero, QuickBooks, HubSpot, and more, and leverages AI automation for efficient processing.
image: https://nexpay.com.au/nexpay-cover.jpg
json_schemas:
- name: PostV1PaymentIntentsRequest
  property_count: 5
  slug: nexpay-com-au-post-v1-payment-intents-request
- name: PostV1PaymentIntentsResponse
  property_count: 5
  slug: nexpay-com-au-post-v1-payment-intents-response
- name: PostV2DevApiKeysResponse
  property_count: 9
  slug: nexpay-com-au-post-v2-dev-api-keys-response
- name: PostV2PaymentIntentsRequest
  property_count: 8
  slug: nexpay-com-au-post-v2-payment-intents-request
- name: PostV2PaymentIntentsRequirementsRequest
  property_count: 4
  slug: nexpay-com-au-post-v2-payment-intents-requirements-request
- name: PostV2QuotesRequest
  property_count: 3
  slug: nexpay-com-au-post-v2-quotes-request
jsonld:
- class_count: 16
  name: Nexpay Com Au Context
  property_count: 42
  slug: nexpay-com-au-context
layout: provider
modified: '2026-11-19'
name: NexPay
nav: Providers
network: true
overview: 'NexPay is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Payments, Education, International, and Fintech.


  The NexPay catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  NexPay''s developer surface includes sandbox, authentication, signup flow, getting-started guide, documentation, API reference, engineering blog, and 28 more developer resources.'
random_paper: 4
rate_limits:
- limit_count: 5
  name: NexPay Rate Limits
  slug: nexpay-com-au-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: NexPay API Rules
  rule_count: 46
  severity_counts:
    error: 39
    hint: 0
    info: 2
    warn: 5
  slug: nexpay-com-au-rules
score:
  band: developing
  composite: 44.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.8
      facet: regulatory
      mean: 19.5
      score: 31.5
      weight: 0.15
    base: 42.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.77
  coverage:
    artifact_dirs: 21
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 22.0
    contract_quality: 30.1
    developer_ergonomics: 48.8
    discoverability: 85.7
    operational_transparency: 52.4
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - global
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 44.8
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
    score: 31.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: NexPay Authentication
  slug: nexpay-com-au-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: NexPay Domain Security
  slug: nexpay-com-au-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: NexPay Vulnerability Disclosure
  slug: nexpay-com-au-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: NexPay Trust Center
  slug: nexpay-com-au-trust-center
  summary_line: PCI DSS, GDPR
slug: nexpay-com-au
tags:
- Company
- Payments
- Education
- International
- Fintech
website: https://nexpay.com.au/
---
