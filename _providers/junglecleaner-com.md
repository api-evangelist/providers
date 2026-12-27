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
- group: commercial
  href: https://artifacts.apis.io/junglecleaner-com/plans/junglecleaner-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/junglecleaner-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/junglecleaner-com/llms/junglecleaner-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/junglecleaner-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/junglecleaner-com/mcp/junglecleaner-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/junglecleaner-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/junglecleaner-com/well-known/junglecleaner-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/junglecleaner-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/junglecleaner-com/hosts/junglecleaner-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/junglecleaner-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/junglecleaner-com/vendors/junglecleaner-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/junglecleaner-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://junglecleaner.com/login
- group: auth
  href: https://artifacts.apis.io/junglecleaner-com/security/junglecleaner-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/junglecleaner-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://junglecleaner.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://junglecleaner.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://junglecleaner.com/blog
- group: operate
  title: ''
  type: Support
  url: https://junglecleaner.com/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://junglecleaner.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://junglecleaner.com/legal/privacy
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://junglecleaner.com/legal/security
coverage:
  checked: '2026-11-13'
  detail: The provider's API reference page https://junglecleaner.com/api returns HTML but no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://junglecleaner.com/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-13'
description: Jungle Cleaner helps organizations reduce wasteful AWS spending by scanning cloud accounts for idle or over‑provisioned resources and providing clear, actionable recommendations. The service offers a free tier and paid plans, integrates with AI coding tools, and supports Terraform and CloudFormation deployments to automate cleanup. It aims to stop unnecessary donations to Amazon by making cloud cost optimization accessible and transparent.
image: https://junglecleaner.com/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at junglecleaner.com.
  name: Jungle Cleaner MCP Server
  slug: junglecleaner-com-mcp-yml
modified: '2026-11-13'
name: Jungle Cleaner
nav: Providers
network: true
overview: 'Jungle Cleaner is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Cloud Cost Optimization, Amazon Web Services, AI Integration, Free Tier, and Paid Plans.


  Jungle Cleaner''s developer surface includes pricing, engineering blog, support, and 12 more developer resources.'
plans:
- name: Jungle Cleaner Plans Pricing
  plan_count: 2
  slug: junglecleaner-com-plans-pricing
random_paper: 19
score:
  band: emerging
  composite: 19.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.84
      facet: regulatory
      mean: 15.1
      score: 20.7
      weight: 0.15
    base: 19.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.95
  coverage:
    artifact_dirs: 12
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
    developer_ergonomics: 7.0
    discoverability: 58.3
    operational_transparency: 9.5
  previous_composite: 19.9
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/junglecleaner-com/junglecleaner-com-2026-12-08T222124.png
security:
- kind: domain-security
  name: Jungle Cleaner Domain Security
  slug: junglecleaner-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: junglecleaner-com
tags:
- Cloud Cost Optimization
- Amazon Web Services
- AI Integration
- Free Tier
- Paid Plans
website: https://junglecleaner.com/
---
