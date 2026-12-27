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
  href: https://artifacts.apis.io/physicsx/security/physicsx-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/physicsx-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/physicsx/llms/physicsx-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/physicsx-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.physicsx.ai/
- group: company
  title: ''
  type: About
  url: https://www.physicsx.ai/about
- group: company
  title: ''
  type: Blog
  url: https://www.physicsx.ai/newsroom
- group: operate
  title: ''
  type: Support
  url: https://www.physicsx.ai/contact
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/PhysicsXLtd
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cdn.prod.website-files.com/67521ae751519bd4a23e29e8/6759f811daf98dba6ad4dae6_66f31ac60db020afaffd30d7_PhysicsX-Privacy-Policy.pdf
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/physicsx/
- group: other
  title: ''
  type: X
  url: https://x.com/physicsxai
- group: other
  href: https://artifacts.apis.io/physicsx/privacy/physicsx-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/physicsx-privacy-policy.yml
created: '2026-07-17'
description: PhysicsX is an AI-native engineering software company, founded in 2020 and headquartered in London (Shoreditch) with an office in New York, building a platform that embeds physics AI directly into industrial engineering and manufacturing workflows. The platform unifies simulation, physics AI, data, and engineering applications into a single foundation, pairing fast AI-driven physics inference (Deep Physics Models) with numerical simulation to compress development cycles and expand the design space engineers can explore. It integrates with industry-standard CAE/CAD tooling (ANSYS, CATIA, Siemens NX, OpenFOAM, Siemens Star-CCM+), runs cloud-agnostically across AWS and Azure plus hybrid and on-premises deployments, and serves aerospace and defense, automotive, semiconductors, materials, and energy and renewables. Born out of Formula One, PhysicsX has raised roughly $489M across five rounds from investors including General Catalyst, Atomico, Temasek, NVIDIA, Siemens, and Applied
  Materials. There is no public developer API, SDK, or documentation surface at this time; this profile captures the company identity and public web properties.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/physicsx.png
layout: provider
modified: '2026-07-20'
name: Physicsx
nav: Providers
network: true
overview: 'Physicsx is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Machine Learning, Engineering, and Simulation.


  Physicsx''s developer surface includes engineering blog, support, and 9 more developer resources.'
random_paper: 11
score:
  band: minimal
  composite: 9.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.14
      facet: regulatory
      mean: 13.2
      score: 5.6
      weight: 0.15
    base: 10.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.98
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 9.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 5.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/physicsx/physicsx-2026-09-02T151207.png
security:
- kind: domain-security
  name: Physicsx Domain Security
  slug: physicsx-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: physicsx
tags:
- Company
- Artificial Intelligence
- Machine Learning
- Engineering
- Simulation
- Physics
- Manufacturing
- Aerospace
- Automotive
- Semiconductors
- Energy
- CAE
website: https://www.physicsx.ai/
---
