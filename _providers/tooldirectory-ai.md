---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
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
    markdown_negotiation: true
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
  score: 9.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: AI Tools Directory provides a curated catalog of AI tools with detailed listings, pricing, and feature comparisons.
  name: ToolDirectory AI
  slug: tooldirectory-ai
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/tooldirectory-ai/well-known/tooldirectory-ai-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/tooldirectory-ai-www-security.txt
- group: commercial
  href: https://artifacts.apis.io/tooldirectory-ai/plans/tooldirectory-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tooldirectory-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/tooldirectory-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  title: ''
  type: Security
  url: https://www.tooldirectory.ai/about
- group: agent
  href: https://artifacts.apis.io/tooldirectory-ai/llms/tooldirectory-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tooldirectory-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/tooldirectory-ai/mcp/tooldirectory-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/tooldirectory-ai-mcp.yml
- group: auth
  href: https://artifacts.apis.io/tooldirectory-ai/well-known/tooldirectory-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/tooldirectory-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/tooldirectory-ai/well-known/tooldirectory-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tooldirectory-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/tooldirectory-ai/hosts/tooldirectory-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tooldirectory-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/tooldirectory-ai/vendors/tooldirectory-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tooldirectory-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/tooldirectory-ai/security/tooldirectory-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/tooldirectory-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/tooldirectory-ai/security/tooldirectory-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tooldirectory-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tooldirectory.ai/
- group: commercial
  title: ''
  type: Pricing
  url: https://tooldirectory.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://tooldirectory.ai/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tooldirectory.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tooldirectory.ai/privacy
created: '2026-11-26'
description: AI Tools Directory is a curated online platform that catalogs and compares thousands of artificial intelligence tools across various categories such as art generation, productivity, developer utilities, and marketing. The site provides detailed tool listings, pricing information, feature comparisons, and editorial insights, helping users discover, evaluate, and select AI solutions that fit their needs. Updated regularly, it serves as a comprehensive resource for businesses and individuals navigating the rapidly evolving AI tool landscape.
image: https://tooldirectory.ai/logo-color.png
layout: provider
mcp_servers:
- description: Remote MCP server at tooldirectory.ai.
  name: AI Tools Directory MCP Server
  slug: tooldirectory-ai-mcp-yml
modified: '2026-11-26'
name: AI Tools Directory
nav: Providers
network: true
overview: 'AI Tools Directory is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Directory, Tools, Catalog, and Comparison.


  AI Tools Directory''s developer surface includes pricing, engineering blog, and 15 more developer resources.'
plans:
- name: AI Tools Directory Plans Pricing
  plan_count: 5
  slug: tooldirectory-ai-plans-pricing
random_paper: 34
score:
  band: emerging
  composite: 22.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.63
      facet: regulatory
      mean: 15.1
      score: 19.3
      weight: 0.15
    base: 21.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.31
  coverage:
    artifact_dirs: 12
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 8.6
    discoverability: 85.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.3
  provenance:
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: AI Tools Directory Domain Security
  slug: tooldirectory-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: AI Tools Directory Vulnerability Disclosure
  slug: tooldirectory-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: tooldirectory-ai
tags:
- Artificial Intelligence
- Directory
- Tools
- Catalog
- Comparison
website: https://tooldirectory.ai/
---
