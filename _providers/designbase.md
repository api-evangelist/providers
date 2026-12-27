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
    cli: half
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
    mcp_server: false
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
  score: 5.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: build
  href: https://artifacts.apis.io/designbase/cli/designbase-cli.yml
  title: ''
  type: CLI
  url: cli/designbase-cli.yml
- group: agent
  href: https://artifacts.apis.io/designbase/llms/designbase-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/designbase-llms.txt
- group: other
  href: https://artifacts.apis.io/designbase/hosts/designbase-hosts.yml
  title: ''
  type: Hosts
  url: hosts/designbase-hosts.yml
- group: build
  href: https://artifacts.apis.io/designbase/integrations/designbase-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/designbase-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/designbase/vendors/designbase-vendors.yml
  title: ''
  type: Vendors
  url: vendors/designbase-vendors.yml
- group: auth
  href: https://artifacts.apis.io/designbase/security/designbase-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/designbase-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://designbase.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://designbase.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://designbase.com/privacy
created: '2026-12-15'
description: Designbase, built by Fabrikant Tech, Inc. and backed by Y Combinator, is a visual design environment built on top of a team's real product codebase. It captures product patterns, rules, design tokens, components and design decisions once, then gives every designer, engineer and AI agent (such as Claude, Codex, Cursor, Gemini CLI, OpenCode and GitHub Copilot) the same product context, with an MCP connection advertised on its site. The desktop app targets macOS, Windows and Linux and is listed as 'Download Soon'; no public API documentation is published.
image: https://designbase.com/apple-icon.png
layout: provider
modified: '2026-12-15'
name: Designbase
nav: Providers
network: true
overview: 'Designbase is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Design Systems, Design to Code, AI Agents, and Agent Context.


  Designbase''s developer surface includes CLI and 8 more developer resources.'
plans:
- name: Designbase Plans Pricing
  plan_count: 0
  slug: designbase-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 0
  name: Designbase Rate Limits
  slug: designbase-rate-limits
score:
  band: minimal
  composite: 9.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.94
      facet: regulatory
      mean: 15.1
      score: 8.8
      weight: 0.15
    base: 10.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.86
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.9
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Designbase Domain Security
  slug: designbase-domain-security
  summary_line: TLSv1.3
slug: designbase
tags:
- Company
- Design Systems
- Design to Code
- AI Agents
- Agent Context
- Design Tokens
- MCP
- Developer Tools
website: https://designbase.com/
---
