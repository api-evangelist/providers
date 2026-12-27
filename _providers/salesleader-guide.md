---
access_model:
  confidence: low
  label: Paid · Requires approval
  onboarding: approval
  pricing: paid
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
    agent_skills: documented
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
  score: 6.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public read‑only REST twins for the SalesLeader writers' desk roster and generated magazine pieces.
  name: SalesLeader Writers Desk API
  slug: salesleader-writers-desk-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/salesleader-guide/plans/salesleader-guide-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/salesleader-guide-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/salesleader-guide/vocabulary/salesleader-guide-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/salesleader-guide-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/salesleader-guide/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/salesleader-guide/conformance/salesleader-guide-conformance.yml
  title: ''
  type: Conformance
  url: conformance/salesleader-guide-conformance.yml
- group: agent
  href: https://artifacts.apis.io/salesleader-guide/llms/salesleader-guide-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/salesleader-guide-llms.txt
- group: agent
  href: https://artifacts.apis.io/salesleader-guide/mcp/salesleader-guide-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/salesleader-guide-mcp.yml
- group: other
  href: https://artifacts.apis.io/salesleader-guide/hosts/salesleader-guide-hosts.yml
  title: ''
  type: Hosts
  url: hosts/salesleader-guide-hosts.yml
- group: other
  href: https://artifacts.apis.io/salesleader-guide/vendors/salesleader-guide-vendors.yml
  title: ''
  type: Vendors
  url: vendors/salesleader-guide-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://salesleader.guide/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://salesleader.guide/guides
- group: auth
  href: https://artifacts.apis.io/salesleader-guide/security/salesleader-guide-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/salesleader-guide-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://salesleader.guide/
created: '2026-11-23'
description: SalesLeader provides a curated collection of sales leadership guides and resources. Operated by Bicycle LLC in Pittsburgh, Pennsylvania, the site offers free guides on topics such as high‑performing sales teams, B2B account executive strategies, advanced sales management, data‑driven marketing, SaaS sales organization blueprints, and coaching salespeople. The content is presented without requiring user accounts, and the platform stores minimal browser‑only preferences. It aims to help sales professionals improve performance through practical, research‑backed advice.
layout: provider
mcp_servers:
- description: Remote MCP server at salesleader.guide.
  name: SalesLeader MCP Server
  slug: salesleader-guide-mcp-yml
modified: '2026-11-23'
name: SalesLeader
nav: Providers
network: true
overview: 'SalesLeader is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Sales, Leadership, Guides, B2B, and Software-as-a-Service.


  SalesLeader''s developer surface includes documentation and 11 more developer resources.'
plans:
- name: SalesLeader Plans Pricing
  plan_count: 3
  slug: salesleader-guide-plans-pricing
random_paper: 8
score:
  band: emerging
  composite: 15.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.13
      facet: regulatory
      mean: 15.1
      score: 7.6
      weight: 0.15
    base: 16.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.18
  coverage:
    artifact_dirs: 14
    catalog_earned: 48.3
    catalog_earned_first_party: 12.0
    catalog_gap: 66.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 8.3
    contract_quality: 0.0
    developer_ergonomics: 10.9
    discoverability: 71.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.2
  provenance:
    conformance: derived
    mcp: first-party
    skills: unknown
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
security:
- kind: domain-security
  name: SalesLeader Domain Security
  slug: salesleader-guide-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 1
skills:
- name: writers-list
  slug: salesleader-guide-writers-list
  url: https://artifacts.apis.io/salesleader-guide/skills/salesleader-guide-writers-list.md
slug: salesleader-guide
tags:
- Sales
- Leadership
- Guides
- B2B
- Software-as-a-Service
website: https://salesleader.guide/
---
