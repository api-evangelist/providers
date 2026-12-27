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
    agent_card: false
    agent_skills: false
    agentic_access: derived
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
    idempotency: documented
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 26.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Postey Agentic Access
  operation_count: 4
  slug: postey-ai-agentic-access
  summary_line: 4 operations
api_count: 1
apis:
- description: Guides to writing a post once, reshaping it for each network, scheduling, permissions and analytics in Postey.
  name: Postey API
  slug: postey-api
artifact_total: 8
common:
- group: agent
  href: https://artifacts.apis.io/postey-ai/agentic-access/postey-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/postey-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/postey-ai/plans/postey-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/postey-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/postey-ai/rules/postey-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/postey-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/postey-ai/conventions/postey-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/postey-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/postey-ai/conventions/postey-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/postey-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/postey-ai/security/postey-ai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/postey-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/postey-ai/authentication/postey-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/postey-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/postey-ai/conformance/postey-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/postey-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/postey-ai/llms/postey-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/postey-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/postey-ai/mcp/postey-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/postey-ai-mcp.yml
- group: auth
  href: https://artifacts.apis.io/postey-ai/well-known/postey-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/postey-ai-security.txt
- group: auth
  href: https://artifacts.apis.io/postey-ai/well-known/postey-ai-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/postey-ai-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/postey-ai/well-known/postey-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/postey-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/postey-ai/hosts/postey-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/postey-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/postey-ai/vendors/postey-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/postey-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://postey.ai/policies/terms
- group: operate
  title: ''
  type: Support
  url: https://postey.ai/policies/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://postey.ai/policies/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://postey.ai/pricing
- group: start
  title: ''
  type: Login
  url: https://app.postey.ai/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.postey.ai/
- group: company
  title: ''
  type: Blog
  url: https://postey.ai/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://postey.ai/mcp
- group: auth
  href: https://artifacts.apis.io/postey-ai/security/postey-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/postey-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/postey-ai/security/postey-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/postey-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://postey.ai/
created: '2026-11-21'
description: Postey is a platform that lets individuals, teams, or agencies draft social media posts once, then customize and publish them across nine networks including X, LinkedIn, Instagram, TikTok, YouTube, Threads, Bluesky, Facebook, and Pinterest. It integrates AI assistants like Claude and ChatGPT for drafting, with full control over publishing, analytics across platforms, and collaborative editing. Plans range from free to paid tiers offering brand and agency features.
image: https://cdn.postey.ai/public/og-1200x630.ae6b40c7.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.postey.ai.
  name: Postey MCP Server
  slug: postey-ai-mcp-yml
modified: '2026-11-21'
name: Postey
nav: Providers
network: true
overview: 'Postey publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Social Media, Artificial Intelligence, Scheduling, and Collaboration.


  The Postey catalog on APIs.io includes 1 Spectral governance ruleset.


  Postey''s developer surface includes authentication, support, pricing, engineering blog, getting-started guide, and 21 more developer resources.'
plans:
- name: Postey Plans Pricing
  plan_count: 4
  slug: postey-ai-plans-pricing
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: Postey API Rules
  rule_count: 16
  severity_counts:
    error: 14
    hint: 0
    info: 1
    warn: 1
  slug: postey-ai-rules
score:
  band: thin
  composite: 34.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.06
      facet: regulatory
      mean: 15.1
      score: 28.8
      weight: 0.15
    base: 32.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.21
  coverage:
    artifact_dirs: 19
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 85.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.2
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Postey Authentication
  slug: postey-ai-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Postey Domain Security
  slug: postey-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Postey Vulnerability Disclosure
  slug: postey-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: postey-ai
tags:
- Company
- Social Media
- Artificial Intelligence
- Scheduling
- Collaboration
website: https://postey.ai/
---
