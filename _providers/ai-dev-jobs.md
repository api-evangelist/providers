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
    agent_card: flavored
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
    mcp_server: verified
    mcp_tool_quality: half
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
  score: 11.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: AI/ML engineering job aggregator with REST, RSS, and MCP endpoints
  name: AI Dev Jobs
  slug: ai-dev-jobs
artifact_total: 4
common:
- group: other
  href: https://artifacts.apis.io/ai-dev-jobs/a2a/ai-dev-jobs-a2a.yml
  title: A2A Agent Card
  type: AgentCard
  url: a2a/ai-dev-jobs-a2a.yml
- group: auth
  href: https://artifacts.apis.io/ai-dev-jobs/security/ai-dev-jobs-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ai-dev-jobs-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ai-dev-jobs/security/ai-dev-jobs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ai-dev-jobs-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://aidevboard.com/feed.xml
- group: company
  title: ''
  type: Website
  url: https://aidevboard.com/openapi.yaml
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
- group: operate
  title: ''
  type: Support
  url: mailto:hello@aidevboard.com
created: '2026-05-28'
description: AI/ML engineering job aggregator with REST, RSS, and MCP endpoints
layout: provider
mcp_servers:
- description: Remote MCP server at aidevboard.com over HTTP; 20 tools listed.
  name: AI Dev Jobs MCP Server
  slug: ai-dev-jobs
modified: '2026-05-28'
name: AI Dev Jobs
nav: Providers
network: true
overview: 'AI Dev Jobs is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Job, Public APIs, A2A, and Job Board.


  AI Dev Jobs'' developer surface includes engineering blog, support, and 5 more developer resources.'
random_paper: 1
score:
  band: minimal
  composite: 8.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 9.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.9
  coverage:
    artifact_dirs: 8
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 46.7
    operational_transparency: 9.5
  previous_composite: 8.9
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ai-dev-jobs/ai-dev-jobs-2026-06-20T170624.png
security:
- kind: domain-security
  name: AI Dev Jobs Domain Security
  slug: ai-dev-jobs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: AI Dev Jobs Vulnerability Disclosure
  slug: ai-dev-jobs-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: ai-dev-jobs
tags:
- Job
- Public APIs
- A2A
- Job Board
website: https://aidevboard.com/openapi.yaml
---
