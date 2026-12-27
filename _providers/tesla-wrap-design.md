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
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Tesla Wrap Designer provides a web-based 3D wrap design tool for Tesla vehicles, with pricing and membership plans.
  name: Tesla Wrap Designer API
  slug: tesla-wrap-designer-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/tesla-wrap-design/plans/tesla-wrap-design-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tesla-wrap-design-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/tesla-wrap-design/changelog/tesla-wrap-design-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/tesla-wrap-design-changelog.yml
- group: agent
  href: https://artifacts.apis.io/tesla-wrap-design/llms/tesla-wrap-design-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tesla-wrap-design-llms.txt
- group: agent
  href: https://artifacts.apis.io/tesla-wrap-design/well-known/tesla-wrap-design-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tesla-wrap-design-well-known.yml
- group: other
  href: https://artifacts.apis.io/tesla-wrap-design/hosts/tesla-wrap-design-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tesla-wrap-design-hosts.yml
- group: other
  href: https://artifacts.apis.io/tesla-wrap-design/vendors/tesla-wrap-design-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tesla-wrap-design-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tesla-wrap.design/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tesla-wrap.design/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://tesla-wrap.design/changelog
- group: company
  title: ''
  type: Blog
  url: https://tesla-wrap.design/blog
- group: auth
  href: https://artifacts.apis.io/tesla-wrap-design/security/tesla-wrap-design-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tesla-wrap-design-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tesla-wrap.design/
- group: commercial
  title: ''
  type: Pricing
  url: https://tesla-wrap.design/pricing
- group: operate
  title: ''
  type: Support
  url: https://tesla-wrap.design/contact
- group: start
  title: ''
  type: GettingStarted
  url: https://tesla-wrap.design/gallery
coverage:
  detail: The provider's documentation pages are HTML without any OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL specifications.
  evidence:
  - status: 200
    url: https://tesla-wrap.design/pricing
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-26'
description: Tesla Wraps provides a free gallery and custom 3D wrap designer for Tesla vehicles, including Model 3, Y, S, X and Cybertruck. Users can browse community‑created wraps, generate new designs with AI assistance, and preview them in an interactive 3D viewer. The platform aims to simplify vehicle personalization and inspire creative wrap ideas for Tesla owners.
image: https://tesla-wrap.design/og-image.png
layout: provider
modified: '2026-11-26'
name: Tesla Wraps
nav: Providers
network: true
overview: 'Tesla Wraps is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Design, Automotive, 3D, and Artificial Intelligence.


  Tesla Wraps'' developer surface includes changelog, engineering blog, pricing, support, getting-started guide, and 10 more developer resources.'
plans:
- name: Tesla Wraps Plans Pricing
  plan_count: 3
  slug: tesla-wrap-design-plans-pricing
random_paper: 23
score:
  band: emerging
  composite: 22.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 22.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.08
  coverage:
    artifact_dirs: 13
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 64.3
    operational_transparency: 14.3
  previous_composite: 22.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Tesla Wraps Domain Security
  slug: tesla-wrap-design-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tesla-wrap-design
tags:
- Company
- Design
- Automotive
- 3D
- Artificial Intelligence
website: https://tesla-wrap.design/
---
