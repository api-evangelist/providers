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
  type: Website
  url: https://kindor.co
- group: company
  title: ''
  type: Blog
  url: https://www.kindor.co/blog
- group: start
  title: ''
  type: SignUp
  url: https://www.kindor.co/setup
- group: start
  title: ''
  type: Login
  url: https://app.kindor.co/login
- group: operate
  title: ''
  type: Support
  url: mailto:info@kindor.co
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.kindor.co/política-de-privacidad
- group: agent
  href: https://artifacts.apis.io/kindor/mcp/kindor-mcp.yml
  title: Kindor.co Wix Site MCP
  type: MCPServer
  url: mcp/kindor-mcp.yml
- group: agent
  href: https://artifacts.apis.io/kindor/llms/kindor-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kindor-llms.txt
- group: auth
  href: https://artifacts.apis.io/kindor/security/kindor-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kindor-domain-security.yml
- group: other
  href: https://artifacts.apis.io/kindor/privacy/kindor-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kindor-privacy-policy.yml
created: '2026-07-17'
description: Kindor is a performance-intelligence platform for technology teams that turns engineering, project-management, finance, and HR activity into automated metrics, reports, and smart notifications. It integrates with tools like GitHub, Slack, Microsoft Teams, Notion, Google Calendar, and Google Meet to track DORA delivery metrics, resource allocation across initiatives, AI-tool adoption and ROI, and productivity anomalies, giving technology leaders real-time visibility and AI-generated summaries so they can align tech investments with business goals without manual reporting. Kindor claims outcomes such as lower tech operating costs, faster delivery, and less time spent on reporting. It is a 500 Global portfolio company; the public website is a Wix site that exposes a live Model Context Protocol (MCP) endpoint for agentic access, but Kindor publishes no first-party product API or developer portal.
image: https://static.wixstatic.com/media/1ffb47_aaa5346a6e2e403b83c1f08f0bdb4da2~mv2.png/v1/fill/w_2500,h_2500,al_c/1ffb47_aaa5346a6e2e403b83c1f08f0bdb4da2~mv2.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.kindor.co over HTTP; 10 tools listed.
  name: Kindor.co Wix Site MCP
  slug: kindor-co
modified: '2026-07-19'
name: Kindor
nav: Providers
network: true
overview: 'Kindor is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Engineering Intelligence, Developer Productivity, DORA Metrics, and Software Delivery.


  Kindor''s developer surface includes engineering blog, signup flow, support, and 7 more developer resources.'
random_paper: 7
score:
  band: minimal
  composite: 9.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.65
      facet: regulatory
      mean: 15.1
      score: 4.1
      weight: 0.15
    base: 11.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.4
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 58.3
    operational_transparency: 0.0
  previous_composite: 9.4
  provenance:
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kindor/kindor-2026-07-25T223807.png
security:
- kind: domain-security
  name: Kindor Domain Security
  slug: kindor-domain-security
  summary_line: TLSv1.3 · HSTS
slug: kindor
tags:
- Company
- Engineering Intelligence
- Developer Productivity
- DORA Metrics
- Software Delivery
- AI Adoption
- Analytics
- Reporting
website: https://kindor.co
---
