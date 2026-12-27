---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 7.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Advertising MCP for AI agents as documented on the /agents page.
  name: BestBid MCP
  slug: bestbid-mcp
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/bestbid-lol/llms/bestbid-lol-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bestbid-lol-llms.txt
- group: agent
  href: https://artifacts.apis.io/bestbid-lol/mcp/bestbid-lol-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/bestbid-lol-mcp.yml
- group: other
  href: https://artifacts.apis.io/bestbid-lol/hosts/bestbid-lol-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bestbid-lol-hosts.yml
- group: other
  href: https://artifacts.apis.io/bestbid-lol/vendors/bestbid-lol-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bestbid-lol-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bestbid.lol/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bestbid.lol/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://bestbid.lol/press
- group: auth
  href: https://artifacts.apis.io/bestbid-lol/security/bestbid-lol-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bestbid-lol-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bestbid.lol/
- group: commercial
  href: https://artifacts.apis.io/bestbid-lol/terms/bestbid-lol-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bestbid-lol-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bestbid-lol/privacy/bestbid-lol-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bestbid-lol-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bestbid-lol/eligibility/bestbid-lol-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bestbid-lol-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bestbid-lol/ai-preferences/bestbid-lol-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bestbid-lol-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bestbid-lol/data-license/bestbid-lol-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bestbid-lol-data-license.yml
created: '2026-11-02'
description: BestBid.lol is a transparent paid‑ranking advertising platform for products, brands, and creators. It lets users discover and save public profiles, explore transparent paid rankings, and introduce their own work, with rankings based on total completed paid bids rather than quality or endorsement. The site offers discover, rankings, saved items, and an advertising disclosure explaining how the rankings work.
image: https://bestbid.lol/opengraph-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at bestbid.lol.
  name: BestBid.lol MCP Server
  slug: bestbid-lol-mcp-yml
modified: '2026-11-02'
name: BestBid.lol
nav: Providers
network: true
overview: BestBid.lol is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Advertising, Marketplace, Rankings, Transparency, and Community.
plans:
- name: BestBid.lol Plans Pricing
  plan_count: 0
  slug: bestbid-lol-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 0
  name: BestBid.lol Rate Limits
  slug: bestbid-lol-rate-limits
score:
  band: emerging
  composite: 12.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 13.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.22
  coverage:
    artifact_dirs: 25
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 68.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.2
  provenance:
    conformance: unknown
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: BestBid.lol Authentication
  slug: bestbid-lol-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: BestBid.lol Domain Security
  slug: bestbid-lol-domain-security
  summary_line: TLSv1.3 · DMARC
slug: bestbid-lol
tags:
- Advertising
- Marketplace
- Rankings
- Transparency
- Community
website: https://bestbid.lol/
---
