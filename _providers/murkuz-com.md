---
access_model:
  confidence: low
  label: Freemium (free trial)
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: true
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://murkuz.com/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/murkuz-com/plans/murkuz-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/murkuz-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/murkuz-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/murkuz-com/llms/murkuz-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/murkuz-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/murkuz-com/mcp/murkuz-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/murkuz-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/murkuz-com/well-known/murkuz-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/murkuz-com-security.txt
- group: auth
  href: https://artifacts.apis.io/murkuz-com/well-known/murkuz-com-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/murkuz-com-app-security.txt
- group: agent
  href: https://artifacts.apis.io/murkuz-com/well-known/murkuz-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/murkuz-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/murkuz-com/hosts/murkuz-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/murkuz-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/murkuz-com/vendors/murkuz-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/murkuz-com-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://murkuz.com/help
- group: auth
  title: ''
  type: Security
  url: https://murkuz.com/security
- group: start
  title: ''
  type: Sandbox
  url: https://app.murkuz.com/sandbox
- group: start
  title: ''
  type: Login
  url: https://app.murkuz.com/auth/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://murkuz.com/release-notes
- group: auth
  href: https://artifacts.apis.io/murkuz-com/security/murkuz-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/murkuz-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/murkuz-com/security/murkuz-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/murkuz-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://murkuz.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://murkuz.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://murkuz.com/terms
- group: company
  title: ''
  type: Blog
  url: https://murkuz.com/blog
- group: operate
  title: ''
  type: Contact
  url: https://murkuz.com/contact
coverage:
  checked: '2026-11-18'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract found on discovered API hosts.
  evidence:
  - status: 404
    url: https://api.murkuz.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-18'
description: Murkuz provides a Search Console MCP that connects Google Search Console, Google Analytics 4, and Bing Webmaster Tools to AI agents like Claude, ChatGPT, and Grok Bot. It offers free tier access for up to three sites, with optional paid plans for higher usage. The service aggregates search data, enabling AI-driven SEO insights and analytics without requiring user cards.
image: https://murkuz.com/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at murkuz.com requiring OAuth.
  name: Murkuz MCP Server
  slug: murkuz-com-mcp-yml
modified: '2026-11-18'
name: Murkuz
nav: Providers
network: true
overview: 'Murkuz is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include SEO, Search Console, Artificial Intelligence, Analytics, and MCP.


  Murkuz''s developer surface includes support, sandbox, changelog, pricing, engineering blog, and 17 more developer resources.'
plans:
- name: Murkuz Plans Pricing
  plan_count: 3
  slug: murkuz-com-plans-pricing
random_paper: 10
score:
  band: thin
  composite: 27.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.24
      facet: regulatory
      mean: 15.1
      score: 23.4
      weight: 0.15
    base: 26.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.55
  coverage:
    artifact_dirs: 12
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.2
    discoverability: 68.3
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.5
  provenance:
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Murkuz Domain Security
  slug: murkuz-com-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Murkuz Vulnerability Disclosure
  slug: murkuz-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: murkuz-com
tags:
- SEO
- Search Console
- Artificial Intelligence
- Analytics
- MCP
website: https://murkuz.com/
---
