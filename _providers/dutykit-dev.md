---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: flavored
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: open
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
  score: 14.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Remote MCP server (Streamable HTTP, no account) exposing tools that return EU business obligations with legal sources for Germany, Luxembourg and the EU, and that pre-check German invoices, marketing '
  name: DutyKit MCP Server
  slug: dutykit-mcp-server
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/dutykit-dev/rate-limits/dutykit-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dutykit-dev-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/dutykit-dev/plans/dutykit-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dutykit-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/dutykit-dev/conventions/dutykit-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/dutykit-dev-conventions.yml
- group: auth
  href: https://artifacts.apis.io/dutykit-dev/security/dutykit-dev-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/dutykit-dev-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/dutykit-dev/lifecycle/dutykit-dev-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/dutykit-dev-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/dutykit-dev/llms/dutykit-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dutykit-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/dutykit-dev/a2a/dutykit-dev-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/dutykit-dev-a2a.yml
- group: agent
  href: https://artifacts.apis.io/dutykit-dev/mcp/dutykit-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/dutykit-dev-mcp.yml
- group: auth
  href: https://artifacts.apis.io/dutykit-dev/well-known/dutykit-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/dutykit-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/dutykit-dev/well-known/dutykit-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dutykit-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/dutykit-dev/hosts/dutykit-dev-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/dutykit-dev-hosts.yml
- group: build
  href: https://artifacts.apis.io/dutykit-dev/integrations/dutykit-dev-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/dutykit-dev-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/dutykit-dev/security/dutykit-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/dutykit-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/dutykit-dev/security/dutykit-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dutykit-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dutykit.dev/
- group: company
  title: ''
  type: Blog
  url: https://dutykit.dev/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/renschrder-stack
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/renschrder-stack/dutykit
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dutykit.dev/datenschutz.html
- group: commercial
  title: ''
  type: LegalNotice
  url: https://dutykit.dev/impressum.html
- group: operate
  title: ''
  type: Support
  url: mailto:hallo@dutykit.dev
created: '2026-12-24'
description: DutyKit is a free, public-beta remote MCP server (Streamable HTTP, no account needed) that lets AI agents look up EU business obligations for Germany, Luxembourg and the EU, each with its legal basis, source URL and check date, and pre-check actions before taking them - German invoice mandatory fields (§ 14 UStG), marketing email/call consent (§ 7 UWG), AI disclosure wording under AI Act Art. 50 and live EU VAT ID checks via VIES. It is run by René Schröder from Beaufort, Luxembourg, is MIT-licensed open source, and states it is not legal advice.
image: https://dutykit.dev/og.png
layout: provider
mcp_servers:
- description: Official hosted DutyKit MCP server (public beta). Tool list captured from a live tools/list call to the endpoint the provider advertises in https://dutykit.dev/llms.txt.
  name: DutyKit MCP Server
  slug: dutykit
modified: '2026-12-24'
name: DutyKit
nav: Providers
network: true
overview: 'DutyKit is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, MCP, AI Agents, Compliance, and EU.


  DutyKit''s developer surface includes engineering blog, support, and 19 more developer resources.'
plans:
- name: DutyKit Plans Pricing
  plan_count: 1
  slug: dutykit-dev-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 1
  name: DutyKit Rate Limits
  slug: dutykit-dev-rate-limits
score:
  band: emerging
  composite: 19.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.29
      facet: regulatory
      mean: 15.1
      score: 17.0
      weight: 0.15
    base: 19.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.61
  coverage:
    artifact_dirs: 16
    catalog_earned: 53.0
    catalog_earned_first_party: 16.0
    catalog_gap: 62.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 85.0
    operational_transparency: 33.3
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: DutyKit Authentication
  slug: dutykit-dev-authentication
  summary_line: none · 1 scheme
- kind: domain-security
  name: DutyKit Domain Security
  slug: dutykit-dev-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: DutyKit Vulnerability Disclosure
  slug: dutykit-dev-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: dutykit-dev
tags:
- Company
- MCP
- AI Agents
- Compliance
- EU
- Germany
- Luxembourg
- Invoicing
- VAT
- AI Act
website: https://dutykit.dev/
---
