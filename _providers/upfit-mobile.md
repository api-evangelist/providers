---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - security
  trial: true
  try_now: true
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
    mcp_server: documented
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
  score: 3.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'A public, read-only Model Context Protocol server over Streamable HTTP that builds a no-equipment bodyweight home workout the way the Upfit iPhone app does, returns the spoken form cues Upfit''s coach '
  name: Upfit MCP Server
  slug: upfit-mcp-server
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/upfit-mobile/plans/upfit-mobile-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/upfit-mobile-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/upfit-mobile/integrations/upfit-mobile-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/upfit-mobile-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/upfit-mobile/llms/upfit-mobile-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/upfit-mobile-llms.txt
- group: other
  href: https://artifacts.apis.io/upfit-mobile/hosts/upfit-mobile-hosts.yml
  title: ''
  type: Hosts
  url: hosts/upfit-mobile-hosts.yml
- group: other
  href: https://artifacts.apis.io/upfit-mobile/vendors/upfit-mobile-vendors.yml
  title: ''
  type: Vendors
  url: vendors/upfit-mobile-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.upfit.mobile/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://www.upfit.mobile/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.upfit.mobile/privacy-policy
- group: auth
  href: https://artifacts.apis.io/upfit-mobile/security/upfit-mobile-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/upfit-mobile-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.upfit.mobile/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.upfit.mobile/is-upfit-free
- group: docs
  title: ''
  type: Documentation
  url: https://www.upfit.mobile/ai-assistants
created: '2026-11-27'
description: UpFit, Inc. offers an iPhone app that uses the front camera to count reps and give spoken form cues during bodyweight home workouts. Pose tracking runs on the phone and video is never recorded or uploaded. The app is free to download; new accounts get 3 days of full access without a card, then a monthly or yearly subscription. UpFit also runs a public, read-only MCP server at https://www.upfit.mobile/mcp, with no account or API key, that AI assistants such as Claude and ChatGPT can call to build a bodyweight home workout and read the form cues the Upfit coach speaks.
image: https://www.upfit.mobile/mockups/duo-iphone-17-pro-silver-mockup.png
layout: provider
mcp_servers:
- description: UpFit's public, read-only MCP server. It builds a no-equipment bodyweight home workout the way the Upfit iPhone app does, returns the form cues Upfit's coach speaks for an exercise, lists the exercise
  name: Upfit MCP Server
  slug: upfit
modified: '2026-12-06'
name: UpFit, Inc.
nav: Providers
network: true
overview: 'UpFit, Inc. is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Fitness, Artificial Intelligence, Mobile App, Health, and iOS.


  UpFit, Inc.''s developer surface includes support, pricing, documentation, and 9 more developer resources.'
plans:
- name: UpFit, Inc. Plans Pricing
  plan_count: 3
  slug: upfit-mobile-plans-pricing
random_paper: 29
score:
  band: emerging
  composite: 19.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.59
      facet: regulatory
      mean: 12.1
      score: 8.2
      weight: 0.15
    base: 20.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.94
  coverage:
    artifact_dirs: 9
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.9
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: UpFit, Inc. Domain Security
  slug: upfit-mobile-domain-security
  summary_line: TLSv1.3 · HSTS
slug: upfit-mobile
tags:
- Fitness
- Artificial Intelligence
- Mobile App
- Health
- iOS
website: https://www.upfit.mobile/
---
