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
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 26.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Provides access to Motion Reference video library and AI agent integration via MCP.
  name: Motion Reference API
  slug: motion-reference-api
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/motionreference-com/llms/motionreference-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/motionreference-com-llms.txt
- group: build
  href: https://artifacts.apis.io/motionreference-com/mcp/motionreference-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/motionreference-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/motionreference-com/mcp/motionreference-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/motionreference-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/motionreference-com/well-known/motionreference-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/motionreference-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/motionreference-com/hosts/motionreference-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/motionreference-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/motionreference-com/vendors/motionreference-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/motionreference-com-vendors.yml
- group: docs
  title: ''
  type: APIReference
  url: https://motionreference.com/reference/7155e881-a46c-4d2d-935c-9a6186ddccf6
- group: start
  title: ''
  type: GettingStarted
  url: https://motionreference.com/connect
- group: auth
  href: https://artifacts.apis.io/motionreference-com/security/motionreference-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/motionreference-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://motionreference.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://motionreference.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://motionreference.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://motionreference.com/blog
- group: company
  title: ''
  type: About
  url: https://motionreference.com/about
coverage:
  checked: '2026-11-18'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found despite probing API and docs hosts.
  evidence:
  - status: 0
    url: https://api.motionreference.com/openapi.json
  - status: 200
    url: https://motionreference.com/reference/7155e881-a46c-4d2d-935c-9a6186ddccf6
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-18'
description: Motion Reference curates a library of standout marketing videos, including product launches, explainers, ads and campaigns. Videos are tagged by medium, style, structure, technique, pace and audio, enabling users to search by intent and study how each video works. The platform also offers AI agent integration via MCP, allowing automated analysis and recommendation of video content.
image: https://motionreference.com/social.png
layout: provider
mcp_servers:
- description: Remote MCP server at motionreference.com.
  name: Motion Reference MCP Server
  slug: motionreference-com-mcp-yml
modified: '2026-11-18'
name: Motion Reference
nav: Providers
network: true
overview: 'Motion Reference is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketing, Video, Design, and Artificial Intelligence.


  Motion Reference''s developer surface includes API reference, getting-started guide, engineering blog, and 11 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 14.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 14.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.95
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.0
  provenance:
    mcp: unknown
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
- kind: domain-security
  name: Motion Reference Domain Security
  slug: motionreference-com-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 1
skills:
- name: motion-reference
  slug: motionreference-com-motion-reference-skill
  url: https://artifacts.apis.io/motionreference-com/skills/motionreference-com-motion-reference-skill.md
slug: motionreference-com
tags:
- Company
- Marketing
- Video
- Design
- Artificial Intelligence
website: https://motionreference.com/
---
