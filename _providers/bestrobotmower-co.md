---
access_model:
  confidence: low
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: false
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
  score: 5.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/bestrobotmower-co/llms/bestrobotmower-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bestrobotmower-co-llms.txt
- group: agent
  href: https://artifacts.apis.io/bestrobotmower-co/mcp/bestrobotmower-co-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/bestrobotmower-co-mcp.yml
- group: other
  href: https://artifacts.apis.io/bestrobotmower-co/hosts/bestrobotmower-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bestrobotmower-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/bestrobotmower-co/vendors/bestrobotmower-co-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bestrobotmower-co-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bestrobotmower.co/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bestrobotmower.co/legal/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://bestrobotmower.co/news
- group: company
  title: ''
  type: Blog
  url: https://bestrobotmower.co/blog
- group: auth
  href: https://artifacts.apis.io/bestrobotmower-co/security/bestrobotmower-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bestrobotmower-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bestrobotmower.co/
- group: commercial
  href: https://artifacts.apis.io/bestrobotmower-co/terms/bestrobotmower-co-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bestrobotmower-co-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bestrobotmower-co/privacy/bestrobotmower-co-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bestrobotmower-co-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bestrobotmower-co/eligibility/bestrobotmower-co-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bestrobotmower-co-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bestrobotmower-co/ai-preferences/bestrobotmower-co-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bestrobotmower-co-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bestrobotmower-co/data-license/bestrobotmower-co-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bestrobotmower-co-data-license.yml
coverage:
  checked: '2026-11-02'
  detail: MCP endpoint requires POST and returns 405 to GET, preventing contract discovery.
  evidence:
  - status: 405
    url: https://bestrobotmower.co/api/mcp
  reason: auth-required
  state: gated
created: '2026-11-02'
description: BestRobotMower.co provides comprehensive reviews and specifications of the best robot lawn mowers on the market. The site compares wire‑free and RTK models from leading brands such as Segway, Mammotion, and Ecovacs, covering lawn size, slope, price, and navigation features. It serves homeowners, landscaping professionals, and gardening enthusiasts looking to automate lawn care with reliable, high‑performance robotic mowers.
image: https://bestrobotmower.co/brand/icon.svg
layout: provider
mcp_servers:
- description: Remote MCP server at bestrobotmower.co.
  name: BestRobotMower.co MCP Server
  slug: bestrobotmower-co-mcp-yml
modified: '2026-11-02'
name: BestRobotMower.co
nav: Providers
network: true
overview: 'BestRobotMower.co is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Robotics, Lawn Care, Reviews, and Comparison.


  BestRobotMower.co''s developer surface includes engineering blog and 14 more developer resources.'
plans:
- name: BestRobotMower.co Plans Pricing
  plan_count: 0
  slug: bestrobotmower-co-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 0
  name: BestRobotMower.co Rate Limits
  slug: bestrobotmower-co-rate-limits
score:
  band: emerging
  composite: 12.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 13.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.69
  coverage:
    artifact_dirs: 27
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.7
  provenance:
    conformance: unknown
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: BestRobotMower.co Authentication
  slug: bestrobotmower-co-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: BestRobotMower.co Domain Security
  slug: bestrobotmower-co-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bestrobotmower-co
tags:
- Company
- Robotics
- Lawn Care
- Reviews
- Comparison
website: https://bestrobotmower.co/
---
