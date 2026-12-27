---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/hello-haven/plans/hello-haven-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hello-haven-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/hello-haven/llms/hello-haven-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hello-haven-llms.txt
- group: other
  href: https://artifacts.apis.io/hello-haven/hosts/hello-haven-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hello-haven-hosts.yml
- group: other
  href: https://artifacts.apis.io/hello-haven/vendors/hello-haven-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hello-haven-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://dev.hellohaven.ai/
- group: auth
  href: https://artifacts.apis.io/hello-haven/security/hello-haven-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hello-haven-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hellohaven.ai/
- group: commercial
  title: ''
  type: Pricing
  url: https://hellohaven.ai/plans
- group: operate
  title: ''
  type: Support
  url: https://hellohaven.ai/support
- group: operate
  title: ''
  type: Contact
  url: https://hellohaven.ai/contact
- group: company
  title: ''
  type: Newsroom
  url: https://hellohaven.ai/press
- group: start
  title: ''
  type: Login
  url: https://app.hellohaven.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hellohaven.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hellohaven.ai/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hello-haven-hq/
- group: other
  title: ''
  type: X
  url: https://x.com/HelloHavenHQ
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@HelloHavenHQ
created: '2026-12-16'
description: 'Hello Haven, Inc. builds Haven, an AI personal assistant that people reach by phone call, voice, email, text, web or app. Haven remembers what users tell it and acts on their behalf: booking, buying, fixing, finding, planning and recalling things. The service is free during its beta and signs users in with their mobile number. The company announced the assistant alongside a $15 million funding round. It publishes no public developer API, documentation or developer portal on its site.'
image: https://my.hellohaven.ai/__l5e/assets-v1/b91e583a-a963-4706-8c85-84cd5f9a9ce5/haven_ogshare_light.jpg
layout: provider
modified: '2026-12-16'
name: Hello Haven
nav: Providers
network: true
overview: 'Hello Haven is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Personal Assistant, Consumer, and Productivity.


  Hello Haven''s developer surface includes documentation, pricing, support, YouTube channel, and 13 more developer resources.'
plans:
- name: Hello Haven Plans Pricing
  plan_count: 1
  slug: hello-haven-plans-pricing
random_paper: 27
score:
  band: emerging
  composite: 18.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.06
      facet: regulatory
      mean: 17.9
      score: 10.8
      weight: 0.15
    base: 19.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.09
  coverage:
    artifact_dirs: 11
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.6
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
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
  name: Hello Haven Domain Security
  slug: hello-haven-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hello-haven
tags:
- Company
- Artificial Intelligence
- Personal Assistant
- Consumer
- Productivity
- Conversational AI
website: https://hellohaven.ai/
---
