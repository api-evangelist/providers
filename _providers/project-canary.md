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
- group: company
  title: ''
  type: Website
  url: https://www.projectcanary.com/
- group: company
  title: ''
  type: Blog
  url: https://www.projectcanary.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://www.projectcanary.com/contact-project-canary/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.projectcanary.com/privacy-policy/
- group: agent
  href: https://artifacts.apis.io/project-canary/llms/project-canary-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/project-canary-llms.txt
- group: agent
  href: https://artifacts.apis.io/project-canary/well-known/project-canary-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/project-canary-well-known.yml
- group: auth
  href: https://artifacts.apis.io/project-canary/security/project-canary-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/project-canary-domain-security.yml
- group: other
  href: https://artifacts.apis.io/project-canary/privacy/project-canary-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/project-canary-privacy-policy.yml
created: '2026-07-17'
description: Project Canary is a Denver-based climate technology company that helps oil and gas operators and natural gas utilities turn methane emissions data into operational intelligence. Founded in 2019, its Canary SENSE platform unifies measurement data from sensors, satellites, aircraft, SCADA, and field teams into a single view that drives decisions, reduces costs, and supports regulatory reporting (OGMP 2.0 and other frameworks). The company builds high-precision methane detection hardware (Canary RECON, Aeris PICO) and a proprietary predictive emissions model (methaneML) trained on a multi-year, high-fidelity methane dataset, serving upstream and midstream operators as well as gas distribution utilities across the United States. Project Canary has raised $121M (Series B) and was surfaced as a portfolio company of Insight Partners and Techstars. No public API, developer portal, SDK, or OpenAPI is published at this time; this profile captures identity, a verbatim llms.txt, and security
  posture.
image: https://www.projectcanary.com/wp-content/uploads/2024/09/Project-Canary-Logo-2024@2x.png
layout: provider
modified: '2026-07-20'
name: Project Canary
nav: Providers
network: true
overview: 'Project Canary is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Climate Technology, Emissions, Methane, and Energy.


  Project Canary''s developer surface includes engineering blog, support, and 6 more developer resources.'
random_paper: 2
score:
  band: minimal
  composite: 8.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.09
      facet: regulatory
      mean: 13.2
      score: 5.9
      weight: 0.15
    base: 9.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.41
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
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 8.4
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
screenshot: https://apis.io/screenshots/project-canary/project-canary-2026-09-02T152128.png
security:
- kind: domain-security
  name: Project Canary Domain Security
  slug: project-canary-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: project-canary
tags:
- Company
- Climate Technology
- Emissions
- Methane
- Energy
- Oil and Gas
- Utilities
- Environmental Data
- Sustainability
website: https://www.projectcanary.com/
---
