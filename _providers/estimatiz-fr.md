---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 31.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Estimatiz Agentic Access
  operation_count: 2
  slug: estimatiz-fr-agentic-access
  summary_line: 2 operations
api_count: 1
apis:
- description: Open API providing address lookup and real‑estate valuation in France.
  name: Estimatiz API
  slug: estimatiz-api
- baseURL: https://www.estimatiz.fr
  baseurl_source: declared
  description: The Public API from Estimatiz — 2 operation(s) for public.
  name: Estimatiz Public API
  slug: estimatiz-fr-public-api
artifact_total: 7
common:
- group: other
  href: https://artifacts.apis.io/estimatiz-fr/capabilities/estimatiz-fr-capability-edges.yml
  title: Estimatiz Business Capability Map
  type: CapabilityMap
  url: capabilities/estimatiz-fr-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/estimatiz-fr/security/estimatiz-fr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/estimatiz-fr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://estimatiz.fr/
- group: docs
  title: ''
  type: Documentation
  url: https://www.estimatiz.fr/api-documentation
- group: docs
  title: ''
  type: APIReference
  url: https://www.estimatiz.fr/api/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://www.estimatiz.fr/estimation
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.estimatiz.fr/conditions-api
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.estimatiz.fr/confidentialite
- group: commercial
  title: ''
  type: Legal
  url: https://www.estimatiz.fr/mentions-legales
created: '2026-11-07'
description: Estimatiz provides a free online real‑estate valuation service in France, using official DVF transaction data from the French government. Users can obtain price‑per‑square‑meter estimates for apartments and houses, view recent sales, and access methodology and data sources. The platform offers an open API that returns JSON estimates without requiring an account or personal data, supporting integration into websites, apps, and AI assistants.
jsonld:
- class_count: 5
  name: Estimatiz Fr Context
  property_count: 24
  slug: estimatiz-fr-context
layout: provider
modified: '2026-11-07'
name: Estimatiz
nav: Providers
network: true
overview: 'Estimatiz publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Public API, and 1 more. Tagged areas include Real Estate, Valuation, France, and Open Data.


  The Estimatiz catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Estimatiz''s developer surface includes documentation, API reference, getting-started guide, legal docs, and 5 more developer resources.'
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Estimatiz API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: estimatiz-fr-rules
score:
  band: thin
  composite: 32.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 13.3
      score: 14.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.77
  coverage:
    artifact_dirs: 21
    catalog_earned: 45.5
    catalog_earned_first_party: 0.0
    catalog_gap: 69.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 60.1
    developer_ergonomics: 27.9
    discoverability: 71.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 32.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/estimatiz-fr/estimatiz-fr-2026-12-08T204252.png
security:
- kind: domain-security
  name: Estimatiz Domain Security
  slug: estimatiz-fr-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: estimate-property
  slug: estimatiz-fr-estimate-property
  url: https://artifacts.apis.io/estimatiz-fr/skills/estimatiz-fr-estimate-property.md
slug: estimatiz-fr
tags:
- Real Estate
- Valuation
- France
- Open Data
website: https://estimatiz.fr/
---
