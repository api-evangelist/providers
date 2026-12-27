---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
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
    pagination_ratio: na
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
  score: 26.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: BankID Relying Party API for authentication and signing
  name: Relying Party API
  slug: relying-party-api
- description: Verify ID card from BankID
  name: ID Card Verification API
  slug: id-card-verification-api
- baseURL: https://appapi2.bankid.com/rp/v6.0
  baseurl_source: declared
  description: The Auth API from BankID — 1 operation(s) for auth.
  name: BankID Auth API
  slug: bankid-auth-api
- baseURL: https://appapi2.bankid.com/rp/v6.0
  baseurl_source: declared
  description: The Cancel API from BankID — 1 operation(s) for cancel.
  name: BankID Cancel API
  slug: bankid-cancel-api
- baseURL: https://appapi2.bankid.com/rp/v6.0
  baseurl_source: declared
  description: The Collect API from BankID — 1 operation(s) for collect.
  name: BankID Collect API
  slug: bankid-collect-api
- baseURL: https://appapi2.bankid.com/rp/v6.0
  baseurl_source: declared
  description: The Other API from BankID — 1 operation(s) for other.
  name: BankID Other API
  slug: bankid-other-api
- baseURL: https://appapi2.bankid.com/rp/v6.0
  baseurl_source: declared
  description: The Payment API from BankID — 2 operation(s) for payment.
  name: BankID Payment API
  slug: bankid-payment-api
- baseURL: https://appapi2.bankid.com/rp/v6.0
  baseurl_source: declared
  description: The Phone API from BankID — 4 operation(s) for phone.
  name: BankID Phone API
  slug: bankid-phone-api
- baseURL: https://appapi2.bankid.com/rp/v6.0
  baseurl_source: declared
  description: The Sign API from BankID — 1 operation(s) for sign.
  name: BankID Sign API
  slug: bankid-sign-api
artifact_total: 25
common:
- group: other
  href: https://artifacts.apis.io/bankid/capabilities/bankid-capability-edges.yml
  title: BankID Business Capability Map
  type: CapabilityMap
  url: capabilities/bankid-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/bankid/rules/bankid-rules.yml
  title: ''
  type: Spectral
  url: rules/bankid-rules.yml
- group: design
  href: https://artifacts.apis.io/bankid/json-ld/bankid-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/bankid-context.jsonld
- group: design
  href: https://artifacts.apis.io/bankid/vocabulary/bankid-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/bankid-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/bankid/conformance/bankid-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bankid-conformance.yml
- group: design
  href: https://artifacts.apis.io/bankid/data-model/bankid-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bankid-data-model.yml
- group: design
  href: https://artifacts.apis.io/bankid/errors/bankid-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bankid-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/bankid/llms/bankid-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bankid-llms.txt
- group: auth
  href: https://artifacts.apis.io/bankid/well-known/bankid-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bankid-support-security.txt
- group: auth
  href: https://artifacts.apis.io/bankid/well-known/bankid-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bankid-status-security.txt
- group: auth
  href: https://artifacts.apis.io/bankid/well-known/bankid-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bankid-security.txt
- group: auth
  href: https://artifacts.apis.io/bankid/well-known/bankid-developers-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bankid-developers-security.txt
- group: auth
  href: https://artifacts.apis.io/bankid/well-known/bankid-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bankid-app-security.txt
- group: agent
  href: https://artifacts.apis.io/bankid/well-known/bankid-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bankid-well-known.yml
- group: other
  href: https://artifacts.apis.io/bankid/hosts/bankid-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bankid-hosts.yml
- group: other
  href: https://artifacts.apis.io/bankid/vendors/bankid-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bankid-vendors.yml
- group: build
  href: https://artifacts.apis.io/bankid/packages/bankid-packages.yml
  title: ''
  type: SDKs
  url: packages/bankid-packages.yml
- group: build
  href: https://artifacts.apis.io/bankid/packages/bankid-packages.yml
  title: ''
  type: Packages
  url: packages/bankid-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.bankid.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.bankid.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.bankid.com/getting-started/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://developers.bankid.com/llms.txt
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/BankID
- group: auth
  href: https://artifacts.apis.io/bankid/security/bankid-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bankid-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.bankid.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.bankid.com/om-oss
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bankid.com/juridik/integritetspolicy-bankid
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bankid.com/juridik/integritetspolicy-finansiell-id-teknik
- group: commercial
  href: https://artifacts.apis.io/bankid/terms/bankid-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bankid-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bankid/privacy/bankid-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bankid-privacy-policy.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://status.bankid.com/mcp
  - status: 200
    url: https://bankid.com/
  reason: no-developer-program
  state: none
created: '2026-10-15'
description: BankID provides a digital identification and signing solution used widely across Sweden for secure online authentication and electronic signatures. It enables banks, government services, and private enterprises to verify user identities and authorize transactions through a mobile app and web integrations, supporting strong customer authentication and compliance with eIDAS standards. The platform offers APIs for developers to integrate BankID verification, signing, and user flow management into their applications, facilitating seamless and secure digital interactions.
image: https://www.bankid.com/assets/stock/press-material/bankid_start02-lo.jpg
json_schemas:
- name: auth_request
  property_count: 9
  slug: bankid-auth-request
- name: collect_request
  property_count: 1
  slug: bankid-collect-request
- name: collect_response
  property_count: 4
  slug: bankid-collect-response
- name: empty_response
  property_count: 0
  slug: bankid-empty-response
- name: limited_response
  property_count: 1
  slug: bankid-limited-response
- name: otherPayment_request
  property_count: 11
  slug: bankid-other-payment-request
- name: paymentBulk_request
  property_count: 9
  slug: bankid-payment-bulk-request
- name: payment_request
  property_count: 11
  slug: bankid-payment-request
- name: phoneAuth_request
  property_count: 6
  slug: bankid-phone-auth-request
- name: phonePaymentBulk_request
  property_count: 6
  slug: bankid-phone-payment-bulk-request
- name: phonePayment_request
  property_count: 8
  slug: bankid-phone-payment-request
- name: phoneSign_request
  property_count: 6
  slug: bankid-phone-sign-request
- name: sign_request
  property_count: 9
  slug: bankid-sign-request
jsonld:
- class_count: 38
  name: Bankid Context
  property_count: 51
  slug: bankid-context
layout: provider
modified: '2026-10-15'
name: BankID
nav: Providers
network: true
overview: 'BankID publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Auth API, Cancel API, Collect API, and 6 more. Tagged areas include Company, Authentication, eIDAS, Digital Identity, and Sweden.


  The BankID catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  BankID''s developer surface includes getting-started guide, API reference, documentation, and 27 more developer resources.'
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 56
  extends:
  - spectral:oas
  name: BankID API Rules
  rule_count: 15
  severity_counts:
    error: 13
    hint: 0
    info: 1
    warn: 1
  slug: bankid-rules
score:
  band: developing
  composite: 45.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.04
      facet: regulatory
      mean: 15.1
      score: 22.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.64
  coverage:
    artifact_dirs: 21
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 66.5
    developer_ergonomics: 44.2
    discoverability: 83.9
    operational_transparency: 28.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - sweden
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  previous_composite: 45.6
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/bankid/bankid-2026-11-03T121536.png
security:
- kind: domain-security
  name: BankID Domain Security
  slug: bankid-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: bankid
tags:
- Company
- Authentication
- eIDAS
- Digital Identity
- Sweden
website: https://www.bankid.com/
---
