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
  href: https://artifacts.apis.io/sipearl/security/sipearl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sipearl-domain-security.yml
- group: other
  href: https://artifacts.apis.io/sipearl/hosts/sipearl-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sipearl-hosts.yml
- group: company
  title: ''
  type: Website
  url: https://sipearl.com/
- group: company
  title: ''
  type: Blog
  url: https://sipearl.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sipearl
- group: operate
  title: ''
  type: Support
  url: https://sipearl.com/contact-sipearl
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sipearl.com/terms-conditions-privacy-sipearl
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sipearl.com/terms-conditions-privacy-sipearl
coverage:
  checked: '2026-11-24'
  detail: SiPearl is a fabless CPU designer whose WordPress site (sipearl.com) and GitHub org (forks of HPC/AI software ports) expose no product API, OpenAPI, llms.txt or developer portal.
  evidence:
  - status: 200
    url: https://sipearl.com/
  - status: 404
    url: https://sipearl.com/openapi.json
  - status: 404
    url: https://sipearl.com/llms.txt
  - status: 200
    url: https://github.com/sipearl
  reason: no-developer-program
  state: none
created: '2026-11-24'
description: SiPearl is a European fabless semiconductor company that designs high-performance, energy-efficient Arm-based CPUs (the Rhea1 processor, with Athena1 announced) for sovereign supercomputing, AI factories, cloud and data centres, and defence, originating from the European Processor Initiative. It publishes software ports and benchmarks on GitHub but no public web API or developer program.
image: https://sipearl.com/wp-content/uploads/2025/09/Rhea1_internet-300x48.png
layout: provider
modified: '2026-11-24'
name: SiPearl
nav: Providers
network: true
overview: 'SiPearl is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Semiconductors, CPU, High Performance Computing, and Supercomputing.


  SiPearl''s developer surface includes engineering blog, support, and 6 more developer resources.'
random_paper: 32
score:
  band: minimal
  composite: 9.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 10.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.33
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SiPearl Domain Security
  slug: sipearl-domain-security
  summary_line: TLSv1.3 · DMARC
slug: sipearl
tags:
- Company
- Semiconductors
- CPU
- High Performance Computing
- Supercomputing
- Artificial Intelligence
- Europe
website: https://sipearl.com/
---
