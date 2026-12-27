---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - security
  - sandbox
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
  score: 22.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: The Solaris REST API for embedded banking, cards, payments (SEPA), KYC/KYB identity, and lending. OAuth2 client-credentials auth; HMAC-signed webhooks.
  name: Solaris Embedded Finance API
  slug: solaris-embedded-finance-api
- description: 'solarisBank AG API as documented publicly: 48 operations. Contract generated from the documentation by API Evangelist (2026-10-21); not the provider''s own document.'
  name: solarisBank AG API
  slug: solarisbank-api
artifact_total: 6
asyncapis:
- description: ''
  name: Solaris Webhooks
  slug: solaris-webhooks
common:
- group: company
  title: ''
  type: Blog
  url: https://www.solarisgroup.com/blog/
- group: auth
  href: https://artifacts.apis.io/solaris/security/solaris-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/solaris-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.solarisgroup.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.solarisgroup.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.solarisgroup.com/guides
- group: docs
  title: ''
  type: APIReference
  url: https://docs.solarisgroup.com/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.solarisgroup.com/guides/get-started
- group: operate
  title: ''
  type: Support
  url: https://docs.solarisgroup.com/help
- group: operate
  title: ''
  type: StatusPage
  url: https://status.solarisgroup.com/
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.solarisgroup.com/api-reference/breaking-changes
- group: auth
  title: ''
  type: Compliance
  url: https://www.solarisgroup.com/en/license/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.solarisgroup.com/en/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/solarisBank
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.solarisgroup.com/release-notes
- group: operate
  href: https://artifacts.apis.io/solaris/changelog/solaris-changelog.yml
  title: Solaris changelog artifact
  type: ChangeLog
  url: changelog/solaris-changelog.yml
- group: auth
  href: https://artifacts.apis.io/solaris/authentication/solaris-authentication.yml
  title: ''
  type: Authentication
  url: authentication/solaris-authentication.yml
- group: auth
  href: https://artifacts.apis.io/solaris/scopes/solaris-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/solaris-scopes.yml
- group: design
  href: https://artifacts.apis.io/solaris/conventions/solaris-conventions.yml
  title: ''
  type: Conventions
  url: conventions/solaris-conventions.yml
- group: design
  href: https://artifacts.apis.io/solaris/errors/solaris-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/solaris-error-codes.yml
- group: design
  href: https://artifacts.apis.io/solaris/lifecycle/solaris-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/solaris-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/solaris/conformance/solaris-conformance.yml
  title: ''
  type: Conformance
  url: conformance/solaris-conformance.yml
- group: design
  href: https://artifacts.apis.io/solaris/asyncapi/solaris-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/solaris-webhooks.yml
- group: start
  href: https://artifacts.apis.io/solaris/sandbox/solaris-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/solaris-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/solaris/mcp/solaris-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/solaris-mcp.yml
- group: agent
  href: https://artifacts.apis.io/solaris/well-known/solaris-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/solaris-well-known.yml
- group: agent
  href: https://artifacts.apis.io/solaris/llms/solaris-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/solaris-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.solarisgroup.com/en/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.solarisgroup.com/en/developers/
- group: other
  href: https://artifacts.apis.io/solaris/privacy/solaris-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/solaris-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/solaris/deprecation/solaris-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/solaris-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/solaris/compliance/solaris-compliance.yml
  title: ''
  type: Attestations
  url: compliance/solaris-compliance.yml
created: '2026-07-17'
description: 'Solaris SE is a Berlin-based embedded-finance / Banking-as-a-Service platform operating on a full German CRR commercial banking license. Its REST API lets partners embed regulated banking into their own products: digital banking with local German IBANs and SEPA credit transfers, direct debit and instant payments; debit and credit cards with 3D Secure, tokenization and spending controls; KYC/KYB identity verification (Bankident, VideoIdent, AutoIdent, Fourthline); and lending products including overdrafts, Splitpay and consumer and business loans. The API uses OAuth2 client-credentials bearer tokens, HMAC-SHA256-signed webhooks for ~80 real-time events, page-number pagination, and a structured Money object, and is certified under ISO/IEC 27001, PCI DSS 4.0, DORA and GDPR.'
image: https://docs.solarisgroup.com/static/solaris-signet-e6f33da6ebaffa690232d6cc1f63ee39.svg
layout: provider
modified: '2026-10-06'
name: Solaris
nav: Providers
network: true
overview: 'Solaris is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Banking, Banking as a Service, and Embedded Finance.


  The Solaris catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Solaris'' developer surface includes engineering blog, documentation, API reference, getting-started guide, support, changelog, authentication, and 24 more developer resources.'
random_paper: 5
scopes:
- name: Solaris Scopes
  scope_count: 1
  slug: solaris-scopes
  summary_line: 1 scope · clientCredentials
score:
  band: developing
  composite: 46.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.97
      facet: regulatory
      mean: 19.5
      score: 39.3
      weight: 0.15
    base: 43.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.28
  coverage:
    artifact_dirs: 23
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 62.8
    discoverability: 73.2
    operational_transparency: 52.4
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 46.3
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: dora
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: EU
      standard: psd2-sca
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 39.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/solaris/solaris-2026-08-17T081954.png
security:
- kind: authentication
  name: Solaris Authentication
  slug: solaris-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Solaris Domain Security
  slug: solaris-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: solaris
tags:
- Company
- Fintech
- Banking
- Banking as a Service
- Embedded Finance
- Payments
- SEPA
- Cards
- KYC
- Lending
- Compliance
- OAuth
- Webhook
- Germany
- Finance
- Europe
- Authentication
website: https://www.solarisgroup.com/
---
