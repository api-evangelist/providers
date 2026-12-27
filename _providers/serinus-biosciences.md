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
- group: other
  href: https://artifacts.apis.io/serinus-biosciences/hosts/serinus-biosciences-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/serinus-biosciences-hosts.yml
- group: other
  href: https://artifacts.apis.io/serinus-biosciences/vendors/serinus-biosciences-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/serinus-biosciences-vendors.yml
- group: auth
  href: https://artifacts.apis.io/serinus-biosciences/security/serinus-biosciences-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/serinus-biosciences-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.serinus.bio/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/serinus-biosciences/
coverage:
  checked: '2026-12-23'
  detail: www.serinus.bio is a Squarespace placeholder ("New Website Coming Soon") with only a contact block; /developers, /docs, /api and /pricing all 404, api.serinus.bio does not answer, and the company (a preclinical oncology drug-discovery startup) publishes no API, SDK or developer program.
  evidence:
  - status: 200
    url: https://www.serinus.bio/
  - status: 404
    url: https://www.serinus.bio/developers
  - status: 404
    url: https://www.serinus.bio/docs
  - status: 404
    url: https://www.serinus.bio/api
  - status: 404
    url: https://www.serinus.bio/llms.txt
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Serinus Biosciences is a New York City biotech company (Y Combinator Summer 2022, founded 2022) developing combination cancer therapies by rational design. It uses an explainable AI platform and interactome foundation models, primed with systems-biology knowledge, to infer how cancer cells evolve treatment resistance and to identify molecules and protein-complex-centric drug candidates that block those resistance escape routes. It publishes no public API or developer program.
image: http://static1.squarespace.com/static/63bc7d5faafe7d081f38b0f1/t/6419e9a2ac9c796724478e6f/1679419810578/squarespace%402x.png?format=1500w
layout: provider
modified: '2026-12-23'
name: Serinus Biosciences
nav: Providers
network: true
overview: Serinus Biosciences is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Therapeutics, Oncology, and Drug Discovery.
random_paper: 21
score:
  band: minimal
  composite: 2.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.95
      facet: regulatory
      mean: 15.1
      score: 2.1
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.87
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Serinus Biosciences Domain Security
  slug: serinus-biosciences-domain-security
  summary_line: TLSv1.3 · HSTS
slug: serinus-biosciences
tags:
- Company
- Biotechnology
- Therapeutics
- Oncology
- Drug Discovery
- Artificial Intelligence
website: https://www.serinus.bio/
---
