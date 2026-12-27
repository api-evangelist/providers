---
access_model:
  confidence: low
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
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
    auth_clarity: false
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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/cenaodhad-cz/llms/cenaodhad-cz-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cenaodhad-cz-llms.txt
- group: other
  href: https://artifacts.apis.io/cenaodhad-cz/hosts/cenaodhad-cz-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cenaodhad-cz-hosts.yml
- group: other
  href: https://artifacts.apis.io/cenaodhad-cz/vendors/cenaodhad-cz-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cenaodhad-cz-vendors.yml
- group: auth
  href: https://artifacts.apis.io/cenaodhad-cz/security/cenaodhad-cz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cenaodhad-cz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cenaodhad.cz/
- group: commercial
  href: https://artifacts.apis.io/cenaodhad-cz/terms/cenaodhad-cz-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cenaodhad-cz-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cenaodhad-cz/privacy/cenaodhad-cz-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cenaodhad-cz-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cenaodhad-cz/eligibility/cenaodhad-cz-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cenaodhad-cz-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cenaodhad-cz/ai-preferences/cenaodhad-cz-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cenaodhad-cz-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cenaodhad-cz/data-license/cenaodhad-cz-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cenaodhad-cz-data-license.yml
coverage:
  checked: '2026-11-04'
  detail: No public API documentation or machine-readable contract is available; only a web calculator is offered.
  evidence:
  - status: 404
    url: https://cenaodhad.cz/api
  reason: no-developer-program
  state: none
created: '2026-11-04'
description: 'Reality Style s.r.o. provides a free online calculator for estimating apartment, house, and land prices in Prague using cadastral sales data, offering optional broker appraisal and price verification without registration or contact. The tool serves three scenarios: quick price range from cadastral records, market assessment with broker input, and buyer price verification against listings. It operates in Czech, targeting real estate buyers and sellers in Prague.'
image: https://cenaodhad.cz/og-cenaodhad.png
layout: provider
modified: '2026-11-04'
name: Reality Style s.r.o.
nav: Providers
network: true
overview: Reality Style s.r.o. is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Real Estate, Czech Republic, Calculator, and Prague.
random_paper: 25
score:
  band: minimal
  composite: 5.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 7.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.85
  coverage:
    artifact_dirs: 12
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 46.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - czech-republic
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 5.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Reality Style s.r.o. Domain Security
  slug: cenaodhad-cz-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: cenaodhad-cz
tags:
- Real Estate
- Czech Republic
- Calculator
- Prague
website: https://cenaodhad.cz/
---
