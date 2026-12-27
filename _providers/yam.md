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
  href: https://artifacts.apis.io/yam/plans/yam-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/yam-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/yam/llms/yam-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/yam-llms.txt
- group: other
  href: https://artifacts.apis.io/yam/hosts/yam-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/yam-hosts.yml
- group: other
  href: https://artifacts.apis.io/yam/vendors/yam-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/yam-vendors.yml
- group: auth
  href: https://artifacts.apis.io/yam/security/yam-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/yam-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.hiyam.ai/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.hiyam.ai/guide
- group: operate
  title: ''
  type: Support
  url: https://www.hiyam.ai/faq
- group: company
  title: ''
  type: Blog
  url: https://www.hiyam.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.hiyam.ai/pricing
- group: start
  title: ''
  type: Login
  url: https://www.hiyam.ai/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hiyam.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hiyam.ai/privacy
- group: other
  title: ''
  type: X
  url: https://x.com/playhiyam
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/AbEZMTJfQA
created: '2026-12-24'
description: Yam AI (Yamstudio, Inc., backed by Y Combinator) makes interactive AI dating sim and story games aimed at women. Players text with a cast of AI characters that remember what they say and react to their choices, across original worlds and fan-made games set in popular fandoms. Creators can build and share their own games with YAM, the company's building agent. The consumer web app is free to play (18+), with a paid Yam Plus tier. No public developer API is advertised on the site.
image: https://www.hiyam.ai/og-image.png
layout: provider
modified: '2026-12-24'
name: Yam AI
nav: Providers
network: true
overview: 'Yam AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Games, Interactive Fiction, and Consumer.


  Yam AI''s developer surface includes getting-started guide, support, engineering blog, pricing, and 11 more developer resources.'
plans:
- name: Yam AI Plans Pricing
  plan_count: 3
  slug: yam-plans-pricing
random_paper: 7
score:
  band: emerging
  composite: 20.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.33
      facet: regulatory
      mean: 17.9
      score: 9.0
      weight: 0.15
    base: 21.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.27
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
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
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Yam AI Domain Security
  slug: yam-domain-security
  summary_line: TLSv1.3 · HSTS
slug: yam
tags:
- Company
- Artificial Intelligence
- Games
- Interactive Fiction
- Consumer
- Chatbots
- Y Combinator
website: https://www.hiyam.ai/
---
