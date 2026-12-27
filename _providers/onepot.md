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
  trial: false
  try_now: false
agent_readiness:
  band: human-only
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
  score: 2.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Programmatic access to onepot CORE for make-on-demand molecule discovery and synthesis. Run similarity (Tanimoto) and substructure (SMILES/SMARTS) search, optional retrosynthetic decomposition with bu
  name: Onepot API
  slug: onepot-api
artifact_total: 4
common:
- group: company
  title: ''
  type: Website
  url: https://www.onepot.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.onepot.ai/api
- group: docs
  title: ''
  type: Documentation
  url: https://www.onepot.ai/api
- group: docs
  title: ''
  type: APIReference
  url: https://www.onepot.ai/api
- group: start
  title: ''
  type: GettingStarted
  url: https://www.onepot.ai/api
- group: company
  title: ''
  type: Blog
  url: https://www.onepot.ai/blog
- group: other
  title: ''
  type: Research
  url: https://www.onepot.ai/research
- group: build
  href: https://artifacts.apis.io/onepot/packages/onepot-packages.yml
  title: ''
  type: Packages
  url: packages/onepot-packages.yml
- group: build
  href: https://artifacts.apis.io/onepot/packages/onepot-packages.yml
  title: ''
  type: SDKs
  url: packages/onepot-packages.yml
- group: auth
  href: https://artifacts.apis.io/onepot/authentication/onepot-authentication.yml
  title: ''
  type: Authentication
  url: authentication/onepot-authentication.yml
- group: design
  href: https://artifacts.apis.io/onepot/conventions/onepot-conventions.yml
  title: ''
  type: Conventions
  url: conventions/onepot-conventions.yml
- group: agent
  href: https://artifacts.apis.io/onepot/mcp/onepot-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/onepot-mcp.yml
- group: agent
  href: https://artifacts.apis.io/onepot/llms/onepot-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/onepot-llms.txt
- group: agent
  href: https://artifacts.apis.io/onepot/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/onepot/security/onepot-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/onepot-domain-security.yml
created: '2026-07-17'
description: Onepot (onepot.ai) is a San Francisco-based startup building an AI-powered, fully automated custom synthesis platform for small-molecule drug discovery. It combines ultra-high-throughput lab automation in its POT-1 lab with an AI organic chemist ("Phil") and reaction foundation models to search, quote, and synthesize make-on-demand molecules end to end, aiming to replace slow, error-prone CRO workflows. Onepot exposes a developer API and a Python client (published on PyPI as "onepot") that lets teams run Tanimoto similarity and SMILES/SMARTS substructure search over the full onepot CORE compound space, perform retrosynthetic decomposition with building-block and price/risk filters, stream real-time results over server-sent events, and place synthesis orders programmatically from their own pipelines using an API key.
image: https://www.onepot.ai/onepot_logo_color.svg
layout: provider
modified: '2026-07-20'
name: Onepot
nav: Providers
network: true
overview: 'Onepot is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Chemistry, Cheminformatics, Drug Discovery, and Small Molecule Synthesis.


  Onepot''s developer surface includes documentation, API reference, getting-started guide, engineering blog, authentication, and 10 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 17.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 12.1
      score: 5.9
      weight: 0.15
    base: 18.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.48
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 59.9
    discoverability: 64.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 17.5
  provenance:
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/onepot/onepot-2026-08-07T190333.png
security:
- kind: authentication
  name: Onepot Authentication
  slug: onepot-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Onepot Domain Security
  slug: onepot-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: Search and order make-on-demand molecules with onepot
  slug: onepot-search-and-order
  url: https://artifacts.apis.io/onepot/skills/onepot-search-and-order.md
slug: onepot
tags:
- Company
- Chemistry
- Cheminformatics
- Drug Discovery
- Small Molecule Synthesis
- Contract Research Organization
- Artificial Intelligence
- Machine Learning
- Lab Automation
- Life Sciences
website: https://www.onepot.ai
---
