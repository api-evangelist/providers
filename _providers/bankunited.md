---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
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
    error_semantics: false
    event_surface_described: false
    idempotency: derived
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: BankUnited's first-party developer portal ("API Experience Hub"), a Salesforce Experience Cloud site backed by MuleSoft Anypoint Exchange. Provides self-service developer registration, OAuth applicati
  name: BankUnited API Experience Hub
  slug: bankunited-api-experience-hub
- baseURL: https://Ml7a2k34dev.bankunited.com
  baseurl_source: declared
  description: BankUnited API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-23); not the provider's own document.
  name: BankUnited API
  slug: bankunited-api
artifact_total: 13
common:
- group: design
  href: https://artifacts.apis.io/bankunited/rules/bankunited-rules.yml
  title: ''
  type: Spectral
  url: rules/bankunited-rules.yml
- group: design
  href: https://artifacts.apis.io/bankunited/json-ld/bankunited-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/bankunited-context.jsonld
- group: design
  href: https://artifacts.apis.io/bankunited/vocabulary/bankunited-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/bankunited-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/bankunited/data-model/bankunited-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bankunited-data-model.yml
- group: design
  href: https://artifacts.apis.io/bankunited/conventions/bankunited-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/bankunited-conventions.yml
- group: design
  href: https://artifacts.apis.io/bankunited/conventions/bankunited-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bankunited-conventions.yml
- group: other
  href: https://artifacts.apis.io/bankunited/hosts/bankunited-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/bankunited-hosts.yml
- group: build
  href: https://artifacts.apis.io/bankunited/integrations/bankunited-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/bankunited-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/bankunited/vendors/bankunited-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/bankunited-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://developer.bankunited.com/
- group: auth
  href: https://artifacts.apis.io/bankunited/security/bankunited-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bankunited-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/bankunited/well-known/bankunited-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bankunited-well-known.yml
- group: auth
  href: https://artifacts.apis.io/bankunited/authentication/bankunited-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bankunited-authentication.yml
- group: auth
  href: https://artifacts.apis.io/bankunited/scopes/bankunited-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/bankunited-scopes.yml
- group: design
  href: https://artifacts.apis.io/bankunited/conformance/bankunited-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bankunited-conformance.yml
- group: start
  title: ''
  type: Signup
  url: https://developer.bankunited.com/aeh/s/login
- group: start
  title: ''
  type: Login
  url: https://developer.bankunited.com/aeh/s/login
- group: company
  title: ''
  type: Website
  url: https://www.bankunited.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.bankunited.com/s/
- group: start
  title: ''
  type: Portal
  url: https://developer.bankunited.com/aeh/s/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bankunited
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/bankunited
- group: company
  title: ''
  type: Blog
  url: https://www.bankunited.com/resource-corner
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bankunited.com/legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bankunited.com/privacy
- group: auth
  title: ''
  type: Security
  url: https://www.bankunited.com/security
- group: commercial
  href: https://artifacts.apis.io/bankunited/terms/bankunited-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bankunited-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bankunited/privacy/bankunited-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bankunited-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bankunited/eligibility/bankunited-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bankunited-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/bankunited/data-license/bankunited-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bankunited-data-license.yml
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 401
    url: https://developer.bankunited.com/mcp/v1
  - status: 200
    url: https://www.bankunited.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-07-23'
description: 'BankUnited, N.A. is a national bank (OCC-chartered National Association) and the principal subsidiary of BankUnited, Inc. (NYSE: BKU), a bank holding company headquartered in Miami Lakes, Florida. With roughly $35 billion in total assets and banking centers across Florida, the New York metro area, Dallas, Atlanta, New Jersey and North Carolina, it is a mid-size regional commercial and consumer bank focused on business banking, commercial lending and treasury/depository services. On the open-finance front, BankUnited runs a first-party developer portal branded the "API Experience Hub" (developer.bankunited.com), a Salesforce Experience Cloud site fronting a MuleSoft Anypoint Exchange catalog with self-service registration, OAuth application provisioning and API contracts; the specific API products and any OpenAPI specifications sit behind portal registration/login rather than being openly downloadable. No FDX-conformant public data-access API or published CFPB Section 1033 posture
  is documented; consumer-permissioned account data is reached primarily through third-party aggregators (e.g. Plaid) rather than a public first-party consumer data API.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
json_schemas:
- name: GetBkuOpenBankingEapiV2TestApiV2Accounts2B6Tinhegovn3Ixhyhbk3
  property_count: 2
  slug: bankunited-get-bku-open-banking-eapi-v2-test-api-v2-accounts2-b6-tinhegovn3-ixhyhbk3
- name: PostAccountInquiryResponse
  property_count: 24
  slug: bankunited-post-account-inquiry-response
- name: PostApiV1AccountInquiryResponse
  property_count: 23
  slug: bankunited-post-api-v1-account-inquiry-response
- name: PostStopCheckRequest
  property_count: 17
  slug: bankunited-post-stop-check-request
- name: PostTransferRequest
  property_count: 12
  slug: bankunited-post-transfer-request
- name: PostTransferResponse
  property_count: 10
  slug: bankunited-post-transfer-response
jsonld:
- class_count: 21
  name: Bankunited Context
  property_count: 69
  slug: bankunited-context
layout: provider
modified: '2026-07-23'
name: BankUnited
nav: Providers
network: true
overview: 'BankUnited is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Financial Services, Banking, United States, Regional Bank, and Commercial Banking.


  The BankUnited catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  BankUnited''s developer surface includes documentation, authentication, signup flow, developer portal, engineering blog, and 25 more developer resources.'
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: BankUnited API Rules
  rule_count: 47
  severity_counts:
    error: 42
    hint: 0
    info: 3
    warn: 2
  slug: bankunited-rules
scopes:
- name: BankUnited Scopes
  scope_count: 36
  slug: bankunited-scopes
  summary_line: 36 scopes · authorizationCode
score:
  band: thin
  composite: 37.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.83
      facet: regulatory
      mean: 20.4
      score: 32.6
      weight: 0.15
    base: 35.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.41
  coverage:
    artifact_dirs: 26
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 9.6
  facets:
    access_clarity: 40.4
    contract_governance: 35.6
    contract_quality: 30.1
    developer_ergonomics: 32.6
    discoverability: 73.2
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 27.8
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 32.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bankunited/bankunited-2026-07-25T202350.png
security:
- kind: authentication
  name: BankUnited Authentication
  slug: bankunited-authentication
  summary_line: oauth2/openIdConnect · 2 schemes
- kind: domain-security
  name: BankUnited Domain Security
  slug: bankunited-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: bankunited
tags:
- Financial Services
- Banking
- United States
- Regional Bank
- Commercial Banking
- Open Finance
website: https://www.bankunited.com/
---
