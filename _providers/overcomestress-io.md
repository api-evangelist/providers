---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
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
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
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
  score: 11.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: HTTP API that serves Overcome Stress stress-recovery skill blocks and recovery trajectories to AI agents behind Lightning Network L402 paywalls. Free endpoints return server info, the skill catalog, s
  name: Overcome Stress L402 Skill Server API
  slug: l402-skill-server
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/overcomestress-io/plans/overcomestress-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/overcomestress-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/overcomestress-io/conventions/overcomestress-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/overcomestress-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/overcomestress-io/authentication/overcomestress-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/overcomestress-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/overcomestress-io/errors/overcomestress-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/overcomestress-io-error-codes.yml
- group: agent
  href: https://artifacts.apis.io/overcomestress-io/mcp/overcomestress-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/overcomestress-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/overcomestress-io/hosts/overcomestress-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/overcomestress-io-hosts.yml
- group: auth
  href: https://artifacts.apis.io/overcomestress-io/security/overcomestress-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/overcomestress-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://overcomestress.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/reitsmasieto-wq
created: '2026-12-25'
description: Overcome Stress (overcomestress.io) offers evidence-based stress recovery protocols for post-concussion, post-COVID, burnout and chronic stress, built for AI agents. Its MCP server (mcp.overcomestress.io, listed in the MCP registry as io.github.reitsmasieto-wq/overcome-stress) and L402 skill server sell skill blocks and recovery trajectories for pay-per-query Lightning Network micropayments in sats, with no accounts, API keys or signup. The open-source code is maintained on GitHub by Sieto Reitsma (reitsmasieto-wq).
image: https://avatars.githubusercontent.com/u/243210788?v=4
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.overcomestress.io over streamable HTTP; 5 tools listed.
  name: Overcome Stress MCP Server
  slug: overcome-stress-mcp-server
modified: '2026-12-25'
name: Overcome Stress
nav: Providers
network: true
overview: 'Overcome Stress is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Stress Management, Wellness, and MCP.


  Overcome Stress'' developer surface includes authentication and 8 more developer resources.'
plans:
- name: Overcome Stress Plans Pricing
  plan_count: 5
  slug: overcomestress-io-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 0
  name: Overcome Stress Rate Limits
  slug: overcomestress-io-rate-limits
score:
  band: emerging
  composite: 15.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.98
      facet: regulatory
      mean: 12.1
      score: 5.6
      weight: 0.15
    base: 16.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.76
  coverage:
    artifact_dirs: 14
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 68.3
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 5.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Overcome Stress Authentication
  slug: overcomestress-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Overcome Stress Domain Security
  slug: overcomestress-io-domain-security
  summary_line: no transport/DNS hardening detected
slug: overcomestress-io
tags:
- Company
- Health
- Stress Management
- Wellness
- MCP
- Lightning Network
- L402
- Micropayments
- AI Agents
website: https://overcomestress.io/
---
