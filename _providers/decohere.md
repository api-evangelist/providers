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
  href: https://artifacts.apis.io/decohere/plans/decohere-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/decohere-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/decohere/hosts/decohere-hosts.yml
  title: ''
  type: Hosts
  url: hosts/decohere-hosts.yml
- group: other
  href: https://artifacts.apis.io/decohere/vendors/decohere-vendors.yml
  title: ''
  type: Vendors
  url: vendors/decohere-vendors.yml
- group: auth
  href: https://artifacts.apis.io/decohere/security/decohere-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/decohere-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.decohere.co/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.decohere.co/pricing
- group: operate
  title: ''
  type: HelpCenter
  url: https://decohere.notion.site/Decohere-Guide-d07589634dce4e20878819a2fbfba8c1
- group: operate
  title: ''
  type: Support
  url: mailto:support@decohere.co
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.decohere.co/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.decohere.co/privacy
- group: company
  title: ''
  type: Twitter
  url: https://x.com/decohere_ai
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@decohere_ai
- group: other
  title: ''
  type: YCombinator
  url: https://www.ycombinator.com/companies/decohere
created: '2026-12-15'
description: 'Decohere is a Y Combinator-backed consumer generative AI product that markets itself as the "world''s fastest AI generator", letting people create images, video, art and AI characters in real time from a web app, with features such as realtime AI image generation, video generation, a creative upscaler and reference-person generation. It is sold on a free tier plus paid Explorer, Creator and Director credit plans. Decohere does not publish a developer API: its own pricing FAQ answers "Do you have an API?" with "No, we do not offer API access at this time."'
image: https://www.decohere.co/decohere_og.png
layout: provider
modified: '2026-12-15'
name: Decohere
nav: Providers
network: true
overview: 'Decohere is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Generative AI, Image Generation, and Video Generation.


  Decohere''s developer surface includes pricing, support, YouTube channel, and 10 more developer resources.'
plans:
- name: Decohere Plans Pricing
  plan_count: 4
  slug: decohere-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 0
  name: Decohere Rate Limits
  slug: decohere-rate-limits
score:
  band: emerging
  composite: 14.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 17.9
      score: 9.5
      weight: 0.15
    base: 15.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.72
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.8
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 9.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Decohere Domain Security
  slug: decohere-domain-security
  summary_line: TLSv1.3 · HSTS
slug: decohere
tags:
- Company
- Artificial Intelligence
- Generative AI
- Image Generation
- Video Generation
- Real-Time
- Y Combinator
website: https://www.decohere.co/
---
