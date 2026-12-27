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
  score: 19.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: FoodPhoto.AI provides image enhancement API for restaurant menus.
  name: FoodPhoto.AI
  slug: foodphoto-ai
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/foodphoto-ai/plans/foodphoto-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/foodphoto-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/foodphoto-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/foodphoto-ai/conformance/foodphoto-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/foodphoto-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/foodphoto-ai/llms/foodphoto-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/foodphoto-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/foodphoto-ai/well-known/foodphoto-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/foodphoto-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/foodphoto-ai/hosts/foodphoto-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/foodphoto-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/foodphoto-ai/vendors/foodphoto-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/foodphoto-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/foodphoto-ai/security/foodphoto-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/foodphoto-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://foodphoto.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://foodphoto.ai/academy/
- group: commercial
  title: ''
  type: Pricing
  url: https://foodphoto.ai/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://foodphoto.ai/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://foodphoto.ai/privacy/
- group: operate
  title: ''
  type: Support
  url: https://foodphoto.ai/contact/
- group: company
  title: ''
  type: Blog
  url: https://foodphoto.ai/blog/
- group: docs
  title: ''
  type: APIReference
  url: https://foodphoto.ai/studio/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://api.foodphoto.ai/openapi.json
  - status: null
    url: https://foodphoto.ai/openapi.json
  - status: 401
    url: https://foodphoto.ai/mcp
  - status: 200
    url: https://foodphoto.ai/
  reason: partner-login
  state: gated
created: '2026-11-08'
description: FoodPhoto provides AI-enhanced real dish photography for restaurant menus and delivery apps. Users upload phone photos, and the service automatically corrects lighting, background, and cropping to produce multiple sized images suitable for menus, Instagram, Google Business, and various delivery platforms. Pricing starts at $12 for a pack of 10 photos that never expire, targeting restaurants, cafés, and delivery kitchens across the United States. Operated by CodeAustral LLC, Wyoming, USA.
image: https://foodphoto.ai/assets/og/foodphoto-og.jpg
layout: provider
modified: '2026-11-08'
name: FoodPhoto
nav: Providers
network: true
overview: 'FoodPhoto is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Food, Photography, Artificial Intelligence, Restaurant, and Imaging.


  FoodPhoto''s developer surface includes documentation, pricing, support, engineering blog, API reference, and 11 more developer resources.'
plans:
- name: FoodPhoto Plans Pricing
  plan_count: 5
  slug: foodphoto-ai-plans-pricing
random_paper: 25
score:
  band: emerging
  composite: 24.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    base: 23.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.64
  coverage:
    artifact_dirs: 15
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 29.5
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 24.6
  provenance:
    conformance: derived
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/foodphoto-ai/foodphoto-ai-2026-12-08T210425.png
security:
- kind: domain-security
  name: FoodPhoto Domain Security
  slug: foodphoto-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: foodphoto-ai
tags:
- Food
- Photography
- Artificial Intelligence
- Restaurant
- Imaging
website: https://foodphoto.ai/
---
