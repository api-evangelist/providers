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
  href: https://artifacts.apis.io/mesfraisnotaire-fr/llms/mesfraisnotaire-fr-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mesfraisnotaire-fr-llms.txt
- group: other
  href: https://artifacts.apis.io/mesfraisnotaire-fr/hosts/mesfraisnotaire-fr-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mesfraisnotaire-fr-hosts.yml
- group: other
  href: https://artifacts.apis.io/mesfraisnotaire-fr/vendors/mesfraisnotaire-fr-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mesfraisnotaire-fr-vendors.yml
- group: auth
  href: https://artifacts.apis.io/mesfraisnotaire-fr/security/mesfraisnotaire-fr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mesfraisnotaire-fr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.mesfraisnotaire.fr/
- group: docs
  title: ''
  type: Documentation
  url: https://www.mesfraisnotaire.fr/llms-full.txt
- group: docs
  title: ''
  type: APIReference
  url: https://www.mesfraisnotaire.fr/api
- group: start
  title: ''
  type: GettingStarted
  url: https://www.mesfraisnotaire.fr/calcul-frais-notaire
- group: company
  title: ''
  type: Blog
  url: https://www.mesfraisnotaire.fr/actualites
coverage:
  checked: '2026-11-18'
  detail: API reference page returns a JavaScript‑rendered HTML app with no machine‑readable spec.
  evidence:
  - status: 200
    url: https://www.mesfraisnotaire.fr/api
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-18'
description: Mes Frais de Notaire provides a free online calculator for French notary fees (frais de notaire) updated to the 2026 reforms. It offers real‑time JSON API and documentation, powered by EFFINOT, targeting French residents and professionals seeking transparent cost estimates for property transactions.
image: https://www.mesfraisnotaire.fr/opengraph-image?bd1a6c4bdb84e5b3
layout: provider
modified: '2026-11-18'
name: Mes Frais de Notaire
nav: Providers
network: true
overview: 'Mes Frais de Notaire is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Notary, Real Estate, France, and Calculator.


  Mes Frais de Notaire''s developer surface includes documentation, API reference, getting-started guide, engineering blog, and 5 more developer resources.'
random_paper: 33
score:
  band: minimal
  composite: 9.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.6
      facet: regulatory
      mean: 15.1
      score: 4.4
      weight: 0.15
    base: 10.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.08
  coverage:
    artifact_dirs: 9
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 46.4
    operational_transparency: 0.0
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
  previous_composite: 9.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mesfraisnotaire-fr/mesfraisnotaire-fr-2026-12-08T230837.png
security:
- kind: domain-security
  name: Mes Frais de Notaire Domain Security
  slug: mesfraisnotaire-fr-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: mesfraisnotaire-fr
tags:
- Notary
- Real Estate
- France
- Calculator
website: https://www.mesfraisnotaire.fr/
---
