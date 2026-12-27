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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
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
  score: 25.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://sandbox.credpal.com
  baseurl_source: declared
  description: CredPal API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-15); not the provider's own document.
  name: CredPal API
  slug: credpal-api
artifact_total: 13
asyncapis:
- description: ''
  name: Credpal Webhooks
  slug: credpal-webhooks
common:
- group: operate
  href: https://artifacts.apis.io/credpal/rate-limits/credpal-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/credpal-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/credpal/rules/credpal-rules.yml
  title: ''
  type: Spectral
  url: rules/credpal-rules.yml
- group: design
  href: https://artifacts.apis.io/credpal/json-ld/credpal-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/credpal-context.jsonld
- group: design
  href: https://artifacts.apis.io/credpal/vocabulary/credpal-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/credpal-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/credpal/asyncapi/credpal-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/credpal-webhooks.yml
- group: design
  href: https://artifacts.apis.io/credpal/data-model/credpal-data-model.yml
  title: ''
  type: DataModel
  url: data-model/credpal-data-model.yml
- group: operate
  href: https://artifacts.apis.io/credpal/changelog/credpal-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/credpal-changelog.yml
- group: design
  href: https://artifacts.apis.io/credpal/conventions/credpal-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/credpal-conventions.yml
- group: design
  href: https://artifacts.apis.io/credpal/conventions/credpal-conventions.yml
  title: ''
  type: Conventions
  url: conventions/credpal-conventions.yml
- group: auth
  href: https://artifacts.apis.io/credpal/authentication/credpal-authentication.yml
  title: ''
  type: Authentication
  url: authentication/credpal-authentication.yml
- group: design
  href: https://artifacts.apis.io/credpal/conformance/credpal-conformance.yml
  title: ''
  type: Conformance
  url: conformance/credpal-conformance.yml
- group: other
  href: https://artifacts.apis.io/credpal/hosts/credpal-hosts.yml
  title: ''
  type: Hosts
  url: hosts/credpal-hosts.yml
- group: other
  href: https://artifacts.apis.io/credpal/vendors/credpal-vendors.yml
  title: ''
  type: Vendors
  url: vendors/credpal-vendors.yml
- group: build
  href: https://artifacts.apis.io/credpal/packages/credpal-packages.yml
  title: ''
  type: SDKs
  url: packages/credpal-packages.yml
- group: build
  href: https://artifacts.apis.io/credpal/packages/credpal-packages.yml
  title: ''
  type: Packages
  url: packages/credpal-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://credpal.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://credpal.com/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.credpal.com/changelog
- group: docs
  title: ''
  type: APIReference
  url: https://docs.credpal.com/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.credpal.com/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.credpal.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/credpal
- group: auth
  href: https://artifacts.apis.io/credpal/security/credpal-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/credpal-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://credpal.com
coverage:
  checked: '2026-12-15'
  detail: CredPal website provides only marketing pages with no public API documentation or machine‑readable specifications.
  evidence:
  - status: 200
    url: https://credpal.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-14'
description: CredPal is a fintech platform offering a "Buy Now, Pay Later" service and a wealth platform called Atom that provides asset‑backed credit across stocks and digital assets. The company emphasizes bank‑level encryption, multi‑factor authentication, and compliance with banking regulations. It offers rewards, cashback, and flexible spending limits, and provides merchant tools and a credit card product. CredPal serves consumers looking for flexible financing and investors seeking credit against digital assets.
json_schemas:
- name: GetV1PartnerCreditApplicationsIdResponse
  property_count: 10
  slug: credpal-get-v1-partner-credit-applications-id-response
- name: PostApiConnectV1CheckoutSessionsRequest
  property_count: 4
  slug: credpal-post-api-connect-v1-checkout-sessions-request
- name: PostApiConnectV1PaymentLinksRequest
  property_count: 4
  slug: credpal-post-api-connect-v1-payment-links-request
- name: PostV1CheckoutSessionsRequest
  property_count: 9
  slug: credpal-post-v1-checkout-sessions-request
- name: PostV1PartnerCreditApplicationsRequest
  property_count: 7
  slug: credpal-post-v1-partner-credit-applications-request
- name: PostV1PartnerCreditApplicationsResponse
  property_count: 9
  slug: credpal-post-v1-partner-credit-applications-response
jsonld:
- class_count: 12
  name: Credpal Context
  property_count: 35
  slug: credpal-context
layout: provider
modified: '2026-12-14'
name: CredPal
nav: Providers
network: true
overview: 'CredPal is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Buy Now Pay Later, Credit, Payments, Financial Services, and Wealth Platform.


  The CredPal catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  CredPal''s developer surface includes changelog, authentication, API reference, getting-started guide, documentation, and 19 more developer resources.'
random_paper: 11
rate_limits:
- limit_count: 2
  name: CredPal Rate Limits
  slug: credpal-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: CredPal API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: credpal-rules
score:
  band: thin
  composite: 35.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.32
      facet: regulatory
      mean: 19.5
      score: 17.4
      weight: 0.15
    base: 36.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.7
  coverage:
    artifact_dirs: 21
    catalog_earned: 68.8
    catalog_earned_first_party: 8.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 34.2
    developer_ergonomics: 46.5
    discoverability: 62.5
    operational_transparency: 45.2
  previous_composite: 35.7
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
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: CredPal Authentication
  slug: credpal-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: CredPal Domain Security
  slug: credpal-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: credpal
tags:
- Buy Now Pay Later
- Credit
- Payments
- Financial Services
- Wealth Platform
- Digital Assets
website: https://credpal.com
---
