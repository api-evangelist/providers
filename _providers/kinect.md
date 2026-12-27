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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: platform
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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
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
  score: 6.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/kinect/security/kinect-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kinect-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.trykinect.ai
- group: company
  title: ''
  type: About
  url: https://trykinect.ai/about
- group: company
  title: ''
  type: Blog
  url: https://trykinect.ai/blog
- group: operate
  title: ''
  type: Support
  url: https://trykinect.ai/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://trykinect.ai/legal/privacy
- group: agent
  href: https://artifacts.apis.io/kinect/llms/kinect-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kinect-llms.txt
- group: agent
  href: https://artifacts.apis.io/kinect/well-known/kinect-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kinect-well-known.yml
- group: agent
  href: https://artifacts.apis.io/kinect/mcp/kinect-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/kinect-mcp.yml
- group: agent
  href: https://artifacts.apis.io/kinect/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/kinect/privacy/kinect-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kinect-privacy-policy.yml
created: '2026-07-17'
description: 'Kinect (Kinect AI, Inc.) is an AI revenue platform for direct-to-consumer brands, built around two products that share one brand intelligence: an AI sales rep that converses with shoppers on a brand''s own site — grounded in the full catalog, policies, and reviews, selling in the brand''s voice and guiding each visitor to the right product — and an agent-ready storefront that makes the brand legible and buyable to external AI (ChatGPT, Perplexity, Gemini, and emerging buyer agents). Kinect exposes its brand-agent surface through the open Universal Commerce Protocol (UCP) at /.well-known/ucp, advertising an MCP shopping service with catalog search and lookup capabilities, and maintains agent-native discovery documents (llms.txt, agents.md, ai-instructions). The company is white-glove and same-day to onboard, measures every deployment behind an A/B split, and is a Y Combinator company (P26) headquartered in San Francisco. Founded by Kratik Agrawal (CEO) and Varun Kandula (CTO).'
image: https://trykinect.ai/opengraph-image
layout: provider
mcp_servers:
- description: Remote MCP server at www.trykinect.ai; 2 tools listed.
  name: Kinect MCP Server
  slug: kinect-ucp-shopping
modified: '2026-09-16'
name: Kinect
nav: Providers
network: true
overview: 'Kinect is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, E-Commerce, Agentic Commerce, and Conversational Commerce.


  Kinect''s developer surface includes engineering blog, support, and 9 more developer resources.'
random_paper: 38
score:
  band: minimal
  composite: 10.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.13
      facet: regulatory
      mean: 15.1
      score: 7.6
      weight: 0.15
    base: 11.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.07
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 14.0
    discoverability: 58.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 10.1
  provenance:
    mcp: first-party
    skills: first-party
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
screenshot: https://apis.io/screenshots/kinect/kinect-2026-08-07T171230.png
security:
- kind: domain-security
  name: Kinect Domain Security
  slug: kinect-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: kinect
tags:
- Company
- Artificial Intelligence
- E-Commerce
- Agentic Commerce
- Conversational Commerce
- Brand Agents
- Consumer
- Shopify
- LLM
- Universal Commerce Protocol
- Direct to Consumer
website: https://www.trykinect.ai
---
