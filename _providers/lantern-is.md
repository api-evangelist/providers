---
access_model:
  confidence: low
  label: Paid (free trial)
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: true
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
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
  score: 28.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Lantern Agentic Access
  operation_count: 3
  slug: lantern-is-agentic-access
  summary_line: 3 operations · 1 acting
api_count: 1
apis:
- description: Unauthenticated public endpoints for the Lantern AI Visibility platform.
  name: Lantern Public API
  slug: lantern-public-api
artifact_total: 8
common:
- group: agent
  href: https://artifacts.apis.io/lantern-is/agentic-access/lantern-is-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lantern-is-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/lantern-is/plans/lantern-is-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lantern-is-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/lantern-is/rules/lantern-is-rules.yml
  title: ''
  type: Spectral
  url: rules/lantern-is-rules.yml
- group: agent
  href: https://artifacts.apis.io/lantern-is/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/lantern-is/changelog/lantern-is-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/lantern-is-changelog.yml
- group: auth
  href: https://artifacts.apis.io/lantern-is/security/lantern-is-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/lantern-is-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/lantern-is/conformance/lantern-is-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lantern-is-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lantern-is/llms/lantern-is-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lantern-is-llms.txt
- group: other
  href: https://artifacts.apis.io/lantern-is/a2a/lantern-is-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/lantern-is-a2a.yml
- group: agent
  href: https://artifacts.apis.io/lantern-is/mcp/lantern-is-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/lantern-is-mcp.yml
- group: auth
  href: https://artifacts.apis.io/lantern-is/well-known/lantern-is-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lantern-is-security.txt
- group: agent
  href: https://artifacts.apis.io/lantern-is/well-known/lantern-is-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lantern-is-well-known.yml
- group: other
  href: https://artifacts.apis.io/lantern-is/hosts/lantern-is-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lantern-is-hosts.yml
- group: other
  href: https://artifacts.apis.io/lantern-is/vendors/lantern-is-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lantern-is-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lantern.is/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lantern.is/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://lantern.is/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://lantern.is/press
- group: operate
  title: ''
  type: ChangeLog
  url: https://lantern.is/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.lantern.is/help/referrals/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://docs.lantern.is/
- group: auth
  href: https://artifacts.apis.io/lantern-is/security/lantern-is-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/lantern-is-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/lantern-is/security/lantern-is-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lantern-is-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lantern.is/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.lantern.is/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.lantern.is/.well-known/skills/index.json
created: '2026-11-14'
description: Lantern is an AI‑native marketing platform that helps ecommerce brands increase visibility in AI‑driven search assistants. It connects to store data from Shopify, BigCommerce, WooCommerce and other platforms, analyzes how products appear in AI answers, and provides tools to improve rankings, generate content, and boost revenue. The service offers a free trial, detailed analytics, and a suite of AI‑powered prompts to optimize product listings for ChatGPT, Gemini, Claude and other assistants. Founded by former DTC operators, Lantern leverages years of experience at Amazon to deliver actionable AI insights for online retailers.
image: https://lantern.is/og-image-v2.png
layout: provider
mcp_servers:
- description: Remote MCP server at agent.lantern.is requiring OAuth.
  name: Lantern MCP Server
  slug: lantern-is-mcp-yml
modified: '2026-11-14'
name: Lantern
nav: Providers
network: true
overview: 'Lantern is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Marketing, E-Commerce, and Analytics.


  The Lantern catalog on APIs.io includes 1 Spectral governance ruleset.


  Lantern''s developer surface includes changelog, pricing, getting-started guide, documentation, and 22 more developer resources.'
plans:
- name: Lantern Plans Pricing
  plan_count: 1
  slug: lantern-is-plans-pricing
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Lantern API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: lantern-is-rules
score:
  band: thin
  composite: 28.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.91
      facet: regulatory
      mean: 15.1
      score: 27.8
      weight: 0.15
    base: 27.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.91
  coverage:
    artifact_dirs: 18
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 22.7
    discoverability: 86.7
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.9
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lantern-is/lantern-is-2026-12-08T223928.png
security:
- kind: domain-security
  name: Lantern Domain Security
  slug: lantern-is-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Lantern Vulnerability Disclosure
  slug: lantern-is-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: lantern-is-analyze-website
  slug: lantern-is-analyze-website
  url: https://artifacts.apis.io/lantern-is/skills/lantern-is-analyze-website.md
slug: lantern-is
tags:
- Company
- Artificial Intelligence
- Marketing
- E-Commerce
- Analytics
website: https://lantern.is/
---
