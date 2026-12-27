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
  score: 2.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.gangkhar.com/blog-feed.xml
- group: company
  title: ''
  type: Website
  url: https://www.gangkhar.com/
- group: company
  title: ''
  type: About
  url: https://www.gangkhar.com/about-us
- group: operate
  title: ''
  type: FAQ
  url: https://www.gangkhar.com/faq
- group: operate
  title: ''
  type: Support
  url: https://www.gangkhar.com/contact-us
- group: company
  title: ''
  type: Blog
  url: https://www.gangkhar.com/press-blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.gangkhar.com/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/gangkhar
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@GangkharGlobal
- group: agent
  href: https://artifacts.apis.io/gangkhar/llms/gangkhar-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gangkhar-llms.txt
- group: agent
  href: https://artifacts.apis.io/gangkhar/mcp/gangkhar-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/gangkhar-mcp.yml
- group: auth
  href: https://artifacts.apis.io/gangkhar/security/gangkhar-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gangkhar-domain-security.yml
- group: other
  href: https://artifacts.apis.io/gangkhar/privacy/gangkhar-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/gangkhar-privacy-policy.yml
created: '2026-07-17'
description: Gangkhar is an AI-native embedded protection infrastructure platform that lets digital platforms, insurers, MGAs, and brokers configure, launch, and continuously optimize embedded insurance products globally through a single infrastructure layer and API. Its Sherpa+ engine provides full-stack embedded protection rails covering onboarding, pricing, underwriting, and claims across multiple carriers and markets, while Sherpa+Lens applies real-time AI optimization to pricing, messaging, and product versions. The platform enables sectors like mobility, delivery, fintech, e-commerce, travel, health, and vertical SaaS to embed compliant protection directly into their customer experiences without becoming insurers themselves. Founded in 2025 and led by former Chubb executive Federico Spagnoli, Gangkhar closed a $4.25M seed round in March 2026 led by Anthemis. Surfaced as an Anthemis portfolio company and enriched into the API Evangelist network.
image: https://static.wixstatic.com/media/84a20e_d1dafb944cb5498bb07972a03101b8cb~mv2.png/v1/fit/w_2500,h_1330,al_c/84a20e_d1dafb944cb5498bb07972a03101b8cb~mv2.png
layout: provider
mcp_servers:
- description: Gangkhar's public website (gangkhar.com) is powered by Wix and advertises a hosted, remote Model Context Protocol (MCP) endpoint in its llms.txt for agentic AI access to live, public site content. Thi
  name: Gangkhar Site MCP
  slug: gangkhar-site-mcp
modified: '2026-10-06'
name: Gangkhar
nav: Providers
network: true
overview: 'Gangkhar is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Insurance, Embedded Insurance, Insurtech, and Embedded Finance.


  Gangkhar''s developer surface includes FAQ, support, engineering blog, YouTube channel, and 9 more developer resources.'
random_paper: 35
score:
  band: minimal
  composite: 7.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.74
      facet: regulatory
      mean: 16.6
      score: 5.0
      weight: 0.15
    base: 9.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.72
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
    discoverability: 55.0
    operational_transparency: 0.0
  previous_composite: 7.7
  provenance:
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 5.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gangkhar/gangkhar-2026-07-25T215436.png
security:
- kind: domain-security
  name: Gangkhar Domain Security
  slug: gangkhar-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gangkhar
tags:
- Company
- Insurance
- Embedded Insurance
- Insurtech
- Embedded Finance
- Protection
- Artificial Intelligence
- Fintech
- Underwriting
- Claims
website: https://www.gangkhar.com/
---
