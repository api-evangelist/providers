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
  href: https://artifacts.apis.io/swarmfarmrobotics/llms/swarmfarmrobotics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/swarmfarmrobotics-llms.txt
- group: other
  href: https://artifacts.apis.io/swarmfarmrobotics/hosts/swarmfarmrobotics-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/swarmfarmrobotics-hosts.yml
- group: build
  href: https://artifacts.apis.io/swarmfarmrobotics/integrations/swarmfarmrobotics-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/swarmfarmrobotics-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/swarmfarmrobotics/vendors/swarmfarmrobotics-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/swarmfarmrobotics-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/swarmfarm
- group: company
  title: ''
  type: Website
  url: https://www.swarmfarm.com/
- group: auth
  href: https://artifacts.apis.io/swarmfarmrobotics/security/swarmfarmrobotics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/swarmfarmrobotics-domain-security.yml
- group: company
  title: ''
  type: About
  url: https://www.swarmfarm.com/about
- group: other
  title: ''
  type: Leadership
  url: https://www.swarmfarm.com/about/our-team
- group: company
  title: ''
  type: Careers
  url: https://www.swarmfarm.com/about/careers
- group: company
  title: ''
  type: Newsroom
  url: https://www.swarmfarm.com/resources/news
- group: company
  title: ''
  type: Blog
  url: https://www.swarmfarm.com/resources/insights
- group: operate
  title: ''
  type: Support
  url: https://www.swarmfarm.com/contact-us
- group: company
  title: ''
  type: Partners
  url: https://www.swarmfarm.com/solutions/swarmconnect/partners
- group: start
  title: ''
  type: Login
  url: https://farmmanager.swarmfarm.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://id.swarmfarm.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://privacy.swarmfarm.com/
created: '2026-12-22'
description: SwarmFarm Robotics is an Australian agricultural technology company founded by Central Queensland farmers Andrew and Jocie Bate. It builds smaller, lighter autonomous farm robots (SwarmBot) that work alone or as a swarm, plus SwarmConnect for connecting third-party implements, AutoFill for automated chemical mixing and refilling, and Farm Manager, a farm management system built for robots. Applications include targeted and blanket weed control and mowing and slashing across broadacre, row cropping, orchards and turf. Farm Manager and a documentation site at docs.swarmfarm.com sit behind customer sign-in; no public developer API is advertised.
image: https://www.swarmfarm.com/api/og?title=Freedom+to+Farm&description=Autonomous+Agricultural+Robots&image=https%3A%2F%2Fuog2zju0ox49fsuh.public.blob.vercel-storage.com%2F8f65826f-2469-4191-afef-dd8b2a7f4187%2FVanquish%2520SwarmBot%2520in%2520the%2520paddock-1.jpg
layout: provider
modified: '2026-12-24'
name: SwarmFarm Robotics
nav: Providers
network: true
overview: 'SwarmFarm Robotics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Agriculture, Robotics, Autonomous Vehicles, and Precision Agriculture.


  SwarmFarm Robotics'' developer surface includes engineering blog, support, and 15 more developer resources.'
random_paper: 5
score:
  band: emerging
  composite: 12.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 13.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.79
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 58.9
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SwarmFarm Robotics Domain Security
  slug: swarmfarmrobotics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: swarmfarmrobotics
tags:
- Company
- Agriculture
- Robotics
- Autonomous Vehicles
- Precision Agriculture
- Farm Management
- AgTech
website: https://www.swarmfarm.com/
---
