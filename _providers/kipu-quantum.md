---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - scopes
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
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
  score: 11.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST API and Python SDK for the Kipu Quantum Hub — submit quantum-classical workflows, run pre-built quantum services against 20+ backends, and manage jobs. Authenticated with API keys and OAuth2/OIDC
  name: Kipu Quantum Hub API
  slug: kipu-quantum-hub-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/kipu-quantum/plans/kipu-quantum-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kipu-quantum-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/kipu-quantum/security/kipu-quantum-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kipu-quantum-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kipu-quantum.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://hub.kipu-quantum.com
- group: docs
  title: ''
  type: Documentation
  url: https://kipu-quantum.com/platform
- group: commercial
  title: ''
  type: Pricing
  url: https://kipu-quantum.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://login.hub.kipu-quantum.com/realms/planqk/protocol/openid-connect/registrations
- group: start
  title: ''
  type: Login
  url: https://login.hub.kipu-quantum.com/realms/planqk/protocol/openid-connect/auth
- group: company
  title: ''
  type: Blog
  url: https://kipu-quantum.com/blog
- group: build
  href: https://artifacts.apis.io/kipu-quantum/packages/kipu-quantum-packages.yml
  title: ''
  type: SDKs
  url: packages/kipu-quantum-packages.yml
- group: build
  href: https://artifacts.apis.io/kipu-quantum/packages/kipu-quantum-packages.yml
  title: ''
  type: Packages
  url: packages/kipu-quantum-packages.yml
- group: auth
  href: https://artifacts.apis.io/kipu-quantum/authentication/kipu-quantum-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kipu-quantum-authentication.yml
- group: auth
  href: https://artifacts.apis.io/kipu-quantum/scopes/kipu-quantum-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/kipu-quantum-scopes.yml
- group: other
  href: https://artifacts.apis.io/kipu-quantum/well-known/kipu-quantum-openid-configuration.json
  title: ''
  type: OpenIDConnect
  url: well-known/kipu-quantum-openid-configuration.json
- group: agent
  href: https://artifacts.apis.io/kipu-quantum/well-known/kipu-quantum-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kipu-quantum-well-known.yml
- group: design
  href: https://artifacts.apis.io/kipu-quantum/conformance/kipu-quantum-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kipu-quantum-conformance.yml
- group: agent
  href: https://artifacts.apis.io/kipu-quantum/llms/kipu-quantum-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kipu-quantum-llms.txt
created: '2026-07-17'
description: 'Kipu Quantum GmbH is a Berlin-based deep-tech company building application-specific, hardware-efficient quantum algorithms and delivering them as a managed cloud platform. Its flagship product, the Kipu Quantum Hub (hub.kipu-quantum.com), is an end-to-end platform for industrial quantum computing: it provides unified access to 20+ quantum backends (IBM Quantum, IonQ, IQM, QuEra, Rigetti, Pasqal, Azure Quantum), a visual workflow designer for quantum-classical pipelines, an AI "matchmaker" (Tinkuq) that translates a business problem into a solver configuration, and a Quantum Service Store of pre-built solvers (Miray, Rimay, Iskay, HUK) targeting optimization, portfolio mix, network routing, and classification. Developers automate runs and integrate via a Python SDK, REST API, and CLI, authenticating with API keys and OAuth2/OIDC (Keycloak, PlanQK realm). Founded and led by Prof. Dr. Enrique Solano and Dr. Tobias Grab. Backed by HV Capital and surfaced into the API Evangelist
  network via VC-portfolio enrichment.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/kipu-quantum.png
layout: provider
modified: '2026-07-19'
name: Kipu Quantum
nav: Providers
network: true
overview: 'Kipu Quantum is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Deep Tech, Quantum Computing, Quantum, and Artificial Intelligence.


  Kipu Quantum''s developer surface includes documentation, pricing, signup flow, engineering blog, authentication, and 12 more developer resources.'
plans:
- name: Kipu Quantum Plans Pricing
  plan_count: 5
  slug: kipu-quantum-plans-pricing
random_paper: 25
scopes:
- name: Kipu Quantum Scopes
  scope_count: 12
  slug: kipu-quantum-scopes
  summary_line: 12 scopes · authorizationCode/clientCredentials
score:
  band: emerging
  composite: 22.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.91
      facet: regulatory
      mean: 15.1
      score: 21.2
      weight: 0.15
    base: 21.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.7
  coverage:
    artifact_dirs: 12
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 39.4
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 73.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 22.7
  provenance:
    conformance: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kipu-quantum/kipu-quantum-2026-07-25T223849.png
security:
- kind: authentication
  name: Kipu Quantum Authentication
  slug: kipu-quantum-authentication
  summary_line: apiKey/oauth2/openIdConnect · 2 schemes
- kind: domain-security
  name: Kipu Quantum Domain Security
  slug: kipu-quantum-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: kipu-quantum
tags:
- Company
- Deep Tech
- Quantum Computing
- Quantum
- Artificial Intelligence
- Optimization
- Developer Platform
- SDK
- REST API
- Germany
website: https://kipu-quantum.com
---
