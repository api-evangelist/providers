---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: conformant
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 10.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Agent-to-Agent (A2A 1.0) interface to the NegoAI Buyer Agent. A calling agent sends a buying request and NegoAI runs the hunt and negotiation and returns the top three deals. Advertised skills are fin
  name: NegoAI A2A Agent
  slug: negoai-a2a-agent
artifact_total: 5
common:
- group: operate
  href: https://artifacts.apis.io/negoai-space/rate-limits/negoai-space-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/negoai-space-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/negoai-space/plans/negoai-space-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/negoai-space-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/negoai-space/conventions/negoai-space-conventions.yml
  title: ''
  type: Conventions
  url: conventions/negoai-space-conventions.yml
- group: auth
  href: https://artifacts.apis.io/negoai-space/authentication/negoai-space-authentication.yml
  title: ''
  type: Authentication
  url: authentication/negoai-space-authentication.yml
- group: other
  href: https://artifacts.apis.io/negoai-space/hosts/negoai-space-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/negoai-space-hosts.yml
- group: build
  href: https://artifacts.apis.io/negoai-space/integrations/negoai-space-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/negoai-space-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/negoai-space/vendors/negoai-space-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/negoai-space-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://negoai.space/
- group: auth
  href: https://artifacts.apis.io/negoai-space/security/negoai-space-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/negoai-space-domain-security.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://negoai.space/#pricing
- group: start
  title: ''
  type: Login
  url: https://dashboard.negoai.space/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://negoai.space/privacy.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://negoai.space/terms.html
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://negoai.space/privacy.html
created: '2026-12-23'
description: NegoAI is a commerce-first AI agent directory and negotiation service. Its Buyer Agent takes a buying request, searches agent directories, store websites and social shops, negotiates with seller agents inside floor prices enforced in code, and returns the top three deals ranked by price, delivery, trust and reliability. Sellers list products or their own A2A agents behind the NegoAI proxy, and other AI agents call NegoAI over the A2A protocol, paying per call in USDC on Polygon or with Stripe credits.
layout: provider
modified: '2026-12-23'
name: NegoAI
nav: Providers
network: true
overview: 'NegoAI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Agents, A2A, Negotiation, and E-Commerce.


  NegoAI''s developer surface includes authentication, pricing, and 12 more developer resources.'
plans:
- name: NegoAI Plans Pricing
  plan_count: 6
  slug: negoai-space-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 4
  name: NegoAI Rate Limits
  slug: negoai-space-rate-limits
score:
  band: thin
  composite: 27.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.57
      facet: regulatory
      mean: 15.1
      score: 18.9
      weight: 0.15
    base: 26.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.06
  coverage:
    artifact_dirs: 13
    catalog_earned: 59.0
    catalog_earned_first_party: 24.0
    catalog_gap: 56.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 62.5
    operational_transparency: 28.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: NegoAI Authentication
  slug: negoai-space-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: NegoAI Domain Security
  slug: negoai-space-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: negoai-space
tags:
- Company
- AI Agents
- A2A
- Negotiation
- E-Commerce
- Price Comparison
- Group Buying
- Marketplace
website: https://negoai.space/
---
