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
  href: https://artifacts.apis.io/cea/llms/cea-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cea-llms.txt
- group: other
  href: https://artifacts.apis.io/cea/hosts/cea-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cea-hosts.yml
- group: auth
  href: https://artifacts.apis.io/cea/security/cea-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cea-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cea.fr/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cea.fr/Pages/PAGES-SPECIALES/Mentions-legales.aspx
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cea.fr/Pages/protection-donnees-personnelles.aspx
coverage:
  checked: '2026-11-24'
  detail: cea.fr is an institutional research site; /llms.txt 404s, /openapi.json returns an HTML soft-404, api.cea.fr does not resolve, and preflight found no contract on 14 cea.fr hosts.
  evidence:
  - status: 200
    url: https://www.cea.fr/
  - status: 404
    url: https://www.cea.fr/llms.txt
  - status: 200
    url: https://www.cea.fr/openapi.json
  reason: no-developer-program
  state: none
created: '2026-11-24'
description: CEA, the Commissariat a l'energie atomique et aux energies alternatives, is the French public research organisation working on low-carbon energy (nuclear and renewables), defence and security, information and health technologies, and fundamental research, with sites such as Saclay, Cadarache and Grenoble. Its website publishes institutional, scientific and press content; no public developer program, API reference or machine-readable contract was found on its hosts.
layout: provider
modified: '2026-11-24'
name: CEA (French Alternative Energies and Atomic Energy Commission)
nav: Providers
network: true
overview: CEA (French Alternative Energies and Atomic Energy Commission) is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Research, Energy, Nuclear, and Government.
random_paper: 17
score:
  band: minimal
  composite: 7.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 13.2
      score: 8.1
      weight: 0.15
    base: 8.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.82
  coverage:
    artifact_dirs: 6
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 51.8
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
  previous_composite: 7.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: CEA (French Alternative Energies and Atomic Energy Commission) Domain Security
  slug: cea-domain-security
  summary_line: TLSv1.2 · DMARC
slug: cea
tags:
- Company
- Research
- Energy
- Nuclear
- Government
- France
website: https://cea.fr/
---
