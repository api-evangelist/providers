---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: flavored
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for My Privacy Agent services as described in the Learn documentation.
  name: My Privacy Agent API
  slug: my-privacy-agent-api
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/myprivacyagent-com/plans/myprivacyagent-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/myprivacyagent-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/myprivacyagent-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/myprivacyagent-com/authentication/myprivacyagent-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/myprivacyagent-com-authentication.yml
- group: agent
  href: https://artifacts.apis.io/myprivacyagent-com/llms/myprivacyagent-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/myprivacyagent-com-llms.txt
- group: other
  href: https://artifacts.apis.io/myprivacyagent-com/a2a/myprivacyagent-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/myprivacyagent-com-a2a.yml
- group: build
  href: https://artifacts.apis.io/myprivacyagent-com/mcp/myprivacyagent-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/myprivacyagent-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/myprivacyagent-com/mcp/myprivacyagent-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/myprivacyagent-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/myprivacyagent-com/well-known/myprivacyagent-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/myprivacyagent-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/myprivacyagent-com/hosts/myprivacyagent-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/myprivacyagent-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/myprivacyagent-com/vendors/myprivacyagent-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/myprivacyagent-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://myprivacyagent.com/terms
- group: operate
  title: ''
  type: Support
  url: https://myprivacyagent.com/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://myprivacyagent.com/privacy
- group: docs
  title: ''
  type: APIReference
  url: https://myprivacyagent.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/myprivacyagent-com/security/myprivacyagent-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/myprivacyagent-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://myprivacyagent.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://myprivacyagent.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://myprivacyagent.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://myprivacyagent.com/learn
coverage:
  checked: '2026-11-18'
  detail: Learn page provides only HTML documentation with no machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://myprivacyagent.com/learn
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-18'
description: My Privacy Agent helps individuals discover and remove personal information that appears publicly online. The service scans for exposed addresses, phone numbers, and email listings, provides evidence, and assists with official removal requests, offering a clear next step for privacy protection.
image: https://myprivacyagent.com/brand/mpa-og.png
layout: provider
mcp_servers:
- description: Remote MCP server at myprivacyagent.com requiring OAuth.
  name: My Privacy Agent MCP Server
  slug: myprivacyagent-com-mcp-yml
modified: '2026-11-18'
name: My Privacy Agent
nav: Providers
network: true
overview: 'My Privacy Agent is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Personal Information Removal and Data Broker Opt‑out.


  My Privacy Agent''s developer surface includes authentication, support, API reference, pricing, engineering blog, documentation, and 13 more developer resources.'
plans:
- name: My Privacy Agent Plans Pricing
  plan_count: 2
  slug: myprivacyagent-com-plans-pricing
random_paper: 7
score:
  band: emerging
  composite: 21.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 21.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.69
  coverage:
    artifact_dirs: 13
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 36.6
    discoverability: 58.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.7
  provenance:
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: My Privacy Agent Authentication
  slug: myprivacyagent-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: My Privacy Agent Domain Security
  slug: myprivacyagent-com-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 1
skills:
- name: myprivacyagent-com-public-api-skill
  slug: myprivacyagent-com-public-api-skill
  url: https://artifacts.apis.io/myprivacyagent-com/skills/myprivacyagent-com-public-api-skill.md
slug: myprivacyagent-com
tags:
- Personal Information Removal
- Data Broker Opt‑out
website: https://myprivacyagent.com/
---
