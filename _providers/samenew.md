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
    mcp_registry_listing: na
    mcp_server: false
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 5.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/samenew/plans/samenew-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/samenew-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/samenew/llms/samenew-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/samenew-llms.txt
- group: other
  href: https://artifacts.apis.io/samenew/a2a/samenew-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/samenew-a2a.yml
- group: agent
  href: https://artifacts.apis.io/samenew/well-known/samenew-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/samenew-well-known.yml
- group: other
  href: https://artifacts.apis.io/samenew/hosts/samenew-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/samenew-hosts.yml
- group: build
  href: https://artifacts.apis.io/samenew/integrations/samenew-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/samenew-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/samenew/vendors/samenew-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/samenew-vendors.yml
- group: auth
  href: https://artifacts.apis.io/samenew/security/samenew-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/samenew-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://same.new
- group: docs
  title: ''
  type: Documentation
  url: https://docs.same.new/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.same.new/get-started/quick-start
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.same.new/usage/pricing
- group: operate
  title: ''
  type: Support
  url: https://docs.same.new/essentials/troubleshooting
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/tjHuQJaPsy
- group: other
  title: ''
  type: X
  url: https://x.com/samedotdev
- group: agent
  title: ''
  type: LLMsTxt
  url: https://docs.same.new/llms.txt
created: '2026-12-23'
description: Same.new (Same, also at same.dev) is an AI app builder that lets people build, iterate, run, deploy and manage web apps by chatting with AI models in an agentic environment, with no code required. Projects are built on a Next.js / TypeScript foundation, with GitHub version control, Neon and Supabase databases and Clerk authentication integrations, and token-based free and paid subscription plans. Backed by Costanoa Ventures; surfaced via the API Evangelist harvest backlog.
image: https://mintcdn.com/same/2hfficjYKBvmQsgG/logo/light.svg?fit=max&auto=format&n=2hfficjYKBvmQsgG&q=85&s=9aae8b4dfc8f396a02f60337dec8e62d
layout: provider
modified: '2026-12-23'
name: Same.new
nav: Providers
network: true
overview: 'Same.new is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI App Builder, No-Code, and Web Development.


  Same.new''s developer surface includes documentation, getting-started guide, pricing, support, and 12 more developer resources.'
plans:
- name: Same.new Plans Pricing
  plan_count: 6
  slug: samenew-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 0
  name: Same.new Rate Limits
  slug: samenew-rate-limits
score:
  band: emerging
  composite: 15.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.11
      facet: regulatory
      mean: 15.1
      score: 1.0
      weight: 0.15
    base: 17.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.35
  coverage:
    artifact_dirs: 12
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Same.new Domain Security
  slug: samenew-domain-security
  summary_line: TLSv1.3 · DMARC
slug: samenew
tags:
- Company
- Artificial Intelligence
- AI App Builder
- No-Code
- Web Development
- Developer Tools
- Agents
website: https://same.new
---
