---
access_model:
  confidence: low
  gated_conflict: 'x-api-posture: private but 1 published API entry'
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: documented
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: One REST API across the revenue surface — contacts, companies, campaigns and events — plus SDKs, a CLI and an MCP server. Preview access; a workspace endpoint is issued on request.
  name: graph8 Build API
  slug: graph8-build-api
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/graph8/security/graph8-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/graph8-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://graph8.com/insights/
- group: company
  title: ''
  type: Website
  url: https://graph8.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://graph8.com/build/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.graph8.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://graph8.com/pricing
- group: agent
  title: ''
  type: LlmsText
  url: https://graph8.com/llms.txt
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.graph8.com/llms.txt
- group: commercial
  href: https://artifacts.apis.io/graph8/plans/graph8-plans.yml
  title: ''
  type: Plans
  url: plans/graph8-plans.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://graph8.com/build/status
- group: operate
  title: ''
  type: ChangeLog
  url: https://graph8.com/build/changelog
created: '2026-08-03'
description: 'graph8 is an autonomous revenue system — an AI-native B2B sales platform that finds buyers, launches campaigns, runs conversations and builds pipeline against a single buyer graph. It spans buyer and intent data (a claimed 700M contacts and 100M companies), signals, a campaign studio, named agents, CRM and pipeline reporting, a built-in CDP with 500+ connectors, and a desktop companion. It is one of four brands under one company: graph8 the platform, graph8 build the developer platform, CIENCE the SDR and GTM services arm, and Tenbound the research magazine and community. The developer surface at graph8.com/build is documented across six areas — REST API, SDKs, CLI, MCP, React components and infrastructure — but is in preview: at the time of profiling no OpenAPI and no MCP endpoint were publicly fetchable, and a workspace endpoint is issued on request rather than self-serve.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/graph8.png
layout: provider
mcp_servers:
- description: ''
  name: graph8 MCP Server
  slug: https-docs-graph8-com-developers-mcp
- description: Remote MCP server at be.graph8.com over HTTP.
  name: graph8 MCP Server
  slug: graph8
modified: '2026-10-06'
name: graph8
nav: Providers
network: true
overview: 'graph8 is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Sales, Revenue, Business Intelligence, Contacts, and Companies.


  graph8''s developer surface includes engineering blog, documentation, pricing, changelog, and 7 more developer resources.'
plans:
- name: graph8 Plans
  plan_count: 0
  slug: graph8-plans
random_paper: 26
score:
  band: thin
  composite: 26.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.72
      facet: regulatory
      mean: 15.1
      score: 10.3
      weight: 0.15
    base: 27.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.86
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 55.8
    discoverability: 73.3
    operational_transparency: 40.5
  previous_composite: 26.9
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/graph8/graph8-2026-08-07T165820.png
security:
- kind: domain-security
  name: graph8 Domain Security
  slug: graph8-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: graph8
tags:
- Sales
- Revenue
- Business Intelligence
- Contacts
- Companies
- Signals
- Intents
- Agents
- Artificial Intelligence
- Campaigns
- CRM
- Data Pipeline
- MCP
website: https://graph8.com
---
