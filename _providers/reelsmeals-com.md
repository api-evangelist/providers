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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 29.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: ReelsMeals Agentic Access
  operation_count: 1
  slug: reelsmeals-com-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- description: Public recipe discovery endpoints for ReelsMeals.
  name: ReelsMeals Public API
  slug: reelsmeals-public-api
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/reelsmeals-com/agentic-access/reelsmeals-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/reelsmeals-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/reelsmeals-com/rules/reelsmeals-com-rules.yml
  title: ''
  type: Spectral
  url: rules/reelsmeals-com-rules.yml
- group: design
  href: https://artifacts.apis.io/reelsmeals-com/conformance/reelsmeals-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/reelsmeals-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/reelsmeals-com/llms/reelsmeals-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/reelsmeals-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/reelsmeals-com/mcp/reelsmeals-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/reelsmeals-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/reelsmeals-com/well-known/reelsmeals-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/reelsmeals-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/reelsmeals-com/hosts/reelsmeals-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/reelsmeals-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/reelsmeals-com/vendors/reelsmeals-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/reelsmeals-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://reelsmeals.com/tos
- group: operate
  title: ''
  type: Support
  url: https://reelsmeals.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://reelsmeals.com/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://reelsmeals.com/signin
- group: company
  title: ''
  type: Blog
  url: https://reelsmeals.com/blog
- group: auth
  href: https://artifacts.apis.io/reelsmeals-com/security/reelsmeals-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/reelsmeals-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://reelsmeals.com/
created: '2026-11-22'
description: ReelsMeals is a consumer‑focused platform that lets users save, organize, and cook recipes sourced from social video platforms like Instagram, TikTok, YouTube Shorts, as well as traditional recipe sites. Users can paste links or upload photos of recipe cards, and the service extracts ingredient lists, step‑by‑step instructions, and cooking timers. The catalog currently holds over 4,500 recipes across 190 dishes, with tools for unit conversion, scaling, and appliance‑specific adjustments. ReelsMeals emphasizes creator credit, linking back to original content, and offers a free tier with optional paid plans featuring extended imports and a 30‑day money‑back guarantee.
image: https://reelsmeals.com/opengraph-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at reelsmeals.com requiring OAuth.
  name: ReelsMeals MCP Server
  slug: reelsmeals-com-mcp-yml
modified: '2026-11-22'
name: ReelsMeals
nav: Providers
network: true
overview: 'ReelsMeals is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Recipes, Cooking, Social Media, and Meal Planning.


  The ReelsMeals catalog on APIs.io includes 1 Spectral governance ruleset.


  ReelsMeals'' developer surface includes support, engineering blog, and 13 more developer resources.'
random_paper: 33
rules:
- authorship: generated
  effective_rule_count: 56
  extends:
  - spectral:oas
  name: ReelsMeals API Rules
  rule_count: 15
  severity_counts:
    error: 13
    hint: 0
    info: 1
    warn: 1
  slug: reelsmeals-com-rules
score:
  band: emerging
  composite: 18.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.04
      facet: regulatory
      mean: 15.1
      score: 22.0
      weight: 0.15
    base: 17.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.66
  coverage:
    artifact_dirs: 13
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 85.0
    operational_transparency: 0.0
  previous_composite: 18.7
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ReelsMeals Domain Security
  slug: reelsmeals-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: reelsmeals-com
tags:
- Company
- Recipes
- Cooking
- Social Media
- Meal Planning
- Tools
website: https://reelsmeals.com/
---
