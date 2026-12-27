---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - rate-limits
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 22.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Marketplace fee calculators and resale certificate rules for resellers, read‑only facts about ListHelm.
  name: ListHelm API
  slug: listhelm-api
- baseURL: https://listhelm.com
  baseurl_source: declared
  description: Marketplace fee calculators and resale certificate rules for resellers, and read-only facts about ListHelm (listhelm.com), also known as listhelm.com. Every answer comes from the website and gives the
  name: ListHelm facts Api API
  slug: listhelm-facts-api-api
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/listhelm-com/rate-limits/listhelm-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/listhelm-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/listhelm-com/plans/listhelm-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/listhelm-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/listhelm-com/rules/listhelm-com-rules.yml
  title: ''
  type: Spectral
  url: rules/listhelm-com-rules.yml
- group: design
  href: https://artifacts.apis.io/listhelm-com/conformance/listhelm-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/listhelm-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/listhelm-com/llms/listhelm-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/listhelm-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/listhelm-com/mcp/listhelm-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/listhelm-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/listhelm-com/well-known/listhelm-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/listhelm-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/listhelm-com/hosts/listhelm-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/listhelm-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/listhelm-com/vendors/listhelm-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/listhelm-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/listhelm-com/security/listhelm-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/listhelm-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://listhelm.com
- group: docs
  title: ''
  type: Documentation
  url: https://listhelm.com/guides
- group: docs
  title: ''
  type: APIReference
  url: https://listhelm.com/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://listhelm.com/get-started
- group: commercial
  title: ''
  type: Pricing
  url: https://listhelm.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://listhelm.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://listhelm.com/terms
- group: operate
  title: ''
  type: Support
  url: https://listhelm.com/support
- group: company
  title: ''
  type: Blog
  url: https://listhelm.com/news
created: '2026-12-23'
description: ListHelm provides AI‑powered cross‑listing software that helps resellers and warehouse operators automatically create product listings from photos or barcodes and publish them to eBay and over 100 other sales channels. The platform manages inventory, pricing, and order fulfillment, and automatically delists items once sold, streamlining the entire multi‑channel selling workflow.
image: https://listhelm.com/media/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at listhelm.com.
  name: ListHelm MCP Server
  slug: listhelm-com-mcp-yml
modified: '2026-12-23'
name: ListHelm
nav: Providers
network: true
overview: 'ListHelm publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including facts Api API, and 1 more. Tagged areas include Company, Crosslisting, Reseller, Inventory, and Software.


  The ListHelm catalog on APIs.io includes 1 Spectral governance ruleset.


  ListHelm''s developer surface includes documentation, API reference, getting-started guide, pricing, support, engineering blog, and 13 more developer resources.'
plans:
- name: ListHelm Plans Pricing
  plan_count: 5
  slug: listhelm-com-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 1
  name: ListHelm Rate Limits
  slug: listhelm-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 71
  extends:
  - spectral:oas
  name: ListHelm API Rules
  rule_count: 30
  severity_counts:
    error: 28
    hint: 0
    info: 1
    warn: 1
  slug: listhelm-com-rules
score:
  band: developing
  composite: 39.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 15.1
      score: 15.4
      weight: 0.15
    base: 39.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.57
  coverage:
    artifact_dirs: 15
    catalog_earned: 61.5
    catalog_earned_first_party: 20.0
    catalog_gap: 53.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 40.7
    developer_ergonomics: 34.9
    discoverability: 75.0
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: ListHelm Domain Security
  slug: listhelm-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: listhelm-com
tags:
- Company
- Crosslisting
- Reseller
- Inventory
- Software
website: https://listhelm.com
---
