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
- group: commercial
  href: https://artifacts.apis.io/socian-ai/plans/socian-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/socian-ai-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/socian-ai/hosts/socian-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/socian-ai-hosts.yml
- group: company
  title: ''
  type: Blog
  url: https://blog.socian.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.socian.ai/
- group: auth
  href: https://artifacts.apis.io/socian-ai/security/socian-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/socian-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://socian.ai
- group: company
  title: ''
  type: About
  url: https://socian.ai/about
- group: commercial
  title: ''
  type: Pricing
  url: https://socian.ai/converse-pricing
- group: company
  title: ''
  type: Partners
  url: https://socian.ai/partners
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/socianai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/socian/
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/socianai
- group: other
  title: ''
  type: Email
  url: mailto:contact@socian.ai
created: '2026-12-22'
description: Socian AI (Socian Ltd., headquartered in Mirpur DOHS, Dhaka, Bangladesh) builds AI and natural language processing technology for mass media and customer intelligence. Its flagship ConsumerBuzz platform turns customer feedback from social media and online sources into business insight through real-time sentiment analysis, topic tracking and competitor benchmarking. Socian Analytics and the Converse conversational AI line round out the portfolio, with Converse offering Bangla and English speech-to-text, text-to-speech, smart search and the Alap conversational assistant on published monthly plans.
image: https://socian.ai/_next/image?url=https%3A%2F%2Fsocianaistorageaccount.blob.core.windows.net%2Fpublic-images%2Flogos%2Fsocian-ai-logo.png&w=384&q=75
layout: provider
modified: '2026-12-24'
name: Socian AI
nav: Providers
network: true
overview: 'Socian AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Natural Language Processing, Sentiment Analysis, and Social Listening.


  Socian AI''s developer surface includes engineering blog, documentation, pricing, and 10 more developer resources.'
plans:
- name: Socian AI Plans Pricing
  plan_count: 2
  slug: socian-ai-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 0
  name: Socian AI Rate Limits
  slug: socian-ai-rate-limits
score:
  band: minimal
  composite: 9.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.68
      facet: regulatory
      mean: 17.9
      score: 0.0
      weight: 0.15
    base: 12.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.56
  coverage:
    artifact_dirs: 10
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 48.2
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
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Socian AI Domain Security
  slug: socian-ai-domain-security
  summary_line: TLSv1.3
slug: socian-ai
tags:
- Company
- Artificial Intelligence
- Natural Language Processing
- Sentiment Analysis
- Social Listening
- Speech-to-Text
- Text-to-Speech
- Conversational AI
- Bangla
- Customer Intelligence
website: https://socian.ai
---
