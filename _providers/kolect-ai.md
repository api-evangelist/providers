---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
- description: Kolect provides creator partnership tools and analytics via its platform. Documentation is available at the developer portal.
  name: Kolect API
  slug: api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/kolect-ai/plans/kolect-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kolect-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/kolect-ai/llms/kolect-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kolect-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/kolect-ai/mcp/kolect-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/kolect-ai-mcp.yml
- group: other
  href: https://artifacts.apis.io/kolect-ai/hosts/kolect-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kolect-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/kolect-ai/vendors/kolect-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kolect-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.kolect.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.kolect.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://app.kolect.ai/pricing
- group: start
  title: ''
  type: Login
  url: https://app.kolect.ai/sign-in
- group: docs
  title: ''
  type: Documentation
  url: https://www.kolect.ai/guides/influencer-rates
- group: company
  title: ''
  type: Blog
  url: https://www.kolect.ai/blog
- group: auth
  href: https://artifacts.apis.io/kolect-ai/security/kolect-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kolect-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kolect.ai/
coverage:
  checked: '2026-11-14'
  detail: Documentation pages are public but no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found.
  evidence:
  - status: 404
    url: https://app.kolect.ai/openapi.json
  - status: 404
    url: https://api.kolect.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-13'
description: Kolect is an AI-native growth platform that helps brands connect creator, paid and repeat‑purchase data into a unified growth model. It offers tools such as creator search, brand reports, influencer rate calculators, and fake‑follower checkers, serving over 150 brands with 1B+ monthly impressions. The platform aims to improve acquisition, retention, and attribution through AI‑driven insights and automation.
image: https://www.kolect.ai/og-image/en/site/home
layout: provider
mcp_servers:
- description: Remote MCP server at app.kolect.ai requiring an API key.
  name: Kolect MCP Server
  slug: kolect-ai-mcp-yml
modified: '2026-11-13'
name: Kolect
nav: Providers
network: true
overview: 'Kolect is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Growth Platform, Paid Media, Attribution, and AI Insights.


  Kolect''s developer surface includes pricing, documentation, engineering blog, and 10 more developer resources.'
plans:
- name: Kolect Plans Pricing
  plan_count: 8
  slug: kolect-ai-plans-pricing
random_paper: 9
score:
  band: emerging
  composite: 19.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 20.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.67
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
    developer_ergonomics: 11.6
    discoverability: 58.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.7
  provenance:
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
screenshot: https://apis.io/screenshots/kolect-ai/kolect-ai-2026-12-08T223246.png
security:
- kind: domain-security
  name: Kolect Domain Security
  slug: kolect-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: kolect-ai
tags:
- Growth Platform
- Paid Media
- Attribution
- AI Insights
website: https://kolect.ai/
---
