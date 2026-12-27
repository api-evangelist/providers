---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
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
  score: 17.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/elyos-ai/well-known/elyos-ai-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/elyos-ai-app-security.txt
- group: auth
  href: https://artifacts.apis.io/elyos-ai/well-known/elyos-ai-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/elyos-ai-api-security.txt
- group: agent
  href: https://artifacts.apis.io/elyos-ai/well-known/elyos-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/elyos-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/elyos-ai/hosts/elyos-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/elyos-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/elyos-ai/integrations/elyos-ai-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/elyos-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/elyos-ai/vendors/elyos-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/elyos-ai-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://elyos.ai/
- group: auth
  href: https://artifacts.apis.io/elyos-ai/security/elyos-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/elyos-ai-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://elyos.ai/blog
- group: build
  title: ''
  type: Integrations
  url: https://elyos.ai/integrations
- group: operate
  title: ''
  type: Support
  url: https://elyos.ai/contact-us
- group: operate
  title: ''
  type: StatusPage
  url: https://status.elyos.ai/
- group: start
  title: ''
  type: Login
  url: https://app.elyos.ai/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://elyos.ai/privacy-policy
- group: company
  title: ''
  type: Careers
  url: https://careers.elyos.ai/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/elyosai/
- group: other
  title: ''
  type: X
  url: https://x.com/Elyos_AI
created: '2026-12-15'
description: Elyos AI builds AI agents for trade and field service businesses (plumbing, heating, electrical and similar operators). Its AI workforce includes an out-of-hours voice agent, a daytime customer service rep, outbound sales campaigns, appointment confirmation, scheduling and dispatch, a field engineer assistant, an email CSR and an Operator assistant that answers business questions and acts on them. It integrates with field service platforms such as Simpro, ServiceTitan and JobLogic. The platform is operated by Elyos Energy UK Ltd and Elyos Energy Inc., and the company is backed by Y Combinator. No public developer API or documentation is published on its site.
image: https://cdn.prod.website-files.com/689f0b2a04c812c1aea0afcc/68b0a811d5ca4d804bbcdd2d_ograph.png
layout: provider
modified: '2026-12-15'
name: Elyos AI
nav: Providers
network: true
overview: 'Elyos AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Agents, Voice AI, and Field Service Management.


  Elyos AI''s developer surface includes engineering blog, support, and 15 more developer resources.'
plans:
- name: Elyos AI Plans Pricing
  plan_count: 0
  slug: elyos-ai-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 0
  name: Elyos AI Rate Limits
  slug: elyos-ai-rate-limits
score:
  band: emerging
  composite: 14.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.03
      facet: regulatory
      mean: 17.9
      score: 17.7
      weight: 0.15
    base: 14.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.17
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 2.4
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 58.9
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 17.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Elyos AI Domain Security
  slug: elyos-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: elyos-ai
tags:
- Company
- Artificial Intelligence
- AI Agents
- Voice AI
- Field Service Management
- Trade
- Customer Service
- Scheduling
website: https://elyos.ai/
---
