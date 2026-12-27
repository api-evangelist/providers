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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Model Context Protocol server (streamable HTTP, no sign-in, no API key) exposing the tools find_challenge, get_challenge_plan and start_group_board, so an AI assistant can pick a fixed-length c
  name: Tallyalong MCP Server
  slug: tallyalong-mcp
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/stumason-dev/plans/stumason-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/stumason-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/stumason-dev/conventions/stumason-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/stumason-dev-conventions.yml
- group: auth
  href: https://artifacts.apis.io/stumason-dev/authentication/stumason-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/stumason-dev-authentication.yml
- group: design
  href: https://artifacts.apis.io/stumason-dev/conformance/stumason-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/stumason-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/stumason-dev/llms/stumason-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/stumason-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/stumason-dev/mcp/stumason-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/stumason-dev-mcp.yml
- group: other
  href: https://artifacts.apis.io/stumason-dev/hosts/stumason-dev-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/stumason-dev-hosts.yml
- group: build
  href: https://artifacts.apis.io/stumason-dev/integrations/stumason-dev-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/stumason-dev-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/stumason-dev/vendors/stumason-dev-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/stumason-dev-vendors.yml
- group: auth
  href: https://artifacts.apis.io/stumason-dev/security/stumason-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stumason-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tallyalong.stumason.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://tallyalong.stumason.dev/assistants
- group: commercial
  title: ''
  type: Pricing
  url: https://tallyalong.stumason.dev/plus
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tallyalong.stumason.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tallyalong.stumason.dev/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://tallyalong.stumason.dev/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://tallyalong.stumason.dev/privacy
created: '2026-12-24'
description: Tallyalong is a free web tracker for fixed-length fitness, habit and savings challenges, run by STU MASON LTD (company number 17580619, England and Wales; the developer Stu Mason, stumason.dev). Users pick a ready-made challenge and a start date and get a dated tick chart they can tick off in the browser, print, or share as a group board, with no account required. Tallyalong publishes a remote, sign-in-free Model Context Protocol server at tallyalong.stumason.dev/mcp so Claude, ChatGPT and other AI assistants can find a challenge, build a dated challenge plan and start a shared group board, plus an llms.txt index of every challenge. An optional one-off Tallyalong Plus upgrade enlarges a single group board.
image: https://stumason.dev/og-image/default
layout: provider
mcp_servers:
- description: Remote MCP server at tallyalong.stumason.dev over streamable HTTP; 3 tools listed.
  name: Tallyalong MCP Server
  slug: tallyalong
modified: '2026-12-24'
name: Tallyalong
nav: Providers
network: true
overview: 'Tallyalong is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, MCP, Habit Tracking, Fitness, and Challenges.


  Tallyalong''s developer surface includes authentication, documentation, pricing, and 14 more developer resources.'
plans:
- name: Tallyalong Plans Pricing
  plan_count: 2
  slug: stumason-dev-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 0
  name: Tallyalong Rate Limits
  slug: stumason-dev-rate-limits
score:
  band: emerging
  composite: 24.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.73
      facet: regulatory
      mean: 17.9
      score: 29.4
      weight: 0.15
    base: 22.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.11
  coverage:
    artifact_dirs: 13
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 75.0
    operational_transparency: 0.0
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 29.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Tallyalong Authentication
  slug: stumason-dev-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Tallyalong Domain Security
  slug: stumason-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: stumason-dev
tags:
- Company
- MCP
- Habit Tracking
- Fitness
- Challenges
- Personal Finance
- AI Assistant
website: https://tallyalong.stumason.dev/
---
