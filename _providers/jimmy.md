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
- group: auth
  href: https://artifacts.apis.io/jimmy/security/jimmy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jimmy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.jimmy-energy.eu/
- group: agent
  href: https://artifacts.apis.io/jimmy/llms/jimmy-llms.txt
  title: Generated llms.txt for Jimmy
  type: LLMsTxt
  url: llms/jimmy-llms.txt
- group: build
  title: Jimmy-Energy on GitHub (two forks of third-party Python utilities; no first-party code)
  type: GitHubOrganization
  url: https://github.com/Jimmy-Energy
- group: company
  title: Actualités (company news)
  type: Blog
  url: https://www.jimmy-energy.eu/actualites
- group: commercial
  title: Données personnelles (GDPR) notice, published inside the mentions légales page
  type: PrivacyPolicy
  url: https://www.jimmy-energy.eu/mentions-legales
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/jimmy-energy/
- group: other
  title: ''
  type: X
  url: https://twitter.com/Jimmy_Energy_
- group: other
  href: https://artifacts.apis.io/jimmy/privacy/jimmy-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/jimmy-privacy-policy.yml
coverage:
  checked: '2026-08-17'
  detail: Jimmy manufactures and operates nuclear high-temperature thermal generators and sells industrial heat on 20-year contracts, so there is nothing to expose as an API — api., docs. and developer.jimmy-energy.eu do not resolve in DNS and the Webflow marketing site 404s on every spec and /.well-known/ path probed.
  evidence:
  - status: 200
    url: https://www.jimmy-energy.eu/
  - status: 404
    url: https://www.jimmy-energy.eu/openapi.json
  - status: 404
    url: https://www.jimmy-energy.eu/.well-known/agent-card.json
  - status: 404
    url: https://www.jimmy-energy.eu/llms.txt
  reason: not-a-software-company
  state: none
created: '2026-08-17'
description: 'Jimmy (Jimmy Energy SAS) is a French nuclear-technology company, founded in 2020 as a spin-off from the CEA, that designs, builds and operates small modular high-temperature reactors it calls thermal generators — helium-cooled HTR units the company describes as bus-sized — to deliver carbon-free process heat directly to industrial sites under secured 20-year supply-and-price contracts. Jimmy is headquartered in Paris with an industrial platform at Le Creusot in Burgundy, targets food, paper, sugar and chemicals producers that currently burn natural gas for process heat, and filed the first SMR creation-authorization request in France for a generator at the Cristanol site in Bazancourt. Jimmy sells heat, not software: it publishes no API, developer portal, SDK or machine-readable specification, and this profile records that measured absence rather than assuming it.'
image: https://cdn.prod.website-files.com/63497bb96fe7a9a8fa88990d/6352bfaf482c556de506e26e_Jimmy-logo.svg
layout: provider
modified: '2026-08-17'
name: Jimmy
nav: Providers
network: true
overview: 'Jimmy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Climate Tech, Energy, Nuclear, and Small Modular Reactor.


  Jimmy''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 30
score:
  band: minimal
  composite: 7.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.09
      facet: regulatory
      mean: 13.2
      score: 5.9
      weight: 0.15
    base: 8.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.37
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 7.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/jimmy/jimmy-2026-09-02T145936.png
security:
- kind: domain-security
  name: Jimmy Domain Security
  slug: jimmy-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: jimmy
tags:
- Company
- Climate Tech
- Energy
- Nuclear
- Small Modular Reactor
- Industrial Heat
- Decarbonization
- Deep Tech
- Manufacturing
- France
website: https://www.jimmy-energy.eu/
---
