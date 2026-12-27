---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source: []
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
artifact_total: 0
common:
- group: build
  title: Iron Ox on GitHub
  type: GitHubOrganization
  url: https://github.com/iron-ox
- group: other
  title: Y Combinator — Inevitable Tech (Iron Ox), W16
  type: CompanyProfile
  url: https://www.ycombinator.com/companies/iron-ox
- group: company
  title: TechCrunch — Robotic farming firm Iron Ox raises $53M (2021)
  type: Press
  url: https://techcrunch.com/2021/09/23/robotic-farming-firm-iron-ox-raises-53m/
- group: company
  title: CNBC — Iron Ox is disrupting agriculture with robots and AI (2022)
  type: Press
  url: https://www.cnbc.com/2022/04/18/iron-ox-is-disrupting-agriculture-with-robots-and-ai.html
- group: company
  title: TechCrunch — Iron Ox lays off 50, nearly half its staff (2022)
  type: Press
  url: https://techcrunch.com/2022/11/03/iron-ox-lays-off-50-amounting-to-nearly-half-its-staff/
- group: company
  title: The Robot Report — Reports of layoffs at Iron Ox (2022)
  type: Press
  url: https://www.therobotreport.com/reports-of-layoffs-at-iron-ox/
- group: company
  title: AgFunderNews — Another blow for indoor farm robotics as Iron Ox lays off nearly half its staff
  type: Press
  url: https://agfundernews.com/another-blow-for-indoor-farm-robotics-as-iron-ox-lays-off-nearly-half-its-staff
- group: agent
  href: https://artifacts.apis.io/iron-ox/well-known/iron-ox-well-known.yml
  title: .well-known probe (all paths soft-404 on a parked host)
  type: WellKnownProbe
  url: well-known/iron-ox-well-known.yml
coverage:
  checked: '2026-08-23'
  detail: Iron Ox ceased operations in mid-2023 and ironox.com is now a GoDaddy parking lander that answers HTTP 200 with the same 114-byte redirect to /lander for every path, including /openapi.json and every /.well-known/ document.
  evidence:
  - status: 200
    url: https://ironox.com/
  - status: 200
    url: https://ironox.com/openapi.json
  - status: 200
    url: https://ironox.com/.well-known/agent-card.json
  - status: 0
    url: https://api.ironox.com/
  - status: 404
    url: http://web.archive.org/web/20230812090055/https://ironox.com/
  - status: 200
    url: https://github.com/iron-ox
  reason: defunct
  state: none
created: '2026-08-23'
description: 'Iron Ox (legally Inevitable Tech, Inc.) was a San Carlos, California robotics company that built autonomous indoor farms — hydroponic greenhouses worked by mobile transport robots and a robotic arm that seeded, moved, imaged and harvested leafy greens and herbs, with machine learning used to spot pests and disease plant by plant. Founded in 2015 by Brandon Alexander and Jon Binney, it went through Y Combinator (W16), raised roughly $98 million in total including a $53 million Series C led by Breakthrough Energy Ventures in September 2021, and ran greenhouses in Gilroy, California and Lockhart, Texas. It cut about half its staff — roughly 50 people — in November 2022 and ceased operations in mid-2023. Iron Ox never ran a developer program: it sold produce, not software, and the only public code it ever shipped was internal ROS robotics tooling on GitHub. Its site, ironox.com, is now a GoDaddy parking lander and every developer subdomain has been removed from DNS, so there is
  no API, specification, SDK or documentation surface left to profile.'
image: https://avatars.githubusercontent.com/u/15058167?v=4
layout: provider
modified: '2026-08-23'
name: Iron Ox
nav: Providers
network: true
overview: Iron Ox is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Agriculture, AgTech, Robotics, and Automation.
random_paper: 36
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 3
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
    discoverability: 0.0
    operational_transparency: 0.0
  lifecycle: defunct
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: no_resolvable_host
  previous_composite: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/iron-ox/iron-ox-2026-09-02T145924.png
slug: iron-ox
tags:
- Company
- Agriculture
- AgTech
- Robotics
- Automation
- Indoor Farming
- Controlled Environment Agriculture
- Machine Learning
- Climate Tech
- Defunct
---
