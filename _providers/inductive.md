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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/inductive/security/inductive-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/inductive-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://inductive.bio
- group: agent
  href: https://artifacts.apis.io/inductive/llms/inductive-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/inductive-llms.txt
- group: design
  href: https://artifacts.apis.io/inductive/conformance/inductive-conformance.yml
  title: ''
  type: Conformance
  url: conformance/inductive-conformance.yml
- group: auth
  title: SOC 2
  type: Compliance
  url: https://www.inductive.bio/consortium
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/inductive-bio
- group: company
  title: ''
  type: Blog
  url: https://www.inductive.bio/blog
- group: start
  title: ''
  type: Login
  url: https://app.inductive.bio/login
- group: company
  title: ''
  type: Website
  url: https://www.inductive.bio/
created: '2026-07-17'
description: Inductive Bio is a New York-based AI drug discovery company building a virtual lab for small molecule optimization. It pairs medicinal chemists with AI to run millions of in silico ADMET experiments before synthesis. Its Beacon-1 models — trained on a pre-competitive, anonymized data consortium spanning thousands of drug programs — won consecutive first-place finishes in the 2025 Polaris/ASAP and 2026 OpenADMET blind ADMET prediction competitions, beating 370+ submissions including entries from Merck and NVIDIA. Products include the Compass software platform (accessible via API), the Indy AI chemistry assistant, the ADME-One high-throughput profiling service, and Embedded Experts. Founded in 2023 by Josh Haimson and Ben Birnbaum (both formerly Flatiron Health); SOC 2 compliant; backed by Obvious Ventures, a16z Bio+Health, Lux Capital, Bessemer Venture Partners, Character, and S32.
image: https://cdn.prod.website-files.com/67fd80408c022fd8f406c6f7/6803dafa8e9822bfe4e9a943_OpenGraph.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at api.inductive.bio over HTTP.
  name: Inductive MCP Server
  slug: inductive
modified: '2026-07-19'
name: Inductive
nav: Providers
network: true
overview: 'Inductive is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Machine Learning, Drug Discovery, and Biotechnology.


  Inductive''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 12.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 12.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.99
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 58.3
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 12.0
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/inductive/inductive-2026-07-25T222338.png
security:
- kind: domain-security
  name: Inductive Domain Security
  slug: inductive-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: inductive
tags:
- Company
- Artificial Intelligence
- Machine Learning
- Drug Discovery
- Biotechnology
- Pharmaceuticals
- Life Sciences
- Chemistry
- ADMET
website: https://inductive.bio
---
