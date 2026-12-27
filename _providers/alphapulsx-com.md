---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    idempotency: derived
    markdown_negotiation: na
    mcp_registry_listing: hosted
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 7.9
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: 'Remote MCP server for IDEpilots: fetch a vetted startup idea (optionally filtered by category or ranked for a founder archetype), expand it into its full assessment (pain evidence, market gap, busines'
  name: IDEpilots MCP Server
  slug: idepilots-mcp
- description: 'Remote MCP server for Paperboi''s daily chart game: get today''s real historical chart setup, take a long or short call and receive a Process Score grade, and learn how streaks and the Academy work. Ano'
  name: Paperboi MCP Server
  slug: paperboi-mcp
- description: 'Remote MCP server for Story Time: list story worlds and titles, get a complete bedtime story by age band and world, or a surprise story, optionally personalised with a child''s first name. Read-only an'
  name: Story Time MCP Server
  slug: storytime-mcp
- description: 'Remote MCP server for Meter training calculators: heart-rate zones, pace and finish-time conversion, training unit conversion, elevation/grade/VAM helpers, and product information. Read-only, stateles'
  name: Meter MCP Server
  slug: meter-mcp
artifact_total: 11
common:
- group: commercial
  href: https://artifacts.apis.io/alphapulsx-com/plans/alphapulsx-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/alphapulsx-com-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/alphapulsx-com/changelog/alphapulsx-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/alphapulsx-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/alphapulsx-com/conventions/alphapulsx-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/alphapulsx-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/alphapulsx-com/conventions/alphapulsx-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/alphapulsx-com-conventions.yml
- group: agent
  href: https://artifacts.apis.io/alphapulsx-com/llms/alphapulsx-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/alphapulsx-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/alphapulsx-com/llms/alphapulsx-com-studio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/alphapulsx-com-studio-llms.txt
- group: build
  href: https://artifacts.apis.io/alphapulsx-com/mcp/alphapulsx-com-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/alphapulsx-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/alphapulsx-com/mcp/alphapulsx-com-idepilots-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/alphapulsx-com-idepilots-mcp.yml
- group: other
  href: https://artifacts.apis.io/alphapulsx-com/hosts/alphapulsx-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/alphapulsx-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/alphapulsx-com/integrations/alphapulsx-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/alphapulsx-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/alphapulsx-com/vendors/alphapulsx-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/alphapulsx-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/alphapulsx-com/security/alphapulsx-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/alphapulsx-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://alphapulsx.com/
- group: company
  title: ''
  type: Blog
  url: https://www.alphapulsx.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.alphapulsx.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.alphapulsx.com/terms
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@alphapulsx
- group: commercial
  title: ''
  type: Pricing
  url: https://www.alphapulsx.com/llms.txt
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.alphapulsx.com/privacy
created: '2026-12-24'
description: 'alphapulsx is an independent app studio based in British Columbia, Canada, building small consumer apps: IDEpilots (one researched, vetted startup idea every morning matched to a founder archetype, with a paid Builder Kit), Paperboi (a free daily stock-chart paper-trading game), Story Time (personalised bedtime stories for children) and Meter (a private, on-device training log that connects to Garmin). Each app is exposed to AI agents through a free, anonymous, read-oriented remote MCP server (Streamable HTTP) hosted on Cloudflare Workers and registered in the official MCP registry under com.alphapulsx/*. The studio publishes llms.txt files for agents but no REST/OpenAPI contract.'
image: https://www.alphapulsx.com/favicon-180.png
layout: provider
mcp_servers:
- description: Remote MCP server at idepilots-mcp.alphapulsx.workers.dev over streamable HTTP; 3 tools listed.
  name: IDEpilots — Vetted Startup Ideas
  slug: idepilots-mcp
- description: Remote MCP server at paperboi-mcp.alphapulsx.workers.dev over streamable HTTP; 3 tools listed.
  name: Paperboi — Daily Chart Game
  slug: paperboi-mcp
- description: Remote MCP server at storytime-mcp.alphapulsx.workers.dev over streamable HTTP; 3 tools listed.
  name: Story Time — Bedtime Stories
  slug: storytime-mcp
- description: Remote MCP server at meter-mcp.alphapulsx.workers.dev over streamable HTTP; 5 tools listed.
  name: Meter — Training Calculators
  slug: meter-mcp
modified: '2026-12-24'
name: alphapulsx
nav: Providers
network: true
overview: 'alphapulsx is listed with 4 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, MCP, Startup Ideas, Consumer App, and Education.


  alphapulsx''s developer surface includes changelog, engineering blog, YouTube channel, pricing, and 15 more developer resources.'
plans:
- name: alphapulsx Plans Pricing
  plan_count: 7
  slug: alphapulsx-com-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 0
  name: alphapulsx Rate Limits
  slug: alphapulsx-com-rate-limits
score:
  band: emerging
  composite: 21.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.09
      facet: regulatory
      mean: 18.4
      score: 11.1
      weight: 0.15
    base: 22.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.3
  coverage:
    artifact_dirs: 12
    catalog_earned: 52.0
    catalog_earned_first_party: 12.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 80.0
    operational_transparency: 14.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 11.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: alphapulsx Domain Security
  slug: alphapulsx-com-domain-security
  summary_line: TLSv1.3
slug: alphapulsx-com
tags:
- Company
- MCP
- Startup Ideas
- Consumer App
- Education
- Fitness
- Children
- Games
- AI Agents
website: https://alphapulsx.com/
---
