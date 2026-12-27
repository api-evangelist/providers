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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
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
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 10.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: River's GraphQL data API secured with OAuth 2.0 authorization-code + PKCE and OpenID Connect. Read scopes cover account balances, transactions, identity, and payment networks.
  name: River API
  slug: river-api
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/river-financial/mcp/river-financial-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/river-financial-mcp.yml
- group: company
  title: ''
  type: Website
  url: https://river.com
- group: operate
  title: ''
  type: Support
  url: https://river.com/support
- group: start
  title: ''
  type: SignUp
  url: https://river.com/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://river.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://river.com/legal/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/riverfinancial
- group: operate
  title: ''
  type: StatusPage
  url: https://status.river.com
- group: auth
  title: ''
  type: Compliance
  url: https://river.com/security
- group: auth
  title: ''
  type: Security
  url: https://river.com/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/river-financial/well-known/river-financial-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/river-financial-security.txt
- group: agent
  href: https://artifacts.apis.io/river-financial/well-known/river-financial-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/river-financial-well-known.yml
- group: auth
  href: https://artifacts.apis.io/river-financial/authentication/river-financial-authentication.yml
  title: ''
  type: Authentication
  url: authentication/river-financial-authentication.yml
- group: auth
  href: https://artifacts.apis.io/river-financial/scopes/river-financial-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/river-financial-scopes.yml
- group: design
  href: https://artifacts.apis.io/river-financial/conventions/river-financial-conventions.yml
  title: ''
  type: Conventions
  url: conventions/river-financial-conventions.yml
- group: design
  href: https://artifacts.apis.io/river-financial/conformance/river-financial-conformance.yml
  title: ''
  type: Conformance
  url: conformance/river-financial-conformance.yml
- group: design
  href: https://artifacts.apis.io/river-financial/lifecycle/river-financial-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/river-financial-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/river-financial/security/river-financial-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/river-financial-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/river-financial/security/river-financial-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/river-financial-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/river-financial/llms/river-financial-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/river-financial-llms.txt
- group: commercial
  href: https://artifacts.apis.io/river-financial/terms/river-financial-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/river-financial-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/river-financial/privacy/river-financial-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/river-financial-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/river-financial/compliance/river-financial-compliance.yml
  title: ''
  type: Attestations
  url: compliance/river-financial-compliance.yml
- group: other
  href: https://artifacts.apis.io/river-financial/eligibility/river-financial-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/river-financial-eligibility.yml
created: '2026-07-17'
description: 'River Financial Inc. (river.com) is a regulated U.S.-based Bitcoin brokerage and bank for long-term investors, operating under NMLS ID #1906809. Customers can buy, sell, send, and receive bitcoin, get paid in bitcoin via direct deposit, and earn interest on cash balances paid in bitcoin. River holds 100% of customer bitcoin in full-reserve multisig cold storage, publishes monthly third-party Proof of Reserves attestations, and provides FDIC insurance on cash up to $250,000 through partner bank Lead Bank. River exposes a GraphQL data API at https://river.com/api secured by an OAuth 2.0 authorization-code + PKCE flow with OpenID Connect discovery (balances, transactions, identity, and payment network read scopes). Surfaced as a polychain portfolio company and enriched from River''s public well-known, OIDC, and security surfaces.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/river-financial.png
layout: provider
modified: '2026-07-21'
name: River Financial
nav: Providers
network: true
overview: 'River Financial is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Bitcoin Services, Cryptocurrency, Financial Services, and Banking.


  River Financial''s developer surface includes support, signup flow, authentication, and 21 more developer resources.'
random_paper: 10
scopes:
- name: River Financial Scopes
  scope_count: 6
  slug: river-financial-scopes
  summary_line: 6 scopes · authorizationCode
score:
  band: thin
  composite: 29.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.81
      facet: regulatory
      mean: 20.4
      score: 39.1
      weight: 0.15
    base: 26.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.07
  coverage:
    artifact_dirs: 17
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 73.2
    operational_transparency: 28.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 29.1
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 39.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/river-financial/river-financial-2026-09-02T153919.png
security:
- kind: authentication
  name: River Financial Authentication
  slug: river-financial-authentication
  summary_line: oauth2/openIdConnect · 2 schemes
- kind: domain-security
  name: River Financial Domain Security
  slug: river-financial-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: River Financial Vulnerability Disclosure
  slug: river-financial-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: river-financial
tags:
- Company
- Bitcoin Services
- Cryptocurrency
- Financial Services
- Banking
- OAuth
- Authentication
website: https://river.com
---
