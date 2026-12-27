---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/grocalo/llms/grocalo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/grocalo-llms.txt
- group: other
  href: https://artifacts.apis.io/grocalo/hosts/grocalo-hosts.yml
  title: ''
  type: Hosts
  url: hosts/grocalo-hosts.yml
- group: build
  href: https://artifacts.apis.io/grocalo/integrations/grocalo-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/grocalo-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/grocalo/vendors/grocalo-vendors.yml
  title: ''
  type: Vendors
  url: vendors/grocalo-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://grocalo.com/
- group: auth
  href: https://artifacts.apis.io/grocalo/security/grocalo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/grocalo-domain-security.yml
- group: start
  title: ''
  type: SignUp
  url: https://grocalo.com/signup
- group: start
  title: ''
  type: Login
  url: https://grocalo.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://grocalo.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://grocalo.com/privacy
- group: agent
  title: ''
  type: LLMsTxt
  url: https://grocalo.com/llms.txt
created: '2026-12-16'
description: Grocalo is a Los Angeles startup, founded in 2026 and backed by Y Combinator (S26), that builds an AI 'brain' that runs content for creators. Its creator operations platform keeps a creator's videos, posts and captions in one searchable library, analyses post performance and audience, and handles distribution and engagement across Instagram, TikTok, YouTube, Facebook, Threads, LinkedIn and Snapchat via those platforms' official APIs. Access is by invitation; Grocalo publishes no public developer API.
image: https://grocalo.com/grocalo_logo.png
layout: provider
modified: '2026-12-16'
name: Grocalo
nav: Providers
network: true
overview: 'Grocalo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Creator Economy, Artificial Intelligence, Social Media, and Content Management.


  Grocalo''s developer surface includes signup flow and 10 more developer resources.'
plans:
- name: Grocalo Plans Pricing
  plan_count: 0
  slug: grocalo-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 0
  name: Grocalo Rate Limits
  slug: grocalo-rate-limits
score:
  band: minimal
  composite: 10.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 15.1
      score: 10.8
      weight: 0.15
    base: 11.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.44
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.5
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Grocalo Domain Security
  slug: grocalo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: grocalo
tags:
- Company
- Creator Economy
- Artificial Intelligence
- Social Media
- Content Management
- Marketing
- Y Combinator
website: https://grocalo.com/
---
