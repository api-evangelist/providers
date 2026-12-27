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
    agent_card: flavored
    agent_skills: documented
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 5.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Track and optimize how AI search engines cite, mention, and recommend your brand.
  name: citepath API
  slug: citepath-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/citepath-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/citepath-ai/plans/citepath-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/citepath-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/citepath-ai/conformance/citepath-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/citepath-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/citepath-ai/llms/citepath-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/citepath-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/citepath-ai/a2a/citepath-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/citepath-ai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/citepath-ai/well-known/citepath-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/citepath-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/citepath-ai/hosts/citepath-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/citepath-ai-hosts.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://www.citepath.ai/docs/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://www.citepath.ai/docs/api
- group: auth
  href: https://artifacts.apis.io/citepath-ai/security/citepath-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/citepath-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://citepath.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://www.citepath.ai/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://www.citepath.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.citepath.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.citepath.ai/privacy
- group: company
  title: ''
  type: Blog
  url: https://www.citepath.ai/blog
- group: start
  title: ''
  type: SignUp
  url: https://www.citepath.ai/signup
- group: start
  title: ''
  type: Login
  url: https://www.citepath.ai/login
- group: commercial
  href: https://artifacts.apis.io/citepath-ai/terms/citepath-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/citepath-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/citepath-ai/privacy/citepath-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/citepath-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/citepath-ai/eligibility/citepath-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/citepath-ai-eligibility.yml
created: '2026-11-03'
description: Citepath provides Generative Engine Optimization (GEO) services to help brands track and improve how AI search engines cite, mention, and recommend them. The platform audits technical signals such as llms.txt, JSON‑LD, robots.txt, sitemaps, and feeds, offering a 14‑day free trial and tiered plans for comprehensive AI SEO insights.
image: https://www.citepath.ai/opengraph-image
layout: provider
modified: '2026-11-03'
name: citepath
nav: Providers
network: true
overview: 'citepath is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, SEO, Optimization, Analytics, and Company.


  citepath''s developer surface includes getting-started guide, API reference, documentation, pricing, engineering blog, signup flow, and 15 more developer resources.'
plans:
- name: citepath Plans Pricing
  plan_count: 4
  slug: citepath-ai-plans-pricing
random_paper: 17
score:
  band: thin
  composite: 29.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 29.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.35
  coverage:
    artifact_dirs: 19
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 36.5
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.4
  provenance:
    conformance: derived
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: citepath Domain Security
  slug: citepath-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: citepath-ai
tags:
- Artificial Intelligence
- SEO
- Optimization
- Analytics
- Company
website: https://citepath.ai/
---
