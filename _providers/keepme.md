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
    well_known_catalog: false
  schema_version: '0.2'
  score: 1.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The provider's documentation does not expose a public machine‑readable API specification; attempts to fetch common OpenAPI endpoints on the API host returned Cloudflare anti‑bot challenges.
  name: Keepme API
  slug: keepme-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/keepme/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/keepme/llms/keepme-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/keepme-llms.txt
- group: other
  href: https://artifacts.apis.io/keepme/hosts/keepme-hosts.yml
  title: ''
  type: Hosts
  url: hosts/keepme-hosts.yml
- group: other
  href: https://artifacts.apis.io/keepme/vendors/keepme-vendors.yml
  title: ''
  type: Vendors
  url: vendors/keepme-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.keepme.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.keepme.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.keepme.ai/blog/pricing-strategies-for-gym-retention
- group: start
  title: ''
  type: Login
  url: https://www.keepme.ai/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.keepme.ai/login
- group: docs
  title: ''
  type: Documentation
  url: https://dev.keepme.ai/
- group: auth
  href: https://artifacts.apis.io/keepme/security/keepme-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/keepme-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.keepme.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.keepme.ai/blog
- group: company
  title: ''
  type: News
  url: https://www.keepme.ai/news
- group: company
  title: ''
  type: Press
  url: https://www.keepme.ai/keepme-in-the-press
created: '2026-11-16'
description: Keepme provides AI-powered agents for multisite fitness and leisure operators, automating sales, retention, member services, voice interactions, and AI search. Their Antares platform offers tools like Nova sales agents, Ember retention agents, Atlas member services, Clarion voice agents, and Beacon AI search, helping gyms increase bookings, grow revenue, and streamline operations. The company emphasizes safe deployment, quick adoption, and comprehensive support through customer success programs and integration options.
image: https://www.keepme.ai/img/asset/YXNzZXRzL29nLWFudGFyZXMtaG9tZS12Mi5qcGc/og-antares-home-v2.jpg?p=seo_pro_og
layout: provider
modified: '2026-11-16'
name: Keepme
nav: Providers
network: true
overview: 'Keepme is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Fitness, Software-as-a-Service, and Automation.


  Keepme''s developer surface includes pricing, documentation, engineering blog, product news, and 11 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 18.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.61
      facet: regulatory
      mean: 15.1
      score: 11.0
      weight: 0.15
    base: 19.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.68
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.2
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.7
  provenance:
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/keepme/keepme-2026-12-08T222610.png
security:
- kind: domain-security
  name: Keepme Domain Security
  slug: keepme-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: keepme
tags:
- Company
- Artificial Intelligence
- Fitness
- Software-as-a-Service
- Automation
website: https://www.keepme.ai/
---
