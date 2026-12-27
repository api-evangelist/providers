---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: documented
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 10.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Squall Studio provides an AI video generation platform with an MCP documented at https://squallstudio.com/docs. No public OpenAPI spec was found; the docs are HTML rendered and not machine‑readable.
  name: Squall Studio API
  slug: squall-studio-api
artifact_total: 4
common:
- group: design
  href: https://artifacts.apis.io/squallstudio-com/conventions/squallstudio-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/squallstudio-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/squallstudio-com/conventions/squallstudio-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/squallstudio-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/squallstudio-com/authentication/squallstudio-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/squallstudio-com-authentication.yml
- group: agent
  href: https://artifacts.apis.io/squallstudio-com/mcp/squallstudio-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/squallstudio-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/squallstudio-com/hosts/squallstudio-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/squallstudio-com-hosts.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://squallstudio.com/docs/mcp/getting-started
- group: auth
  href: https://artifacts.apis.io/squallstudio-com/security/squallstudio-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/squallstudio-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://squallstudio.com/
- group: docs
  title: ''
  type: Documentation
  url: https://squallstudio.com/docs
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://squallstudio.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://squallstudio.com/terms
coverage:
  checked: '2026-11-25'
  detail: Documentation pages are HTML rendered with JavaScript and no machine‑readable OpenAPI spec was found.
  evidence:
  - status: 200
    url: https://squallstudio.com/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-25'
description: Squall Studio is an AI video generation platform that transforms ideas or scripts into complete cinematic videos. It creates characters, locations, scenes, and shots, while incorporating built-in copyright safeguards to ensure original creation. The service aims to streamline storytelling for film and series production, offering a user-friendly interface for creators to produce high-quality AI-driven video content.
layout: provider
mcp_servers:
- description: Remote MCP server at squallstudio.com.
  name: Squall Studio MCP Server
  slug: squallstudio-com-mcp-yml
modified: '2026-11-25'
name: Squall Studio
nav: Providers
network: true
overview: 'Squall Studio is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Video, Generation, Film, and Storytelling.


  Squall Studio''s developer surface includes authentication, getting-started guide, documentation, and 8 more developer resources.'
random_paper: 6
score:
  band: emerging
  composite: 15.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 15.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.29
  coverage:
    artifact_dirs: 9
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 56.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Squall Studio Authentication
  slug: squallstudio-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Squall Studio Domain Security
  slug: squallstudio-com-domain-security
  summary_line: TLSv1.3
slug: squallstudio-com
tags:
- Artificial Intelligence
- Video
- Generation
- Film
- Storytelling
website: https://squallstudio.com/
---
