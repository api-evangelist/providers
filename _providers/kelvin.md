---
access_model:
  confidence: high
  label: Enterprise · Requires approval
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - https://app.go-kelvin.com/api/docs
  - https://www.go-kelvin.com/demo-produit
  - https://www.go-kelvin.com/creer-un-compte-kelvin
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
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 24.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://app.go-kelvin.com
  baseurl_source: declared
  description: Endpoints pour consulter les documents générés pour une simulation
  name: Kelvin Documents API
  slug: kelvin-documents-api
- baseURL: https://app.go-kelvin.com
  baseurl_source: declared
  description: Endpoints disponibles dans l'offre Qualification
  name: Kelvin Qualification API
  slug: kelvin-qualification-api
- baseURL: https://app.go-kelvin.com
  baseurl_source: declared
  description: Endpoints disponibles dans l'offre Simulateur
  name: Kelvin Simulateur API
  slug: kelvin-simulateur-api
- baseURL: https://app.go-kelvin.com
  baseurl_source: declared
  description: The Simulations API from Kelvin — 2 operation(s) for simulations.
  name: Kelvin Simulations API
  slug: kelvin-simulations-api
artifact_total: 16
collections:
- collection_type: open
  name: kelvin API
  slug: open-kelvin-api-v2
- collection_type: open
  name: kelvin API
  slug: open-kelvin-api
common:
- group: operate
  href: https://artifacts.apis.io/kelvin/rate-limits/kelvin-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/kelvin-rate-limits.yml
- group: other
  href: https://artifacts.apis.io/kelvin/overlays/kelvin-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/kelvin-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/kelvin/mcp/kelvin-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/kelvin-mcp.yml
- group: agent
  href: https://artifacts.apis.io/kelvin/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/kelvin/authentication/kelvin-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kelvin-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://go-kelvin.com
- group: company
  title: ''
  type: Blog
  url: https://go-kelvin.com/ressources
- group: start
  title: ''
  type: SignUp
  url: https://go-kelvin.com/creer-un-compte-kelvin
- group: start
  title: ''
  type: Login
  url: https://app.go-kelvin.com/users/sign_in
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://go-kelvin.com/gestion-des-donnees
- group: agent
  href: https://artifacts.apis.io/kelvin/llms/kelvin-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kelvin-llms.txt
- group: auth
  href: https://artifacts.apis.io/kelvin/security/kelvin-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kelvin-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://app.go-kelvin.com/api/docs
- group: docs
  title: ''
  type: Documentation
  url: https://app.go-kelvin.com/api/docs
- group: docs
  title: ''
  type: APIReference
  url: https://app.go-kelvin.com/api/docs
- group: operate
  title: ''
  type: Support
  url: https://go-kelvin.com/demande-de-contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://go-kelvin.com/conditions-de-vente
- group: commercial
  title: ''
  type: LegalNotice
  url: https://go-kelvin.com/mentions-legales
- group: design
  href: https://artifacts.apis.io/kelvin/components/kelvin-components.yml
  title: ''
  type: Components
  url: components/kelvin-components.yml
- group: commercial
  href: https://artifacts.apis.io/kelvin/plans/kelvin-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kelvin-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/kelvin/terms/kelvin-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/kelvin-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/kelvin/privacy/kelvin-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kelvin-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/kelvin/eligibility/kelvin-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/kelvin-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/kelvin/data-license/kelvin-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/kelvin-data-license.yml
created: '2026-07-17'
description: Kelvin (kelvin°) is a Paris-based startup, founded in 2023 and backed by Seedcamp, building an AI-powered commercial platform for the home energy-renovation industry in France. Its tools help RGE-certified artisans, renovation contractors, general contractors, CEE delegatees and trade platforms find and qualify renovation prospects, generate leads through embeddable address-based simulators, automatically compute energy-efficiency scenarios and government aids (MaPrimeRenov / CEE) with remaining customer cost, and assemble complete financing packages. The AI is trained by thermal engineers and architects and uses open data plus computer vision to assess buildings without a recent DPE. More than 4,000 artisans and sales reps use Kelvin to prospect, prepare appointments and quote work.
finops:
- has_sources: true
  method: derived
  name: Kelvin Finops
  primary_unit: ''
  service_category: ''
  slug: kelvin-finops
  template: true
image: https://cdn.prod.website-files.com/6655caeb6e3835fd7ee50dd6/67a1271dde24f8ccdf843524_Kelvin-Wordmark.svg
layout: provider
modified: '2026-08-14'
name: Kelvin
nav: Providers
network: true
overview: 'Kelvin publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Documents API, Qualification API, Simulateur API, and 1 more. Tagged areas include Company, Energy, Energy Efficiency, Home Renovation, and Construction.


  The Kelvin catalog on APIs.io includes 1 Spectral governance ruleset.


  Kelvin''s developer surface includes authentication, engineering blog, signup flow, documentation, API reference, support, and 18 more developer resources.'
plans:
- name: Kelvin Plans Pricing
  plan_count: 0
  slug: kelvin-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 0
  name: Kelvin Rate Limits
  slug: kelvin-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Kelvin API Rules
  rule_count: 61
  severity_counts:
    error: 56
    hint: 0
    info: 3
    warn: 2
  slug: kelvin-rules
scopes:
- name: Kelvin Scopes
  scope_count: 1
  slug: kelvin-scopes
  summary_line: 1 scope
score:
  band: developing
  composite: 43.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.49
      facet: regulatory
      mean: 13.2
      score: 23.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.9
  coverage:
    artifact_dirs: 36
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 58.0
    developer_ergonomics: 45.9
    discoverability: 73.2
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 43.9
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 23.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/kelvin/kelvin-2026-07-25T223602.png
security:
- kind: authentication
  name: Kelvin Authentication
  slug: kelvin-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Kelvin Domain Security
  slug: kelvin-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Generate a quote and the renovation paperwork
  slug: kelvin-generate-a-quote-and-documents
  url: https://artifacts.apis.io/kelvin/skills/kelvin-generate-a-quote-and-documents.md
- name: Run an energy-renovation simulation from an address
  slug: kelvin-run-an-energy-simulation
  url: https://artifacts.apis.io/kelvin/skills/kelvin-run-an-energy-simulation.md
- name: Find a dwelling's DPE and attach it to a simulation
  slug: kelvin-search-dpe-records
  url: https://artifacts.apis.io/kelvin/skills/kelvin-search-dpe-records.md
slug: kelvin
tags:
- Company
- Energy
- Energy Efficiency
- Home Renovation
- Construction
- Artificial Intelligence
- Lead Generation
- Sales Enablement
- France
- Sustainability
website: https://go-kelvin.com
---
