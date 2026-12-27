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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 19.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: build
  href: https://artifacts.apis.io/dropback/integrations/dropback-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/dropback-integration-edges.yml
- group: commercial
  href: https://artifacts.apis.io/dropback/plans/dropback-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dropback-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/dropback/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/dropback/errors/dropback-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/dropback-error-codes.yml
- group: agent
  href: https://artifacts.apis.io/dropback/llms/dropback-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dropback-llms.txt
- group: other
  href: https://artifacts.apis.io/dropback/a2a/dropback-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/dropback-a2a.yml
- group: agent
  href: https://artifacts.apis.io/dropback/well-known/dropback-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dropback-well-known.yml
- group: other
  href: https://artifacts.apis.io/dropback/hosts/dropback-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dropback-hosts.yml
- group: other
  href: https://artifacts.apis.io/dropback/vendors/dropback-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dropback-vendors.yml
- group: auth
  href: https://artifacts.apis.io/dropback/security/dropback-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dropback-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.dropback.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.dropback.com
- group: company
  title: ''
  type: Blog
  url: https://www.dropback.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.dropback.com/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/dropback
- group: start
  title: ''
  type: Login
  url: https://www.dropback.app/
- group: start
  title: ''
  type: SignUp
  url: https://www.dropback.com/demo
- group: operate
  title: ''
  type: Support
  url: mailto:support@dropback.com
- group: auth
  title: ''
  type: Security
  url: https://www.dropback.com/security
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.dropback.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.dropback.com/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/dropback-hq
- group: other
  title: ''
  type: X
  url: https://x.com/dropbackHQ
created: '2026-12-15'
description: Dropback is an AI workspace for collegiate sports front offices. Teams deploy a private, customizable AI across their front office data to discover and evaluate athletes, build statistical scoring models and boards, run analysis, summarize scouting reports, track player contracts and manage cap strategy, across sports including football, basketball, baseball and volleyball. Dropback is backed by Y Combinator and publishes documentation at docs.dropback.com that gives AI agents context on its domain concepts and athlete-evaluation models.
image: https://www.dropback.com/marketing/dropback-ai-og.jpg
layout: provider
modified: '2026-12-15'
name: Dropback
nav: Providers
network: true
overview: 'Dropback is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Sports, Sports Analytics, and College Athletics.


  Dropback''s developer surface includes documentation, engineering blog, pricing, signup flow, support, and 18 more developer resources.'
plans:
- name: Dropback Plans Pricing
  plan_count: 3
  slug: dropback-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 0
  name: Dropback Rate Limits
  slug: dropback-rate-limits
score:
  band: emerging
  composite: 25.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.41
      facet: regulatory
      mean: 18.4
      score: 21.1
      weight: 0.15
    base: 24.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.09
  coverage:
    artifact_dirs: 15
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 4.2
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 58.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.9
  provenance:
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 21.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Dropback Domain Security
  slug: dropback-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: dropback
  slug: dropback-dropback
  url: https://artifacts.apis.io/dropback/skills/dropback-dropback.md
slug: dropback
tags:
- Company
- Artificial Intelligence
- Sports
- Sports Analytics
- College Athletics
- Scouting
- Recruiting
website: https://www.dropback.com
---
