---
access_model:
  confidence: medium
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - rate-limits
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
artifact_total: 4
common:
- group: company
  title: ''
  type: Website
  url: https://clicktivated.com/
- group: company
  title: ''
  type: Blog
  url: https://clicktivated.com/blog
- group: operate
  title: ''
  type: Support
  url: https://clicktivated.com/contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://clicktivated.com/legal/terms-conditions
- group: auth
  href: https://artifacts.apis.io/clicktivated/security/clicktivated-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clicktivated-domain-security.yml
- group: docs
  href: https://artifacts.apis.io/clicktivated/graphql/clicktivated-graphql.yml
  title: ''
  type: GraphQL
  url: graphql/clicktivated-graphql.yml
- group: design
  href: https://artifacts.apis.io/clicktivated/components/clicktivated-components.yml
  title: ''
  type: Components
  url: components/clicktivated-components.yml
- group: design
  href: https://artifacts.apis.io/clicktivated/conformance/clicktivated-conformance.yml
  title: ''
  type: Conformance
  url: conformance/clicktivated-conformance.yml
- group: design
  href: https://artifacts.apis.io/clicktivated/conventions/clicktivated-conventions.yml
  title: ''
  type: Conventions
  url: conventions/clicktivated-conventions.yml
- group: design
  href: https://artifacts.apis.io/clicktivated/lifecycle/clicktivated-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/clicktivated-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/clicktivated/packages/clicktivated-packages.yml
  title: ''
  type: Packages
  url: packages/clicktivated-packages.yml
- group: commercial
  href: https://artifacts.apis.io/clicktivated/plans/clicktivated-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/clicktivated-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/clicktivated/rate-limits/clicktivated-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/clicktivated-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/clicktivated/llms/clicktivated-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/clicktivated-llms.txt
- group: commercial
  href: https://artifacts.apis.io/clicktivated/terms/clicktivated-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/clicktivated-terms-of-service.yml
coverage:
  checked: '2026-08-12'
  detail: Clicktivated sells a managed shoppable-video service, not a developer product — its own how-it-works page promises "no complex API setups" — and the only machine surface that exists anywhere is a private Apollo GraphQL endpoint at api.clicktivatedstudio.com/graphql behind the Studio dashboard, which has introspection disabled and no portal, spec, SDK, reference, or key issuance of any kind published for it.
  evidence:
  - status: 404
    url: https://clicktivated.com/api
  - status: 200
    url: https://clicktivated.com/sitemap.xml
  - status: 400
    url: https://api.clicktivatedstudio.com/graphql
  - status: 403
    url: https://api.clicktivatedstudio.com/openapi.json
  - status: 404
    url: https://clicktivated.com/.well-known/agent-card.json
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: Clicktivated is a video technology platform that turns existing video content into interactive, shoppable experiences without re-shooting or re-editing. Its "Activate, Distribute, Optimize" workflow makes any video clickable the same day, deploys it programmatically across DSPs, SSPs, publishers, and direct site embeds, and captures first-party intent signals - item-level and place-level - to improve targeting, measure lift, and drive better performance. The company serves retail brands closing the gap between inspiration and purchase, and tourism brands converting inspiration into itineraries. Founded as Clicktivated Video, Inc. and backed by Techstars, with offices in Detroit, New York, Dubai, and Sydney.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/clicktivated.png
layout: provider
modified: '2026-08-12'
name: Clicktivated
nav: Providers
network: true
overview: 'Clicktivated is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Video, Interactive Video, Shoppable Video, and AdTech.


  Clicktivated''s developer surface includes engineering blog, support, and 13 more developer resources.'
plans:
- name: Clicktivated Plans Pricing
  plan_count: 0
  slug: clicktivated-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 0
  name: Clicktivated Rate Limits
  slug: clicktivated-rate-limits
score:
  band: minimal
  composite: 9.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 15.1
      score: 11.7
      weight: 0.15
    base: 10.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.53
  coverage:
    artifact_dirs: 18
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 9.5
  provenance:
    conformance: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/clicktivated/clicktivated-2026-07-25T205616.png
security:
- kind: authentication
  name: Clicktivated Authentication
  slug: clicktivated-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Clicktivated Domain Security
  slug: clicktivated-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: clicktivated
tags:
- Company
- Video
- Interactive Video
- Shoppable Video
- AdTech
- First-Party Data
- Retail
- Tourism
website: https://clicktivated.com/
---
