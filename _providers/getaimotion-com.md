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
    agent_skills: false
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: AI dance video generation API described in the Guides page, allowing upload of a character image and selection of a motion template to produce short silent dance clips.
  name: Get AI Motion API
  slug: get-ai-motion-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/getaimotion-com/plans/getaimotion-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/getaimotion-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/getaimotion-com/conformance/getaimotion-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/getaimotion-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/getaimotion-com/llms/getaimotion-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getaimotion-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/getaimotion-com/well-known/getaimotion-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getaimotion-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/getaimotion-com/hosts/getaimotion-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getaimotion-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/getaimotion-com/vendors/getaimotion-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getaimotion-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getaimotion.com/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://getaimotion.com/support
- group: start
  title: ''
  type: SignUp
  url: https://getaimotion.com/sign-up
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getaimotion.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://getaimotion.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://getaimotion.com/blog
- group: auth
  href: https://artifacts.apis.io/getaimotion-com/security/getaimotion-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getaimotion-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getaimotion.com
- group: docs
  title: ''
  type: Documentation
  url: https://getaimotion.com/mcp-server
- group: docs
  title: ''
  type: Documentation
  url: https://getaimotion.com/llms.txt
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://getaimotion.com/mcp
  - status: 200
    url: https://getaimotion.com
  reason: partner-login
  state: gated
created: '2026-12-13'
description: Get AI Motion provides an AI-powered dance video generator that creates short silent dance clips from a single image of a mascot, plush toy, drawing, 3D character or pet. Users upload a picture, select from eight template moves, and receive a draft video followed by a final high‑resolution version. The service includes credit‑based pricing, free initial credits after email verification, and safeguards to reject real‑person images. It targets creators, brands, and pet owners seeking quick, customizable animated content.
image: https://getaimotion.com/og.jpg
layout: provider
modified: '2026-12-13'
name: Get AI Motion
nav: Providers
network: true
overview: 'Get AI Motion is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Video, Animation, Image Processing, and Creative Tools.


  Get AI Motion''s developer surface includes support, signup flow, pricing, engineering blog, documentation, and 11 more developer resources.'
plans:
- name: Get AI Motion Plans Pricing
  plan_count: 8
  slug: getaimotion-com-plans-pricing
random_paper: 28
score:
  band: emerging
  composite: 24.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.59
      facet: regulatory
      mean: 15.1
      score: 19.0
      weight: 0.15
    base: 24.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.8
  coverage:
    artifact_dirs: 10
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.8
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Get AI Motion Domain Security
  slug: getaimotion-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: getaimotion-com
tags:
- Artificial Intelligence
- Video
- Animation
- Image Processing
- Creative Tools
website: https://getaimotion.com
---
