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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 48.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Zaps Agentic Access
  operation_count: 4
  slug: zaps-design-agentic-access
  summary_line: 4 operations · 2 acting
api_count: 1
apis:
- baseURL: https://api.zaps.design
  baseurl_source: declared
  description: The Agentic API from Zaps, for agentic.
  name: Zaps Agentic API
  slug: zaps-design-agentic-api
- baseURL: https://api.zaps.design
  baseurl_source: declared
  description: The Make API from Zaps, for make.
  name: Zaps Make API
  slug: zaps-design-make-api
artifact_total: 9
common:
- group: other
  href: https://artifacts.apis.io/zaps-design/capabilities/zaps-design-capability-edges.yml
  title: Zaps Business Capability Map
  type: CapabilityMap
  url: capabilities/zaps-design-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/zaps-design/agentic-access/zaps-design-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/zaps-design-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/zaps-design/plans/zaps-design-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zaps-design-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/zaps-design/rules/zaps-design-rules.yml
  title: ''
  type: Spectral
  url: rules/zaps-design-rules.yml
- group: agent
  href: https://artifacts.apis.io/zaps-design/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/zaps-design/errors/zaps-design-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/zaps-design-problem-types.yml
- group: design
  href: https://artifacts.apis.io/zaps-design/conformance/zaps-design-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zaps-design-conformance.yml
- group: agent
  href: https://artifacts.apis.io/zaps-design/llms/zaps-design-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zaps-design-llms.txt
- group: other
  href: https://artifacts.apis.io/zaps-design/a2a/zaps-design-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/zaps-design-a2a.yml
- group: agent
  href: https://artifacts.apis.io/zaps-design/mcp/zaps-design-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/zaps-design-mcp.yml
- group: agent
  href: https://artifacts.apis.io/zaps-design/well-known/zaps-design-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zaps-design-well-known.yml
- group: other
  href: https://artifacts.apis.io/zaps-design/hosts/zaps-design-hosts.yml
  title: ''
  type: Hosts
  url: hosts/zaps-design-hosts.yml
- group: other
  href: https://artifacts.apis.io/zaps-design/vendors/zaps-design-vendors.yml
  title: ''
  type: Vendors
  url: vendors/zaps-design-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://zaps.design/terms
- group: operate
  title: ''
  type: Support
  url: https://zaps.design/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://zaps.design/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://zaps.design/pricing
- group: company
  title: ''
  type: Blog
  url: https://zaps.design/blog
- group: auth
  href: https://artifacts.apis.io/zaps-design/authentication/zaps-design-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zaps-design-authentication.yml
- group: auth
  href: https://artifacts.apis.io/zaps-design/security/zaps-design-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zaps-design-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://zaps.design/
created: '2026-11-29'
description: Zaps is an all‑in‑one mobile creative studio offering templates, reels, AI tools and filters for Instagram and TikTok. Designed mobile‑first, it lets creators, small businesses, salons, realtors and coaches produce stories, carousels and videos in seconds without a desktop. The small, focused team builds and ships the app themselves, using it daily. Contact for partnerships or press via the site’s contact page.
image: https://zaps.design/og-image.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at api.zaps.design.
  name: Zaps MCP Server
  slug: zaps-design-mcp-yml
modified: '2026-11-29'
name: Zaps
nav: Providers
network: true
overview: 'Zaps publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Agentic API and Make API. Tagged areas include Mobile, Creative, Social Media, Templates, and Photo Editing.


  The Zaps catalog on APIs.io includes 1 Spectral governance ruleset.


  Zaps'' developer surface includes support, pricing, engineering blog, authentication, and 17 more developer resources.'
plans:
- name: Zaps Plans Pricing
  plan_count: 3
  slug: zaps-design-plans-pricing
random_paper: 5
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: Zaps API Rules
  rule_count: 38
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 1
  slug: zaps-design-rules
score:
  band: thin
  composite: 37.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.87
  coverage:
    artifact_dirs: 22
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 52.3
    developer_ergonomics: 20.3
    discoverability: 85.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 37.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Zaps Authentication
  slug: zaps-design-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Zaps Domain Security
  slug: zaps-design-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: zaps-design-create-design-workflow
  slug: zaps-design-create-design-workflow
  url: https://artifacts.apis.io/zaps-design/skills/zaps-design-create-design-workflow.md
slug: zaps-design
tags:
- Mobile
- Creative
- Social Media
- Templates
- Photo Editing
website: https://zaps.design/
---
