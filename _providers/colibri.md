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
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/ColibrITD-SAS/mpqp/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/ColibrITD-SAS/mpqp/releases
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/ColibrITD-SAS/mpqp/blob/main/CONTRIBUTING.md
- group: commercial
  title: GPL-3.0
  type: License
  url: https://github.com/ColibrITD-SAS/mpqp/blob/main/LICENSE
- group: auth
  href: https://artifacts.apis.io/colibri/security/colibri-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/colibri-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.colibritd.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ColibrITD-SAS
- group: docs
  title: ''
  type: Documentation
  url: https://mpqpdoc.colibri-quantum.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://mpqpdoc.colibri-quantum.com/getting-started.html
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/ColibrITD-SAS/mpqp
- group: company
  title: ''
  type: Blog
  url: https://www.colibritd.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.colibritd.com/contact
- group: build
  href: https://artifacts.apis.io/colibri/packages/colibri-packages.yml
  title: ''
  type: Packages
  url: packages/colibri-packages.yml
- group: build
  href: https://artifacts.apis.io/colibri/packages/colibri-packages.yml
  title: ''
  type: SDKs
  url: packages/colibri-packages.yml
- group: operate
  href: https://artifacts.apis.io/colibri/changelog/colibri-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/colibri-changelog.yml
- group: agent
  href: https://artifacts.apis.io/colibri/llms/colibri-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/colibri-llms.txt
- group: commercial
  href: https://artifacts.apis.io/colibri/data-license/colibri-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/colibri-data-license.yml
created: '2026-07-17'
description: ColibrITD (Colibri) is a French quantum-computing deep-tech company founded in 2019 in Paris by Dr. Laurent Guiraud and Hacene Goudjil, with a mission to make quantum computing accessible to any enterprise. It develops quantum software for scientific and industrial applications, including QUICK (a quantum multiphysics simulation platform), QUICK-PDE (a Qiskit function for solving partial differential equations), the H-DES hybrid differential-equation solver, and MPQP (Multi-Platform Quantum Programming) - an open-source Python library for building quantum circuits and executing them across IBM Qiskit, Eviden myQLM, Google Cirq, AWS Braket, and Microsoft Azure Quantum backends. ColibrITD serves the semiconductors, finance, defense, aerospace, automotive, and energy industries. Its primary developer surface is the MPQP Python SDK (PyPI + GitHub) and its documentation, rather than a hosted REST API.
image: https://avatars.githubusercontent.com/u/133857128?v=4
layout: provider
modified: '2026-07-18'
name: Colibri
nav: Providers
network: true
overview: 'Colibri is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Quantum Computing, Deep Tech, SDK, and Python.


  Colibri''s developer surface includes documentation, getting-started guide, engineering blog, support, changelog, and 12 more developer resources.'
random_paper: 20
score:
  band: emerging
  composite: 15.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    - against: base
      contribution: 3.65
      facet: open_source
      score: 50.0
      weight: 0.1
    base: 13.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.26
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 2.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 55.4
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  open_source:
    applies: true
    score: 50.0
  previous_composite: 15.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/colibri/colibri-2026-07-25T210038.png
security:
- kind: domain-security
  name: Colibri Domain Security
  slug: colibri-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: colibri
tags:
- Company
- Quantum Computing
- Deep Tech
- SDK
- Python
- Scientific Computing
- Simulation
- Developer Tools
website: https://www.colibritd.com
---
