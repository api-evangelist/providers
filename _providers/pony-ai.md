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
  href: https://artifacts.apis.io/pony-ai/security/pony-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pony-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pony.ai
- group: company
  title: ''
  type: AboutUs
  url: https://pony.ai/about
- group: company
  title: ''
  type: Newsroom
  url: https://pony.ai/press
- group: company
  title: ''
  type: Blog
  url: https://pony.ai/blog
- group: other
  title: ''
  type: Technology
  url: https://pony.ai/tech
- group: other
  title: ''
  type: Safety
  url: https://pony.ai/safety
- group: other
  title: ''
  type: SafetyReport
  url: https://pony.ai/safety-report
- group: other
  title: ''
  type: Robotaxi
  url: https://pony.ai/robotaxi
- group: other
  title: ''
  type: Robotruck
  url: https://pony.ai/robotruck
- group: company
  title: ''
  type: Careers
  url: https://pony.ai/careers
- group: company
  title: ''
  type: InvestorRelations
  url: https://ir.pony.ai
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/PonyAI
- group: operate
  title: ''
  type: Contact
  url: mailto:contacts@pony.ai
- group: operate
  title: ''
  type: PressContact
  url: mailto:media@pony.ai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/pony-ai
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/pony_ai_inc
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@Pony_ai
created: '2026-05-23'
description: 'Pony.ai is a global autonomous-mobility company founded in Silicon Valley in 2016 and dual-headquartered in Guangzhou and Fremont. Its core technology is the Pony "virtual driver", a Level 4 autonomous driving stack deployed across three business lines: Robotaxi (PonyPilot+ ride-hailing service operating in Beijing, Shanghai, Guangzhou, and Shenzhen, plus pilots in California and Arizona), Robotruck (autonomous heavy-duty trucking in China), and Personally Owned Vehicle (POV) intelligent driving software for production passenger cars. The company is publicly listed on NASDAQ under PONY and reports more than 32 million kilometres of autonomous road testing. Pony.ai does not publish a traditional public developer API; its public GitHub presence includes infrastructure tooling such as pony_aim (experiment tracker) and bazel-buildfarm rather than the AV stack itself. This profile captures the company surface and any developer-relevant artifacts.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/pony-ai.png
layout: provider
modified: '2026-05-23'
name: Pony.ai
nav: Providers
network: true
overview: 'Pony.ai is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Autonomous Vehicles, Robotaxi, Autonomous Trucking, Self-Driving, and China.


  Pony.ai''s developer surface includes engineering blog, YouTube channel, and 16 more developer resources.'
random_paper: 21
score:
  band: minimal
  composite: 3.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 5.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.69
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 3.7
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
screenshot: https://apis.io/screenshots/pony-ai/pony-ai-2026-06-20T191920.png
security:
- kind: domain-security
  name: Pony.ai Domain Security
  slug: pony-ai-domain-security
  summary_line: TLSv1.2 · DMARC
slug: pony-ai
tags:
- Autonomous Vehicles
- Robotaxi
- Autonomous Trucking
- Self-Driving
- China
- Pony Pilot
- NASDAQ
website: https://pony.ai
---
