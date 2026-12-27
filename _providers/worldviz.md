---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 5.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: operate
  href: https://artifacts.apis.io/worldviz/rate-limits/worldviz-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/worldviz-rate-limits.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.worldviz.com/vizard-virtual-reality-software
- group: auth
  href: https://artifacts.apis.io/worldviz/security/worldviz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/worldviz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.worldviz.com/
- group: company
  title: ''
  type: About
  url: https://www.worldviz.com/about-worldviz
- group: docs
  title: ''
  type: Documentation
  url: https://docs.worldviz.com/vizard/latest/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.worldviz.com/vizard/latest/commands/commandIndex.htm
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.worldviz.com/vizard/latest/Installation.htm
- group: build
  title: ''
  type: Tools
  url: https://www.worldviz.com/virtual-reality-software-downloads
- group: operate
  title: ''
  type: Support
  url: https://www.worldviz.com/virtual-reality-support
- group: operate
  title: ''
  type: Community
  url: https://forum.worldviz.com/
- group: operate
  title: ''
  type: HelpCenter
  url: https://kb.worldviz.com/
- group: operate
  title: ''
  type: FAQ
  url: https://www.worldviz.com/vizard-vr-software-faq
- group: company
  title: ''
  type: Blog
  url: https://www.worldviz.com/virtual-reality-blog
- group: company
  title: ''
  type: BlogRSS
  url: https://www.worldviz.com/post/rss.xml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/worldviz
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docs.worldviz.com/vizard/latest/Legal_stuff.htm
- group: build
  href: https://artifacts.apis.io/worldviz/packages/worldviz-packages.yml
  title: ''
  type: Packages
  url: packages/worldviz-packages.yml
- group: operate
  href: https://artifacts.apis.io/worldviz/changelog/worldviz-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/worldviz-changelog.yml
- group: design
  href: https://artifacts.apis.io/worldviz/lifecycle/worldviz-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/worldviz-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/worldviz/plans/worldviz-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/worldviz-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/worldviz/llms/worldviz-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/worldviz-llms.txt
- group: commercial
  href: https://artifacts.apis.io/worldviz/terms/worldviz-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/worldviz-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/worldviz/eligibility/worldviz-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/worldviz-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/worldviz/data-license/worldviz-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/worldviz-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/worldviz/sightlab-ai-kit
coverage:
  checked: '2026-09-04'
  detail: WorldViz publishes a complete, crawlable Vizard command reference — 1,182 individual command pages across 36 Python modules, sitemapped and readable by a human — but no OpenAPI, AsyncAPI, GraphQL SDL, JSON Schema, Postman collection or .well-known document exists on any of its eight hosts, because the toolkit is an installed Windows product rather than a hosted API.
  evidence:
  - status: 200
    url: https://docs.worldviz.com/vizard/latest/commands/commandIndex.htm
  - status: 200
    url: https://docs.worldviz.com/vizard/latest/Sitemap.xml
  - status: 404
    url: https://docs.worldviz.com/openapi.json
  - status: 404
    url: https://www.worldviz.com/openapi.json
  - status: 404
    url: https://www.worldviz.com/.well-known/api-catalog
  - status: 404
    url: https://www.worldviz.com/.well-known/agent-card.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-09-04'
description: 'WorldViz LLC is a Santa Barbara, California virtual reality company that builds VR software and turnkey systems for academic research, training and simulation. Its developer surface is Vizard, a Python 3.13 VR development toolkit and IDE for Windows with a documented command reference of roughly 1,182 commands across 36 modules, extended by the SightLab VR Pro experiment-authoring plugin, the Vizible collaboration product, PPT precision motion tracking, and PRISM projection and simulation room systems. WorldViz publishes no web API: no OpenAPI, AsyncAPI, GraphQL schema, MCP server, agent card or .well-known document was found on any of its eight public hosts. Its machine-relevant surface is the Vizard Python library reference, its dated release notes, and its downloadable installers.'
image: https://cdn.prod.website-files.com/5a9058c8f7462d00014ad4eb/5a9694b141e04900018b1626_worldviz%20logo%20thumbnail.png
layout: provider
modified: '2026-09-04'
name: WorldViz
nav: Providers
network: true
overview: 'WorldViz is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Virtual Reality, Augmented Reality, Simulation, Research, and Training.


  WorldViz''s developer surface includes pricing, documentation, API reference, getting-started guide, tooling, support, FAQ, and 19 more developer resources.'
plans:
- name: WorldViz Plans Pricing
  plan_count: 4
  slug: worldviz-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 0
  name: WorldViz Rate Limits
  slug: worldviz-rate-limits
score:
  band: emerging
  composite: 24.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 26.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.92
  coverage:
    artifact_dirs: 16
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 41.2
    discoverability: 55.4
    operational_transparency: 19.0
  previous_composite: 24.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/worldviz/worldviz-2026-10-11T194532.png
security:
- kind: domain-security
  name: WorldViz Domain Security
  slug: worldviz-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: worldviz
tags:
- Virtual Reality
- Augmented Reality
- Simulation
- Research
- Training
- 3D Graphics
- Eye Tracking
- Motion Tracking
- Python
- Software
website: https://www.worldviz.com/
---
