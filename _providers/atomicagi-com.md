---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Atomic AGI provides SEO analytics and AI search APIs as documented.
  name: Atomic AGI API
  slug: atomic-agi-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/atomicagi-com/plans/atomicagi-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/atomicagi-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/atomicagi-com/conventions/atomicagi-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/atomicagi-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/atomicagi-com/authentication/atomicagi-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/atomicagi-com-authentication.yml
- group: agent
  href: https://artifacts.apis.io/atomicagi-com/llms/atomicagi-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/atomicagi-com-llms.txt
- group: other
  href: https://artifacts.apis.io/atomicagi-com/a2a/atomicagi-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/atomicagi-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/atomicagi-com/well-known/atomicagi-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/atomicagi-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/atomicagi-com/hosts/atomicagi-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/atomicagi-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/atomicagi-com/vendors/atomicagi-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/atomicagi-com-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.atomicagi.com/quickstart
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/atomicagi
- group: auth
  href: https://artifacts.apis.io/atomicagi-com/security/atomicagi-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/atomicagi-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.atomicagi.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.atomicagi.com/settings/profile/mcp
- group: commercial
  title: ''
  type: Pricing
  url: https://www.atomicagi.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.atomicagi.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.atomicagi.com/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.atomicagi.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.atomicagi.com/contact
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.atomicagi.com
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/atomicagi/atomic-mcp
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://docs.atomicagi.com/mcp
  - status: 401
    url: https://app.atomicagi.com/api/mcp
  - status: 200
    url: https://www.atomicagi.com
  reason: partner-login
  state: gated
created: '2026-11-16'
description: Atomic AGI provides an SEO analytics and AI agents platform that helps businesses track and improve their visibility in AI-driven search results such as ChatGPT and Google. The service offers features like AI search tracking, technical SEO audits, competitor benchmarking, and modular reporting dashboards. It targets marketers, SEO specialists, and product teams looking to understand and optimize how large language models surface their content. By combining big data with AI agents, Atomic AGI delivers actionable insights, automated recommendations, and a knowledge base to enhance organic and AI search performance.
image: https://cdn.prod.website-files.com/67b32f3af0736791cf107e7d/6a62534b2936789032e59d30_atomic%20og.png
layout: provider
modified: '2026-11-16'
name: Atomic AGI
nav: Providers
network: true
overview: 'Atomic AGI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include SEO, Artificial Intelligence, Analytics, Marketing, and Search.


  Atomic AGI''s developer surface includes authentication, getting-started guide, documentation, pricing, engineering blog, support, and 14 more developer resources.'
plans:
- name: Atomic AGI Plans Pricing
  plan_count: 5
  slug: atomicagi-com-plans-pricing
random_paper: 26
score:
  band: thin
  composite: 28.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 28.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.99
  coverage:
    artifact_dirs: 15
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 55.1
    discoverability: 64.3
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/atomicagi-com/atomicagi-com-2026-12-08T193203.png
security:
- kind: authentication
  name: Atomic AGI Authentication
  slug: atomicagi-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Atomic AGI Domain Security
  slug: atomicagi-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: atomicagi-com
tags:
- SEO
- Artificial Intelligence
- Analytics
- Marketing
- Search
- Company
website: https://www.atomicagi.com
---
