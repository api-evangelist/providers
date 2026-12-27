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
    well_known_catalog: true
  schema_version: '0.2'
  score: 7.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Winback service, documented at the pricing page.
  name: Winback API
  slug: winback-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/winbackhq-com/plans/winbackhq-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/winbackhq-com-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/winbackhq-com/security/winbackhq-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/winbackhq-com-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/winbackhq-com/llms/winbackhq-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/winbackhq-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/winbackhq-com/mcp/winbackhq-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/winbackhq-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/winbackhq-com/well-known/winbackhq-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/winbackhq-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/winbackhq-com/hosts/winbackhq-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/winbackhq-com-hosts.yml
- group: auth
  title: ''
  type: Security
  url: https://winbackhq.com/security/
- group: company
  title: ''
  type: Website
  url: https://winbackhq.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://winbackhq.com/pricing/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://winbackhq.com/privacy/
- group: operate
  title: ''
  type: Support
  url: mailto:support@winbackhq.com
coverage:
  checked: '2026-11-29'
  detail: Documentation pages exist but no machine‑readable OpenAPI/GraphQL/AsyncAPI spec is published.
  evidence:
  - status: 200
    url: https://winbackhq.com/pricing/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-28'
description: Winback helps SaaS and subscription businesses recover churned customers by targeting cancelled, billing‑failed, and trial‑expired users. It integrates with RevenueCat and Stripe, reads export data, segments lost subscribers, and sends personalized offers with unique return codes. The service charges no monthly fee and takes a 15% revenue share only when a customer returns, making it a performance‑based solution for reducing churn and increasing revenue.
image: https://winbackhq.com/assets/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at winbackhq.com.
  name: Winback MCP Server
  slug: winbackhq-com-mcp-yml
modified: '2026-11-28'
name: Winback
nav: Providers
network: true
overview: 'Winback is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Software-as-a-Service, Churn, Subscription, Revenue, and Marketing.


  Winback''s developer surface includes pricing, support, and 9 more developer resources.'
plans:
- name: Winback Plans Pricing
  plan_count: 3
  slug: winbackhq-com-plans-pricing
random_paper: 36
score:
  band: emerging
  composite: 16.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.7
      facet: regulatory
      mean: 15.1
      score: 10.4
      weight: 0.15
    base: 17.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.66
  coverage:
    artifact_dirs: 9
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 66.7
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.7
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Winback Domain Security
  slug: winbackhq-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: winbackhq-com
tags:
- Software-as-a-Service
- Churn
- Subscription
- Revenue
- Marketing
website: https://winbackhq.com/
---
