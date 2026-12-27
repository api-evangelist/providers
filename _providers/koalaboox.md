---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
    error_semantics: documented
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
  score: 6.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST API for the Koalaboox / Cegid Click & Finance invoicing and invoice-financing platform. Resource-oriented URLs, JSON-encoded requests and responses, standard HTTP status codes, and OAuth 2.0 auth
  name: Cegid Click & Finance API
  slug: cegid-click-finance-api
artifact_total: 5
common:
- group: company
  title: ''
  type: Blog
  url: https://www.cegid.com/fr/insights/
- group: auth
  href: https://artifacts.apis.io/koalaboox/security/koalaboox-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/koalaboox-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://vdp.cegid.com/p/Policy
- group: auth
  href: https://artifacts.apis.io/koalaboox/security/koalaboox-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/koalaboox-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/koalaboox/well-known/koalaboox-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/koalaboox-security.txt
- group: agent
  href: https://artifacts.apis.io/koalaboox/well-known/koalaboox-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/koalaboox-well-known.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.cegid.be/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.cegid.be/
- group: company
  title: ''
  type: Website
  url: https://www.cegid.com/be/fr/produits/cegid-invoice-financing/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/koalaboox
- group: commercial
  title: ''
  type: Pricing
  url: https://www.invoice-financing.cegid.com/v3/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.invoice-financing.cegid.com/v3/pricing
- group: start
  title: ''
  type: Login
  url: https://www.invoice-financing.cegid.com/v3/login
- group: operate
  title: ''
  type: Support
  url: https://www.cegid.com/fr/assistance-clients/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cegid.com/fr/mentions-legales/
- group: commercial
  href: https://artifacts.apis.io/koalaboox/plans/koalaboox-plans.yml
  title: ''
  type: Plans
  url: plans/koalaboox-plans.yml
- group: auth
  href: https://artifacts.apis.io/koalaboox/authentication/koalaboox-authentication.yml
  title: ''
  type: Authentication
  url: authentication/koalaboox-authentication.yml
- group: design
  href: https://artifacts.apis.io/koalaboox/conventions/koalaboox-conventions.yml
  title: ''
  type: Conventions
  url: conventions/koalaboox-conventions.yml
- group: design
  href: https://artifacts.apis.io/koalaboox/errors/koalaboox-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/koalaboox-problem-types.yml
- group: design
  href: https://artifacts.apis.io/koalaboox/conformance/koalaboox-conformance.yml
  title: ''
  type: Conformance
  url: conformance/koalaboox-conformance.yml
- group: design
  href: https://artifacts.apis.io/koalaboox/lifecycle/koalaboox-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/koalaboox-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/koalaboox/data-model/koalaboox-data-model.yml
  title: ''
  type: DataModel
  url: data-model/koalaboox-data-model.yml
- group: build
  href: https://artifacts.apis.io/koalaboox/packages/koalaboox-packages.yml
  title: ''
  type: Packages
  url: packages/koalaboox-packages.yml
- group: agent
  href: https://artifacts.apis.io/koalaboox/mcp/koalaboox-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/koalaboox-mcp.yml
- group: agent
  href: https://artifacts.apis.io/koalaboox/llms/koalaboox-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/koalaboox-llms.txt
created: '2026-07-17'
description: Koalaboox is a Belgian cloud invoicing and cash-flow platform for small businesses, self-employed professionals and their accountants, now operating as Cegid Invoice & Financing — API brand Cegid Click & Finance — following its acquisition by Cegid. The platform covers sales invoicing, quotes, purchase-invoice management, recurring invoices, dynamic dashboards, bank-account connections and Peppol-based electronic invoicing for the Belgian 2026 e-invoicing mandate, sold in Belgium and Spain. Alongside the SaaS it offers invoice financing — cash advances against outstanding invoices — underwritten by Cegid Fin Belgium. Koalaboox exposes a public REST API at connect.koalaboox.com secured with OAuth 2.0 authorization-code grants, documented on a Stoplight developer portal, with a first-party Laravel reference architecture published on GitHub.
image: https://raw.githubusercontent.com/koalaboox/static/main/CEGID_Logo_Bleu.png
layout: provider
modified: '2026-10-06'
name: Koalaboox
nav: Providers
network: true
overview: 'Koalaboox is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Invoicing, E-Invoicing, Peppol, and Accounting.


  Koalaboox''s developer surface includes engineering blog, documentation, pricing, signup flow, support, authentication, and 19 more developer resources.'
plans:
- name: Koalaboox Plans
  plan_count: 4
  slug: koalaboox-plans
random_paper: 0
score:
  band: thin
  composite: 31.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.82
      facet: regulatory
      mean: 15.1
      score: 27.2
      weight: 0.15
    base: 29.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.26
  coverage:
    artifact_dirs: 16
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 73.2
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - belgium
    - spain
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - benelux
    - europe
    - france-iberia
  previous_composite: 31.3
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/koalaboox/koalaboox-2026-07-25T224027.png
security:
- kind: authentication
  name: Koalaboox Authentication
  slug: koalaboox-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Koalaboox Domain Security
  slug: koalaboox-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Koalaboox Vulnerability Disclosure
  slug: koalaboox-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: koalaboox
tags:
- Company
- Invoicing
- E-Invoicing
- Peppol
- Accounting
- Invoice Financing
- Working Capital
- Small Business
- Fintech
- Belgium
- Spain
- OAuth
- Authentication
website: https://www.cegid.com/be/fr/produits/cegid-invoice-financing/
---
