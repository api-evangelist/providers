---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/suplias/plans/suplias-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/suplias-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/suplias/authentication/suplias-authentication.yml
  title: ''
  type: Authentication
  url: authentication/suplias-authentication.yml
- group: other
  href: https://artifacts.apis.io/suplias/hosts/suplias-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/suplias-hosts.yml
- group: build
  href: https://artifacts.apis.io/suplias/integrations/suplias-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/suplias-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/suplias/vendors/suplias-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/suplias-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://suplias.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://360credit.here/developers
- group: commercial
  title: ''
  type: Pricing
  url: https://360credit.here/pricing
- group: start
  title: ''
  type: Login
  url: https://dash.360credit.here/
- group: start
  title: ''
  type: SignUp
  url: https://obtainly.com/signup
- group: operate
  title: ''
  type: Support
  url: https://obtainly.com/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://obtainly.com/privacy-policy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://obtainly.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/suplias
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/obtainly/
- group: auth
  href: https://artifacts.apis.io/suplias/security/suplias-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/suplias-domain-security.yml
created: '2026-12-23'
description: Suplias (Suplias Technologies Ltd, Lagos, Nigeria) builds infrastructure, software and financial tools for commerce across Africa. It operates Obtainly, a B2B ordering and payments app for distributors and retailers, and 360credit, a credit operating system covering identity verification, underwriting and decisioning, portfolio management and recovery support for lenders in Nigeria, Ghana, Kenya and Egypt. 360credit publishes a developer page describing verification, decision and event integrations with bearer secret keys and separate test and production environments, but no public API reference, base URL or machine-readable contract; integrations are arranged through sales.
image: https://suplias.com/images/suplias/suplias-wordmark-logo.png
layout: provider
modified: '2026-12-24'
name: Suplias
nav: Providers
network: true
overview: 'Suplias is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Africa, Nigeria, Fintech, and B2B Commerce.


  Suplias'' developer surface includes authentication, pricing, signup flow, support, and 12 more developer resources.'
plans:
- name: Suplias Plans Pricing
  plan_count: 3
  slug: suplias-plans-pricing
random_paper: 9
score:
  band: emerging
  composite: 20.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.84
      facet: regulatory
      mean: 19.5
      score: 13.9
      weight: 0.15
    base: 21.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.36
  coverage:
    artifact_dirs: 8
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 48.2
    operational_transparency: 4.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 13.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Suplias Authentication
  slug: suplias-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Suplias Domain Security
  slug: suplias-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: suplias
tags:
- Company
- Africa
- Nigeria
- Fintech
- B2B Commerce
- Credit
- Lending
- Payments
- Supply Chain
website: https://suplias.com/
---
