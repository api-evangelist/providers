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
  band: human-only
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Mythsensus provides AI‑assisted horoscope and personality insights via a web interface. Pricing details describe pay‑as‑you‑go and subscription options for accessing the Cosmic Score reports.
  name: Mythsensus API
  slug: mythsensus-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/mythsensus-com/plans/mythsensus-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mythsensus-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/mythsensus-com/llms/mythsensus-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mythsensus-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/mythsensus-com/mcp/mythsensus-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/mythsensus-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/mythsensus-com/hosts/mythsensus-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mythsensus-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/mythsensus-com/vendors/mythsensus-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mythsensus-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mythsensus.com/terms
- group: operate
  title: ''
  type: Support
  url: https://mythsensus.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mythsensus.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://mythsensus.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://mythsensus.com/blog
- group: auth
  href: https://artifacts.apis.io/mythsensus-com/security/mythsensus-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mythsensus-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mythsensus.com/
coverage:
  checked: '2026-11-19'
  detail: Pricing page provides API access details but no OpenAPI, GraphQL, AsyncAPI, gRPC, or WSDL contracts are published.
  evidence:
  - status: 200
    url: https://mythsensus.com/pricing
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-19'
description: Mythsensus offers AI‑assisted horoscope and personality insights by aggregating traditional astrological systems such as BaZi, Vedic, and Western astrology. Users input their birth date to receive blended predictions, compatibility scores, and personalized reports across 26 different systems, all presented via a web interface.
image: https://mythsensus.com/og-default.png
layout: provider
mcp_servers:
- description: Remote MCP server at mythsensus.com.
  name: Mythsensus MCP Server
  slug: mythsensus-com-mcp-yml
modified: '2026-11-19'
name: Mythsensus
nav: Providers
network: true
overview: 'Mythsensus is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Astrology, Artificial Intelligence, Horoscope, and Personality.


  Mythsensus'' developer surface includes support, pricing, engineering blog, and 9 more developer resources.'
plans:
- name: Mythsensus Plans Pricing
  plan_count: 2
  slug: mythsensus-com-plans-pricing
random_paper: 7
score:
  band: emerging
  composite: 15.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 16.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.68
  coverage:
    artifact_dirs: 11
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.7
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Mythsensus Domain Security
  slug: mythsensus-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: mythsensus-com
tags:
- Company
- Astrology
- Artificial Intelligence
- Horoscope
- Personality
website: https://mythsensus.com/
---
