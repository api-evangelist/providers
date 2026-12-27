---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
    agent_skills: false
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
  score: 22.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: start
  title: ''
  type: GettingStarted
  url: https://www.aiseocrew.com/blog/track-chatgpt-traffic-in-google-analytics-4
- group: commercial
  href: https://artifacts.apis.io/aiseocrew-com/plans/aiseocrew-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aiseocrew-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/aiseocrew-com/llms/aiseocrew-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aiseocrew-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/aiseocrew-com/mcp/aiseocrew-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/aiseocrew-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/aiseocrew-com/well-known/aiseocrew-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aiseocrew-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/aiseocrew-com/hosts/aiseocrew-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aiseocrew-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/aiseocrew-com/vendors/aiseocrew-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aiseocrew-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.aiseocrew.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.aiseocrew.com/privacy
- group: start
  title: ''
  type: Login
  url: https://www.aiseocrew.com/login
- group: company
  title: ''
  type: Blog
  url: https://www.aiseocrew.com/blog
- group: auth
  href: https://artifacts.apis.io/aiseocrew-com/security/aiseocrew-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aiseocrew-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.aiseocrew.com
- group: commercial
  title: ''
  type: Pricing
  url: https://www.aiseocrew.com/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://www.aiseocrew.com/claude
coverage:
  checked: '2026-11-09'
  detail: Documentation pages are rendered via JavaScript and no machine‑readable OpenAPI, GraphQL, AsyncAPI or MCP spec is publicly available.
  evidence:
  - status: 200
    url: https://www.aiseocrew.com/claude
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-09'
description: AI SEO Crew provides AI‑powered SEO automation, publishing up to 50 researched articles per month to client websites. The service boosts Google and ChatGPT visibility, offering a free first article and a $49 per‑month plan. It supports WordPress, Shopify, Webflow, Wix, Framer and static sites via GitHub, with webhook integrations for Zapier and Make. The platform includes dashboards for clicks, impressions, language targeting, and a money‑back guarantee if results aren’t seen in 90 days.
image: https://www.aiseocrew.com/opengraph-image
layout: provider
mcp_servers:
- description: Remote MCP server at www.aiseocrew.com.
  name: AI SEO Crew MCP Server
  slug: aiseocrew-com-mcp-yml
modified: '2026-11-09'
name: AI SEO Crew
nav: Providers
network: true
overview: 'AI SEO Crew is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include SEO, Artificial Intelligence, Content Automation, Software-as-a-Service, and Marketing.


  AI SEO Crew''s developer surface includes getting-started guide, engineering blog, pricing, documentation, and 11 more developer resources.'
plans:
- name: AI SEO Crew Plans Pricing
  plan_count: 1
  slug: aiseocrew-com-plans-pricing
random_paper: 6
score:
  band: emerging
  composite: 21.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 21.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.98
  coverage:
    artifact_dirs: 11
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 58.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aiseocrew-com/aiseocrew-com-2026-12-08T092419.png
security:
- kind: domain-security
  name: AI SEO Crew Domain Security
  slug: aiseocrew-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: aiseocrew-com
tags:
- SEO
- Artificial Intelligence
- Content Automation
- Software-as-a-Service
- Marketing
website: https://www.aiseocrew.com
---
