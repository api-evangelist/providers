---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/bobyard/plans/bobyard-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bobyard-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://bobyard.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.bobyard.com/get-started/introduction
- group: operate
  title: ''
  type: Support
  url: https://docs.bobyard.com/get-started/support
- group: company
  title: ''
  type: Blog
  url: https://www.bobyard.com/blogs/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.bobyard.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://app.bobyard.com/
- group: start
  title: ''
  type: Login
  url: https://app.bobyard.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bobyard.com/legal/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bobyard.com/legal/privacy-policy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.bobyard.com
- group: design
  href: https://artifacts.apis.io/bobyard/lifecycle/bobyard-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/bobyard-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/bobyard/llms/bobyard-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bobyard-llms.txt
- group: auth
  href: https://artifacts.apis.io/bobyard/security/bobyard-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bobyard-domain-security.yml
- group: other
  href: https://artifacts.apis.io/bobyard/privacy/bobyard-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bobyard-privacy-policy.yml
created: '2026-07-17'
description: Bobyard is an AI takeoff and estimating software company for the construction industry. Its platform reads construction drawings and blueprints to automatically extract quantities and organize takeoffs, cutting manual estimation work by 50-90% for trade contractors in landscaping, electrical, plumbing, mechanical, and finishes. Trained on millions of drawings, Bobyard automates AI takeoff, manual takeoff, OC conversions, and estimate generation so contractors can increase bid capacity without expanding estimating staff. Bobyard was surfaced as a portfolio company of 8vc and added to the API Evangelist network. It publishes product documentation and a live status page (including an Inference API component) but does not currently expose a public developer API, OpenAPI, or SDKs.
image: https://www.bobyard.com/share-image.png
layout: provider
modified: '2026-07-18'
name: Bobyard
nav: Providers
network: true
overview: 'Bobyard is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Construction, Construction Technology, Estimating, and Takeoff.


  Bobyard''s developer surface includes documentation, support, engineering blog, pricing, signup flow, and 10 more developer resources.'
plans:
- name: Bobyard Plans Pricing
  plan_count: 0
  slug: bobyard-plans-pricing
random_paper: 19
score:
  band: emerging
  composite: 13.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 14.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.69
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 11.9
  previous_composite: 13.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bobyard/bobyard-2026-07-25T203527.png
security:
- kind: domain-security
  name: Bobyard Domain Security
  slug: bobyard-domain-security
  summary_line: TLSv1.3 · DMARC
slug: bobyard
tags:
- Company
- Construction
- Construction Technology
- Estimating
- Takeoff
- Artificial Intelligence
- Contractors
- Preconstruction
website: https://bobyard.com
---
