---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Jour Tempo Agentic Access
  operation_count: 18
  slug: jourtempo-agentic-access
  summary_line: 18 operations
api_count: 1
apis:
- baseURL: https://jourtempo.fr/api/v1
  baseurl_source: declared
  description: Static JSON and CSV files giving the EDF Tempo tariff colour, EJP day and RTE peak-day (PP) signal for today and tomorrow, plus Tempo history and statistics, meter data and generation datasets; no key
  name: Tempo Colour API
  slug: tempo-colour-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/jourtempo/plans/jourtempo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/jourtempo-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/jourtempo/conventions/jourtempo-conventions.yml
  title: ''
  type: Conventions
  url: conventions/jourtempo-conventions.yml
- group: operate
  href: https://artifacts.apis.io/jourtempo/lifecycle/jourtempo-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/jourtempo-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/jourtempo/lifecycle/jourtempo-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/jourtempo-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/jourtempo/agentic-access/jourtempo-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/jourtempo-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/jourtempo/rules/jourtempo-rules.yml
  title: ''
  type: Spectral
  url: rules/jourtempo-rules.yml
- group: design
  href: https://artifacts.apis.io/jourtempo/conformance/jourtempo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/jourtempo-conformance.yml
- group: agent
  href: https://artifacts.apis.io/jourtempo/llms/jourtempo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jourtempo-llms.txt
- group: other
  href: https://artifacts.apis.io/jourtempo/hosts/jourtempo-hosts.yml
  title: ''
  type: Hosts
  url: hosts/jourtempo-hosts.yml
- group: other
  href: https://artifacts.apis.io/jourtempo/vendors/jourtempo-vendors.yml
  title: ''
  type: Vendors
  url: vendors/jourtempo-vendors.yml
- group: build
  href: https://artifacts.apis.io/jourtempo/packages/jourtempo-packages.yml
  title: ''
  type: SDKs
  url: packages/jourtempo-packages.yml
- group: build
  href: https://artifacts.apis.io/jourtempo/packages/jourtempo-packages.yml
  title: ''
  type: Packages
  url: packages/jourtempo-packages.yml
- group: auth
  href: https://artifacts.apis.io/jourtempo/security/jourtempo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jourtempo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://jourtempo.fr/
- group: docs
  title: ''
  type: Documentation
  url: https://jourtempo.fr/api/#english
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://jourtempo.fr/confidentialite/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://jourtempo.fr/mentions-legales/
created: '2026-11-24'
description: Jour Tempo provides a free public API delivering the daily and tomorrow Tempo electricity tariff colour in France, sourced from RTE official data. The service offers JSON and CSV endpoints for current, next‑day and historical colour data without requiring an API key or account, supporting home‑automation integrations and energy‑consumption analysis.
image: https://jourtempo.fr/assets/partage.png
layout: provider
modified: '2026-12-03'
name: Jour Tempo
nav: Providers
network: true
overview: 'Jour Tempo publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Tempo Colour API. Tagged areas include Company, Energy, France, Electricity, and Open Data.


  The Jour Tempo catalog on APIs.io includes 1 Spectral governance ruleset.


  Jour Tempo''s developer surface includes documentation and 16 more developer resources.'
plans:
- name: Jour Tempo Plans Pricing
  plan_count: 1
  slug: jourtempo-plans-pricing
random_paper: 37
rules:
- authorship: generated
  effective_rule_count: 71
  extends:
  - spectral:oas
  name: Jour Tempo API Rules
  rule_count: 30
  severity_counts:
    error: 28
    hint: 0
    info: 1
    warn: 1
  slug: jourtempo-rules
score:
  band: thin
  composite: 30.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.11
      facet: regulatory
      mean: 13.2
      score: 13.9
      weight: 0.15
    base: 29.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.09
  coverage:
    artifact_dirs: 18
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 38.0
    developer_ergonomics: 16.3
    discoverability: 73.2
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 13.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/jourtempo/jourtempo-2026-12-08T222017.png
security:
- kind: domain-security
  name: Jour Tempo Domain Security
  slug: jourtempo-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: jourtempo
tags:
- Company
- Energy
- France
- Electricity
- Open Data
website: https://jourtempo.fr/
---
