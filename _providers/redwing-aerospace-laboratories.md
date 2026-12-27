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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: platform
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
  score: 3.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://redwinglabs.in/
- group: company
  title: ''
  type: Blog
  url: https://www.redwinglabs.in/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://drive.google.com/file/d/1qiVNuax6MUaMjBjXEEA3c-rPHytRcmLw/view?usp=share_link
- group: agent
  href: https://artifacts.apis.io/redwing-aerospace-laboratories/mcp/redwing-aerospace-laboratories-mcp.yml
  title: RedWing Labs Site MCP (Wix)
  type: MCPServer
  url: mcp/redwing-aerospace-laboratories-mcp.yml
- group: agent
  href: https://artifacts.apis.io/redwing-aerospace-laboratories/llms/redwing-aerospace-laboratories-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/redwing-aerospace-laboratories-llms.txt
- group: auth
  href: https://artifacts.apis.io/redwing-aerospace-laboratories/security/redwing-aerospace-laboratories-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/redwing-aerospace-laboratories-domain-security.yml
created: '2026-07-17'
description: RedWing Aerospace Laboratories (RedWing Labs, operated by Kitemaps AMS Pvt Ltd) is a Bangalore, India based, Techstars-backed company that designs, develops and deploys fully autonomous drones to transform logistics supply chains. It offers a fleet of long-range, urban and medium-range delivery aircraft plus an operations software suite, and runs an autonomous four-step delivery flow (order, handoff to flight operations, proof of delivery, return to hub) used to move healthcare products, food and other goods within the hour. The company reports operational milestones including 145,930+ kilometers flown and thousands of deliveries completed. RedWing does not publish a first-party developer API; its public agent surface is the platform-provided Wix Site MCP endpoint advertised in its llms.txt.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/redwing-aerospace-laboratories.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.redwinglabs.in over HTTP; 10 tools listed.
  name: RedWing Labs Site MCP (Wix)
  slug: redwing-labs-site
modified: '2026-07-21'
name: RedWing Aerospace Laboratories
nav: Providers
network: true
overview: 'RedWing Aerospace Laboratories is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Drones, Drone Delivery, Logistics, and Aerospace.


  RedWing Aerospace Laboratories'' developer surface includes engineering blog and 5 more developer resources.'
random_paper: 36
score:
  band: minimal
  composite: 4.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.68
      facet: regulatory
      mean: 12.1
      score: 0.9
      weight: 0.15
    base: 6.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.61
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 2.3
    discoverability: 58.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 4.6
  provenance:
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 0.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/redwing-aerospace-laboratories/redwing-aerospace-laboratories-2026-09-02T153202.png
security:
- kind: domain-security
  name: RedWing Aerospace Laboratories Domain Security
  slug: redwing-aerospace-laboratories-domain-security
  summary_line: TLSv1.3 · HSTS
slug: redwing-aerospace-laboratories
tags:
- Company
- Drones
- Drone Delivery
- Logistics
- Aerospace
- Autonomous Vehicles
- Healthcare Logistics
- India
website: https://redwinglabs.in/
---
