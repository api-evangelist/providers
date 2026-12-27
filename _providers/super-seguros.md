---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
  score: 21.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://app.super.mx
  baseurl_source: declared
  description: The Quotes API from Super Seguros — 1 operation(s) for quotes.
  name: Super Seguros Quotes API
  slug: super-seguros-quotes-api
artifact_total: 6
collections:
- collection_type: open
  name: Super Seguros Quotes API
  slug: open-super-seguros-quotes-api
common:
- group: company
  title: ''
  type: Blog
  url: https://www.super.mx/blog/
- group: other
  href: https://artifacts.apis.io/super-seguros/capabilities/super-seguros-capability-edges.yml
  title: Super Seguros Business Capability Map
  type: CapabilityMap
  url: capabilities/super-seguros-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/super-seguros/security/super-seguros-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/super-seguros-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/super-seguros/authentication/super-seguros-authentication.yml
  title: ''
  type: Authentication
  url: authentication/super-seguros-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.super.mx/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.super.mx/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.super.mx/docs/getting-started
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.super.mx/docs/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://developers.super.mx/reference/bobbywebapiv2quotecontrollerindex
- group: agent
  href: https://artifacts.apis.io/super-seguros/llms/super-seguros-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/super-seguros-llms.txt
- group: agent
  href: https://artifacts.apis.io/super-seguros/mcp/super-seguros-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/super-seguros-mcp.yml
- group: other
  href: https://artifacts.apis.io/super-seguros/overlays/super-seguros-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/super-seguros-openapi-overlay.yaml
- group: design
  href: https://artifacts.apis.io/super-seguros/errors/super-seguros-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/super-seguros-problem-types.yml
- group: design
  href: https://artifacts.apis.io/super-seguros/conventions/super-seguros-conventions.yml
  title: ''
  type: Conventions
  url: conventions/super-seguros-conventions.yml
- group: design
  href: https://artifacts.apis.io/super-seguros/lifecycle/super-seguros-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/super-seguros-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/super-seguros/conformance/super-seguros-conformance.yml
  title: ''
  type: Conformance
  url: conformance/super-seguros-conformance.yml
- group: start
  href: https://artifacts.apis.io/super-seguros/sandbox/super-seguros-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/super-seguros-sandbox.yml
- group: design
  href: https://artifacts.apis.io/super-seguros/data-model/super-seguros-data-model.yml
  title: ''
  type: DataModel
  url: data-model/super-seguros-data-model.yml
- group: agent
  href: https://artifacts.apis.io/super-seguros/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
created: '2026-07-17'
description: Super Seguros (super.mx) is a Mexican insurtech that lets people quote, buy, and manage insurance entirely online. Its developer product, Super Studio, is a set of REST APIs partners use to generate insurance quotes and sell policies — covering life insurance (12-month term and 5-year plans with savings), home, renters, and landlord products. Quoting endpoints are broadly available and return prefilled purchase links to super.mx; purchase endpoints let approved partners sell insurance directly via API. Authentication is via an X-Api-Key header, with separate sandbox and production hosts. Super Seguros is backed by Anthemis.
image: https://www.super.mx/src/assets/super_midoconline_fav.ico
layout: provider
modified: '2026-10-06'
name: Super Seguros
nav: Providers
network: true
overview: 'Super Seguros publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Quotes API. Tagged areas include Company, Insurance, Insurtech, Life Insurance, and Quotes.


  The Super Seguros catalog on APIs.io includes 1 Spectral governance ruleset.


  Super Seguros'' developer surface includes engineering blog, authentication, documentation, getting-started guide, API reference, sandbox, and 13 more developer resources.'
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Super Seguros API Rules
  rule_count: 48
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 1
  slug: super-seguros-rules
score:
  band: thin
  composite: 32.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.96
      facet: regulatory
      mean: 16.6
      score: 10.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.54
  coverage:
    artifact_dirs: 22
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 59.3
    developer_ergonomics: 49.4
    discoverability: 73.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - mexico
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 32.5
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 10.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/super-seguros/super-seguros-2026-09-02T161203.png
security:
- kind: authentication
  name: Super Seguros Authentication
  slug: super-seguros-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Super Seguros Domain Security
  slug: super-seguros-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 1
skills:
- name: Get insurance quotes for a customer
  slug: super-seguros-get-insurance-quotes
  url: https://artifacts.apis.io/super-seguros/skills/super-seguros-get-insurance-quotes.md
slug: super-seguros
tags:
- Company
- Insurance
- Insurtech
- Life Insurance
- Quotes
- Mexico
- Financial Services
- Super Studio
website: https://www.super.mx/
---
