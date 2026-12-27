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
    agent_skills: verified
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: SuperAgent is an open-source framework for building and deploying AI agents with APIs.
  name: SuperAgent
  slug: superagent
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/superagent/plans/superagent-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/superagent-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/superagent/rate-limits/superagent-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/superagent-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/superagent/finops/superagent-finops.yml
  title: ''
  type: FinOps
  url: finops/superagent-finops.yml
- group: auth
  href: https://artifacts.apis.io/superagent/security/superagent-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/superagent-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/superagent-ai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/superagent-sh
- group: company
  title: ''
  type: Website
  url: https://www.superagent.sh
- group: docs
  title: ''
  type: Documentation
  url: https://docs.superagent.sh
- group: company
  title: ''
  type: Blog
  url: https://superagent.sh/blog
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/superagent-ai/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/superagent-ai/brin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/superagent-ai/grok-cli
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/superagent-ai/zzboard
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/superagent-ai/superagent-github
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/superagent-ai/openmetal
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/superagent-ai/cursor-plugin
created: '2026-03-27'
description: SuperAgent is an open-source framework for building and deploying AI agents with APIs.
finops:
- has_sources: false
  method: generated
  name: SuperAgent Finops
  primary_unit: request
  service_category: API
  slug: superagent-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/superagent.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.superagent.sh over HTTP.
  name: SuperAgent MCP Server
  slug: superagent
modified: '2026-03-27'
name: SuperAgent
nav: Providers
network: true
overview: 'SuperAgent is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include AI Agents and AI Automation.


  SuperAgent''s developer surface includes documentation, engineering blog, and 14 more developer resources.'
plans:
- name: SuperAgent Plans Pricing
  plan_count: 3
  slug: superagent-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 5
  name: SuperAgent Rate Limits
  slug: superagent-rate-limits
score:
  band: minimal
  composite: 7.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 9.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.78
  coverage:
    artifact_dirs: 10
    catalog_earned: 28.0
    catalog_earned_first_party: 0.0
    catalog_gap: 87.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 8.6
    discoverability: 50.0
    operational_transparency: 11.9
  previous_composite: 7.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/superagent/superagent-2026-06-20T194706.png
security:
- kind: domain-security
  name: SuperAgent Domain Security
  slug: superagent-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: superagent
tags:
- AI Agents
- AI Automation
website: https://www.superagent.sh
---
