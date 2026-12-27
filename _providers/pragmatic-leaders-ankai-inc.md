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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/pragmatic-leaders-ankai-inc/plans/pragmatic-leaders-ankai-inc-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pragmatic-leaders-ankai-inc-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/pragmatic-leaders-ankai-inc/hosts/pragmatic-leaders-ankai-inc-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pragmatic-leaders-ankai-inc-hosts.yml
- group: auth
  href: https://artifacts.apis.io/pragmatic-leaders-ankai-inc/security/pragmatic-leaders-ankai-inc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pragmatic-leaders-ankai-inc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pragmaticleaders.io/
- group: company
  title: ''
  type: Blog
  url: https://pragmaticleaders.io/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pragmaticleaders.io/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pragmaticleaders.io/terms-conditions/
- group: commercial
  title: ''
  type: Pricing
  url: https://pragmaticleaders.io/truepass-membership-page
- group: company
  title: ''
  type: LinkedIn
  url: https://linkedin.com/company/pragmaticleaders
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@PragmaticLeaders
coverage:
  checked: '2026-12-23'
  detail: pragmaticleaders.io is a JavaScript-rendered marketing and enrollment site for product management courses whose rendered pages, footer and JS bundle link no developer portal, API reference or machine-readable contract, and the second listed domain ostronaut.com does not resolve in DNS.
  evidence:
  - status: 200
    url: https://pragmaticleaders.io/
  - status: 200
    url: https://pragmaticleaders.io/privacy-policy
  - status: 0
    url: https://ostronaut.com/
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Pragmatic Leaders is an India-based product management education company, a product of Ankai Inc (Ankai India Private Limited for users in India), backed by Y Combinator. It runs online training programs, diplomas and certificates in product management and AI for product management, an AI-assisted PM career planner with skill assessment and personalised roadmaps, mentor matching, and the TruePass subscription for workshops and masterclasses. It publishes no public developer program or API.
layout: provider
modified: '2026-12-23'
name: Pragmatic Leaders
nav: Providers
network: true
overview: 'Pragmatic Leaders is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, Product Management, E-Learning, and Career Development.


  Pragmatic Leaders'' developer surface includes engineering blog, pricing, YouTube channel, and 7 more developer resources.'
plans:
- name: Pragmatic Leaders Plans Pricing
  plan_count: 2
  slug: pragmatic-leaders-ankai-inc-plans-pricing
random_paper: 13
score:
  band: emerging
  composite: 12.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.32
      facet: regulatory
      mean: 18.4
      score: 9.6
      weight: 0.15
    base: 13.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.12
  coverage:
    artifact_dirs: 7
    catalog_earned: 33.0
    catalog_earned_first_party: 8.0
    catalog_gap: 82.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 44.6
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Pragmatic Leaders Domain Security
  slug: pragmatic-leaders-ankai-inc-domain-security
  summary_line: TLSv1.3 · DMARC
slug: pragmatic-leaders-ankai-inc
tags:
- Company
- Education
- Product Management
- E-Learning
- Career Development
- Mentorship
website: https://pragmaticleaders.io/
---
