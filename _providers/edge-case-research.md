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
api_count: 1
apis:
- description: The Model Context Protocol endpoint served on Edge Case's own host and advertised in its llms.txt. It is the Wix platform site MCP — it exposes site content, business details, site search and Wix busi
  name: Edge Case Site MCP
  slug: edge-case-site-mcp
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://www.ecr.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.ecr.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/EdgeCaseResearch
- group: operate
  title: ''
  type: Support
  url: https://www.ecr.ai/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ecr.ai/privacy-policy
- group: company
  title: ''
  type: About
  url: https://www.ecr.ai/our-story
- group: other
  title: ''
  type: Products
  url: https://www.ecr.ai/product-services
- group: company
  title: ''
  type: Careers
  url: https://www.ecr.ai/careers
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/edge-case-technology/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/edgecaseres
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/edge-case-research_stock/
- group: agent
  href: https://artifacts.apis.io/edge-case-research/mcp/edge-case-research-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/edge-case-research-mcp.yml
- group: agent
  href: https://artifacts.apis.io/edge-case-research/llms/edge-case-research-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/edge-case-research-llms.txt
- group: auth
  href: https://artifacts.apis.io/edge-case-research/security/edge-case-research-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/edge-case-research-domain-security.yml
- group: other
  href: https://artifacts.apis.io/edge-case-research/privacy/edge-case-research-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/edge-case-research-privacy-policy.yml
created: '2026-08-04'
description: Edge Case Research (operating as "Edge Case", ecr.ai) is a Pittsburgh, Pennsylvania company founded in 2013 that provides functional safety engineering, risk management and safety-assurance software for autonomous and other "frontier technology" systems. Its DevSafeOps methodology carries safety through the whole product lifecycle — hazard identification in design, verified safety evidence in build, and continuous safety monitoring in operations — and its nLoop live-safety-case platform assembles evidence from design, simulation, test and field operations into an auditable, continuously updated safety case. The company works across aerospace and defense, automotive and autonomous trucking, space, oil and gas, and supply chain and logistics, and publishes the Open Autonomy Safety Case framework as SACM XML on GitHub. Edge Case publishes no public product API or OpenAPI; the only machine-readable surface reachable on its own host is the Wix-provided site MCP endpoint advertised
  in its llms.txt.
image: https://static.wixstatic.com/media/9347c4_84bea09e578d4f81b9a5a54b9ec29065%7Emv2.jpg/v1/fit/w_2500,h_1330,al_c/9347c4_84bea09e578d4f81b9a5a54b9ec29065%7Emv2.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at www.ecr.ai over HTTP; 9 tools listed.
  name: Edge Case Research MCP Server
  slug: edge-case-site-mcp
modified: '2026-08-04'
name: Edge Case Research
nav: Providers
network: true
overview: 'Edge Case Research is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Safety, Functional Safety, Autonomous Systems, and Robotics.


  Edge Case Research''s developer surface includes engineering blog, support, and 13 more developer resources.'
random_paper: 32
score:
  band: minimal
  composite: 11.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.13
      facet: regulatory
      mean: 15.1
      score: 7.6
      weight: 0.15
    base: 12.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.96
  coverage:
    artifact_dirs: 9
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 75.0
    operational_transparency: 4.8
  previous_composite: 11.0
  provenance:
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/edge-case-research/edge-case-research-2026-08-07T164729.png
security:
- kind: domain-security
  name: Edge Case Research Domain Security
  slug: edge-case-research-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: edge-case-research
tags:
- Company
- Safety
- Functional Safety
- Autonomous Systems
- Robotics
- Artificial Intelligence
- Aerospace and Defense
- Automotive
- Risk Management
- Assurance
- Space
- MCP
website: https://www.ecr.ai/
---
