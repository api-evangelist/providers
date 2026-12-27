---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 26.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Bouygues Telecom Agentic Access
  operation_count: 5
  slug: bouygues-telecom-agentic-access
  summary_line: 5 operations · 4 acting
api_count: 5
apis:
- description: 'Correct and check an address according to a location validator repository (with French Postal standard). Version 1.1.0 is listed in the developer portal catalog; no downloadable OpenAPI was linked on '
  name: Bouygues Telecom Normalize Postal Address API
  slug: normalize-postal-address
- baseURL: https://open.api.bouyguestelecom.fr/trial
  baseurl_source: declared
  description: Check the eligibility of a phone number portability
  name: Bouygues Telecom Check Eligibility For Portability API
  slug: bouygues-telecom-checkeligibilityforportability-api
- baseURL: https://open.api.bouyguestelecom.fr/trial
  baseurl_source: declared
  description: Check wether an email Address is already associated with a customer Account and is valid
  name: Bouygues Telecom Check Email Address API
  slug: bouygues-telecom-checkemailaddress-api
- baseURL: https://open.api.bouyguestelecom.fr/trial
  baseurl_source: declared
  description: Check customer IBAN eligibility to create an order
  name: Bouygues Telecom Check Iban API
  slug: bouygues-telecom-checkiban-api
- baseURL: https://open.api.bouyguestelecom.fr/trial
  baseurl_source: declared
  description: Create Bouygues Telecom Customer Account
  name: Bouygues Telecom Create Customer Account API
  slug: bouygues-telecom-createcustomeraccount-api
- baseURL: https://api.bouyguestelecom.fr/customer-management/v1/usage-consumptions/mobile-data
  baseurl_source: declared
  description: The Customer Management API from Bouygues Telecom — 1 operation(s) for customer management.
  name: Bouygues Telecom Customer Management API
  slug: bouygues-telecom-customer-management-api
artifact_total: 22
common:
- group: other
  href: https://artifacts.apis.io/bouygues-telecom/capabilities/bouygues-telecom-capability-edges.yml
  title: Bouygues Telecom Business Capability Map
  type: CapabilityMap
  url: capabilities/bouygues-telecom-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/bouygues-telecom/well-known/bouygues-telecom-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bouygues-telecom-app-security.txt
- group: agent
  href: https://artifacts.apis.io/bouygues-telecom/well-known/bouygues-telecom-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bouygues-telecom-well-known.yml
- group: agent
  href: https://artifacts.apis.io/bouygues-telecom/agentic-access/bouygues-telecom-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bouygues-telecom-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/bouygues-telecom/rules/bouygues-telecom-rules.yml
  title: ''
  type: Spectral
  url: rules/bouygues-telecom-rules.yml
- group: design
  href: https://artifacts.apis.io/bouygues-telecom/json-ld/bouygues-telecom-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/bouygues-telecom-context.jsonld
- group: design
  href: https://artifacts.apis.io/bouygues-telecom/vocabulary/bouygues-telecom-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/bouygues-telecom-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/bouygues-telecom/data-model/bouygues-telecom-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bouygues-telecom-data-model.yml
- group: design
  href: https://artifacts.apis.io/bouygues-telecom/conventions/bouygues-telecom-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bouygues-telecom-conventions.yml
- group: start
  href: https://artifacts.apis.io/bouygues-telecom/sandbox/bouygues-telecom-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/bouygues-telecom-sandbox.yml
- group: auth
  title: ''
  type: Security
  url: https://app.yogosha.com/cvd/bouygues-telecom/PkK9PX6Iia0Ts5ya8A5dl
- group: auth
  href: https://artifacts.apis.io/bouygues-telecom/security/bouygues-telecom-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/bouygues-telecom-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/bouygues-telecom/errors/bouygues-telecom-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bouygues-telecom-problem-types.yml
- group: design
  href: https://artifacts.apis.io/bouygues-telecom/conformance/bouygues-telecom-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bouygues-telecom-conformance.yml
- group: other
  href: https://artifacts.apis.io/bouygues-telecom/hosts/bouygues-telecom-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bouygues-telecom-hosts.yml
- group: other
  href: https://artifacts.apis.io/bouygues-telecom/vendors/bouygues-telecom-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bouygues-telecom-vendors.yml
- group: auth
  href: https://artifacts.apis.io/bouygues-telecom/authentication/bouygues-telecom-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bouygues-telecom-authentication.yml
- group: auth
  href: https://artifacts.apis.io/bouygues-telecom/security/bouygues-telecom-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bouygues-telecom-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.bouyguestelecom.fr/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.bouyguestelecom.fr/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.bouyguestelecom.fr/api-catalog
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.bouyguestelecom.fr/docs/getting-started
- group: operate
  title: ''
  type: Support
  url: https://developer.bouyguestelecom.fr/contact
- group: company
  title: ''
  type: Blog
  url: https://developer.bouyguestelecom.fr/publications
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/BouyguesTelecom
- group: start
  title: ''
  type: Login
  url: https://developer.bouyguestelecom.fr/user/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developer.bouyguestelecom.fr/legal-notice
created: '2026-11-24'
description: Bouygues Telecom is a French mobile, fixed-line, fibre and TV operator (a subsidiary of the Bouygues group). Its Open Innovation developer portal at developer.bouyguestelecom.fr publishes an API catalog of customer- and order-management APIs (check portability, check email address, check IBAN, create customer account, check mobile data usage, normalize postal address) with OpenAPI 3 descriptions, a sandbox/trial environment with secured mocks, and OAuth2 client-credentials access via oauth2.bouyguestelecom.fr.
image: https://developer.bouyguestelecom.fr/themes/custom/bouygues/favicon.ico
json_schemas:
- name: CheckEligibilityForPortabilityIn
  property_count: 2
  slug: bouygues-telecom-check-eligibility-for-portability-in
- name: CheckEligibilityForPortabilityOut
  property_count: 2
  slug: bouygues-telecom-check-eligibility-for-portability-out
- name: CheckEmailAddressOut
  property_count: 2
  slug: bouygues-telecom-check-email-address-out
- name: CheckIbanIn
  property_count: 1
  slug: bouygues-telecom-check-iban-in
- name: CkeckEmailAddressIn
  property_count: 1
  slug: bouygues-telecom-ckeck-email-address-in
- name: CustomerAccount
  property_count: 7
  slug: bouygues-telecom-customer-account
- name: Usages
  property_count: 1
  slug: bouygues-telecom-usages
jsonld:
- class_count: 25
  name: Bouygues Telecom Context
  property_count: 24
  slug: bouygues-telecom-context
layout: provider
modified: '2026-11-24'
name: Bouygues Telecom
nav: Providers
network: true
overview: 'Bouygues Telecom publishes 5 API contracts, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Check Eligibility For Portability API, Check Email Address API, Check Iban API, and 3 more. Tagged areas include Company, Telecommunications, Mobile, Internet Service Provider, and France.


  The Bouygues Telecom catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Bouygues Telecom''s developer surface includes sandbox, authentication, API reference, getting-started guide, support, engineering blog, and 21 more developer resources.'
plans:
- name: Bouygues Telecom Plans Pricing
  plan_count: 0
  slug: bouygues-telecom-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 0
  name: Bouygues Telecom Rate Limits
  slug: bouygues-telecom-rate-limits
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Bouygues Telecom API Rules
  rule_count: 66
  severity_counts:
    error: 50
    hint: 0
    info: 14
    warn: 2
  slug: bouygues-telecom-rules
scopes:
- name: Bouygues Telecom Scopes
  scope_count: 0
  slug: bouygues-telecom-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: developing
  composite: 42.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.64
      facet: regulatory
      mean: 20.4
      score: 31.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.32
  coverage:
    artifact_dirs: 25
    catalog_earned: 65.8
    catalog_earned_first_party: 0.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 66.9
    developer_ergonomics: 62.8
    discoverability: 71.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 42.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 31.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Bouygues Telecom Authentication
  slug: bouygues-telecom-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Bouygues Telecom Domain Security
  slug: bouygues-telecom-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Bouygues Telecom Vulnerability Disclosure
  slug: bouygues-telecom-vulnerability-disclosure
  summary_line: contact published
slug: bouygues-telecom
tags:
- Company
- Telecommunications
- Mobile
- Internet Service Provider
- France
- Customer Management
website: https://www.bouyguestelecom.fr/
---
