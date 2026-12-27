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
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: ThetaRay publishes an API developer portal at api.thetaray.com, hosted on Redocly Cloud. The portal root redirects to /openapi and then to an OIDC login at auth.cloud.redocly.com, so the API reference
  name: ThetaRay Developer Portal API Surface
  slug: thetaray-developer-portal-api-surface
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/thetaray/security/thetaray-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/thetaray-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://thetaray.com/
- group: company
  title: ''
  type: Blog
  url: https://thetaray.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://thetaray.com/feed/
- group: operate
  title: ''
  type: Support
  url: https://thetaray.com/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://thetaray.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://thetaray.com/privacy-policy/
- group: company
  title: ''
  type: Partners
  url: https://thetaray.com/partners/
- group: design
  title: ''
  type: Vocabulary
  url: https://thetaray.com/glossary-of-terms/
- group: other
  title: ''
  type: SecondaryMarket
  url: https://www.hiive.com/securities/thetaray-stock
- group: agent
  href: https://artifacts.apis.io/thetaray/llms/thetaray-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/thetaray-llms.txt
- group: design
  href: https://artifacts.apis.io/thetaray/conformance/thetaray-conformance.yml
  title: ''
  type: Conformance
  url: conformance/thetaray-conformance.yml
- group: agent
  href: https://artifacts.apis.io/thetaray/well-known/thetaray-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/thetaray-well-known.yml
- group: commercial
  href: https://artifacts.apis.io/thetaray/terms/thetaray-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/thetaray-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/thetaray/privacy/thetaray-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/thetaray-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/thetaray/eligibility/thetaray-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/thetaray-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/thetaray/data-license/thetaray-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/thetaray-data-license.yml
coverage:
  checked: '2026-08-05'
  detail: ThetaRay's API developer portal at api.thetaray.com is a Redocly Cloud site whose every route — including /openapi and /_spec/* — 302s to an OIDC login at auth.cloud.redocly.com, and the separate docs.thetaray.com host 302s to a Microsoft Entra SAML sign-in, so the OpenAPI that portal exists to serve is readable only by existing ThetaRay customers.
  evidence:
  - status: 302
    url: https://api.thetaray.com/openapi
  - status: 401
    url: https://api.thetaray.com/_spec/openapi.yaml
  - status: 302
    url: http://docs.thetaray.com/
  - status: 401
    url: https://api.thetaray.com/mcp
  - status: 404
    url: https://api.thetaray.com/openapi.json
  - status: 200
    url: https://api.thetaray.com/.well-known/oauth-authorization-server
  reason: customer-only-docs
  state: gated
created: '2026-08-05'
description: ThetaRay is an Israeli/US financial-crime-compliance software company that applies its patented "Cognitive AI" anomaly-detection technology to anti-money-laundering (AML) transaction monitoring, sanctions and customer screening, PEP screening, and customer risk assessment for banks, fintechs and payment service providers. Its cloud-native SaaS platform ingests SWIFT and domestic payment traffic, KYC/customer data and risk indicators to surface suspected money laundering, terrorist financing and sanctions-evasion typologies in cross-border and domestic payments, with an agentic AI investigation product ("RAY") that automates and explains alert triage inside a single case manager. ThetaRay markets an API-based architecture for integrating monitoring and screening into existing workflows, and publishes a developer portal at api.thetaray.com — but that portal, the documentation host docs.thetaray.com, and every specification behind them sit behind customer SSO, so no machine-readable
  contract is publicly retrievable. Offices in New York, London, Madrid, Tel Aviv and Dubai; also distributed through the Microsoft commercial marketplace.
image: https://thetaray.com/wp-content/themes/thetaray/images/logo.svg
layout: provider
mcp_servers:
- description: Remote MCP server at api.thetaray.com over HTTP.
  name: ThetaRay MCP Server
  slug: thetaray
modified: '2026-08-05'
name: ThetaRay
nav: Providers
network: true
overview: 'ThetaRay is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include AML, Financial Crime, Transaction Monitoring, Sanctions Screening, and KYC.


  ThetaRay''s developer surface includes engineering blog, support, and 15 more developer resources.'
random_paper: 26
scopes:
- name: ThetaRay Scopes
  scope_count: 4
  slug: thetaray-scopes
  summary_line: 4 scopes · authorizationCode/clientCredentials
score:
  band: emerging
  composite: 23.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 20.4
      score: 21.4
      weight: 0.15
    base: 22.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.01
  coverage:
    artifact_dirs: 16
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 31.8
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 23.0
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 21.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/thetaray/thetaray-2026-09-02T163525.png
security:
- kind: authentication
  name: ThetaRay Authentication
  slug: thetaray-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: ThetaRay Domain Security
  slug: thetaray-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: thetaray
tags:
- AML
- Financial Crime
- Transaction Monitoring
- Sanctions Screening
- KYC
- RegTech
- Risk Assessment
- Artificial Intelligence
- Banking
- Fintech
- Payments
- Compliance
- MCP
website: https://thetaray.com/
---
