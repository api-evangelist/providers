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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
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
  score: 28.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/getellora-com/llms/getellora-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getellora-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/getellora-com/mcp/getellora-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/getellora-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/getellora-com/well-known/getellora-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getellora-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/getellora-com/hosts/getellora-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getellora-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/getellora-com/vendors/getellora-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getellora-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getellora.com/terms
- group: operate
  title: ''
  type: Support
  url: https://getellora.com/support
- group: auth
  title: ''
  type: Security
  url: https://getellora.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getellora.com/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://getellora.com/docs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/getellora
- group: auth
  href: https://artifacts.apis.io/getellora-com/security/getellora-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getellora-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getellora.com/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/getellora/agent-skills
coverage:
  checked: '2026-11-09'
  detail: Documentation pages exist but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found.
  evidence:
  - status: 200
    url: https://getellora.com/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-09'
description: Ellora is an AI‑powered editor that works inside ChatGPT, Claude, and Cursor. It reviews every finished draft against a voice profile built from your team’s own writing, then sends back fixes until the content passes. The service offers a free tier for individual users and integrates with popular AI chat tools to streamline editing and ensure consistent brand voice.
image: https://getellora.com/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.getellora.com requiring OAuth.
  name: Ellora MCP Server
  slug: getellora-com-mcp-yml
modified: '2026-11-09'
name: Ellora
nav: Providers
network: true
overview: 'Ellora is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Editing, Productivity, Software-as-a-Service, and Company.


  Ellora''s developer surface includes support, documentation, and 12 more developer resources.'
random_paper: 3
score:
  band: emerging
  composite: 15.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.63
      facet: regulatory
      mean: 15.1
      score: 19.3
      weight: 0.15
    base: 15.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.76
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.2
    discoverability: 58.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/getellora-com/getellora-com-2026-12-08T212040.png
security:
- kind: domain-security
  name: Ellora Domain Security
  slug: getellora-com-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: getellora-com-skill
  slug: getellora-com-skill
  url: https://artifacts.apis.io/getellora-com/skills/getellora-com-skill.md
slug: getellora-com
tags:
- Artificial Intelligence
- Editing
- Productivity
- Software-as-a-Service
- Company
website: https://getellora.com/
---
