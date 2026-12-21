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
  band: human-only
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
    idempotency: false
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
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-20'
api_count: 1
apis:
- description: BankUnited's first-party developer portal ("API Experience Hub"), a Salesforce Experience Cloud site backed by MuleSoft Anypoint Exchange. Provides self-service developer registration, OAuth applicati
  name: BankUnited API Experience Hub
  slug: bankunited-api-experience-hub
artifact_total: 4
common:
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
- group: agent
  href: https://artifacts.apis.io/bankunited/llms/bankunited-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bankunited-llms.txt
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
created: '2026-07-23'
description: 'BankUnited, N.A. is a national bank (OCC-chartered National Association) and the principal subsidiary of BankUnited, Inc. (NYSE: BKU), a bank holding company headquartered in Miami Lakes, Florida. With roughly $35 billion in total assets and banking centers across Florida, the New York metro area, Dallas, Atlanta, New Jersey and North Carolina, it is a mid-size regional commercial and consumer bank focused on business banking, commercial lending and treasury/depository services. On the open-finance front, BankUnited runs a first-party developer portal branded the "API Experience Hub" (developer.bankunited.com), a Salesforce Experience Cloud site fronting a MuleSoft Anypoint Exchange catalog with self-service registration, OAuth application provisioning and API contracts; the specific API products and any OpenAPI specifications sit behind portal registration/login rather than being openly downloadable. No FDX-conformant public data-access API or published CFPB Section 1033 posture
  is documented; consumer-permissioned account data is reached primarily through third-party aggregators (e.g. Plaid) rather than a public first-party consumer data API.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-23'
name: BankUnited
nav: Providers
network: true
overview: 'BankUnited is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Financial Services, Banking, United States, Regional Bank, and Commercial Banking.


  BankUnited''s developer surface includes authentication, signup flow, developer portal, engineering blog, and 17 more developer resources.'
random_paper: 21
scopes:
- name: BankUnited Scopes
  scope_count: 36
  slug: bankunited-scopes
  summary_line: 36 scopes · authorizationCode
score:
  band: thin
  composite: 27.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.83
      facet: regulatory
      mean: 20.4
      score: 32.6
      weight: 0.15
    base: 25.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.79
  coverage:
    artifact_dirs: 15
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.8
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 0.0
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
  previous_composite: 28.6
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 32.6
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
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
