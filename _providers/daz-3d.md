---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    mcp_server: platform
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
  score: 4.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/daz-3d/security/daz-3d-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/daz-3d-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.daz3d.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.daz3d.com/start
- group: docs
  title: ''
  type: APIReference
  url: https://docs.daz3d.com/public/software/dazstudio/4/referenceguide/scripting/api_reference/start
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.daz3d.com/public/software/dazstudio/4/referenceguide/scripting/start
- group: build
  title: ''
  type: SDK
  url: https://www.daz3d.com/daz-studio-4-5-sdk
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/daz3d
- group: company
  title: ''
  type: Blog
  url: https://blog.daz3d.com/
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.daz3d.com/feed/
- group: operate
  title: ''
  type: Support
  url: https://www.daz3d.com/help
- group: operate
  title: ''
  type: Community
  url: https://www.daz3d.com/forums
- group: commercial
  title: ''
  type: Pricing
  url: https://www.daz3d.com/daz-plus
- group: start
  title: ''
  type: SignUp
  url: https://www.daz3d.com/customer/account/create/
- group: start
  title: ''
  type: Login
  url: https://www.daz3d.com/customer/account/login/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.daz3d.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.daz3d.com/privacy-policy
- group: operate
  href: https://artifacts.apis.io/daz-3d/changelog/daz-3d-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/daz-3d-changelog.yml
- group: build
  href: https://artifacts.apis.io/daz-3d/packages/daz-3d-packages.yml
  title: ''
  type: Packages
  url: packages/daz-3d-packages.yml
- group: build
  href: https://artifacts.apis.io/daz-3d/packages/daz-3d-packages.yml
  title: ''
  type: SDKs
  url: packages/daz-3d-packages.yml
- group: design
  href: https://artifacts.apis.io/daz-3d/lifecycle/daz-3d-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/daz-3d-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/daz-3d/conformance/daz-3d-conformance.yml
  title: ''
  type: Conformance
  url: conformance/daz-3d-conformance.yml
- group: agent
  href: https://artifacts.apis.io/daz-3d/llms/daz-3d-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/daz-3d-llms.txt
- group: commercial
  href: https://artifacts.apis.io/daz-3d/plans/daz-3d-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/daz-3d-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/daz-3d/rate-limits/daz-3d-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/daz-3d-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/daz-3d/terms/daz-3d-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/daz-3d-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/daz-3d/privacy/daz-3d-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/daz-3d-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/daz-3d/eligibility/daz-3d-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/daz-3d-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/daz-3d/ai-preferences/daz-3d-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/daz-3d-ai-preferences.yml
coverage:
  checked: '2026-08-12'
  detail: Daz 3D publishes a complete, public DAZ Script API reference and its own DSON JSON file format spec as human-readable DokuWiki pages, but ships no OpenAPI, GraphQL SDL, AsyncAPI, Postman collection or JSON Schema anywhere — and api.daz3d.com, the only API-shaped hostname it owns, 302s every path to the marketing site root.
  evidence:
  - status: 302
    url: https://api.daz3d.com/openapi.json
  - status: 404
    url: https://www.daz3d.com/openapi.json
  - status: 404
    url: https://www.daz3d.com/rest/all/schema?services=all
  - status: 200
    url: https://docs.daz3d.com/public/dson_spec/start
  - status: 404
    url: https://www.daz3d.com/.well-known/agent-card.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-08-12'
description: 'Daz 3D is a Salt Lake City based 3D content and software company best known for Daz Studio, a free figure posing, morphing and rendering application, and for the Genesis line of morphable 3D human figures. The company runs a large first-party and marketplace store of 3D characters, clothing, props and environments, publishes the DSON (Daz Scene Object Notation) JSON-based scene file format, and licenses synthetic 3D character datasets for AI training through the surface that was formerly the Tafi brand. Its developer surface is an application SDK rather than a web API: a free C++ plug-in SDK, the DAZ Script ECMAScript scripting API documented in the public Daz Documentation Center, and open-source Daz-to-Blender / Unity / Unreal / Maya / Cinema 4D / 3ds Max bridge plug-ins published on GitHub. No public REST, GraphQL or event API is published.'
image: https://www.daz3d.com/static/images/logo/share.png
layout: provider
modified: '2026-08-12'
name: DAZ 3D
nav: Providers
network: true
overview: 'DAZ 3D is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include 3D, 3D Content, Digital Assets, Graphics, and Rendering.


  DAZ 3D''s developer surface includes documentation, API reference, getting-started guide, SDKs, engineering blog, support, pricing, and 21 more developer resources.'
plans:
- name: DAZ 3D Plans Pricing
  plan_count: 3
  slug: daz-3d-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 0
  name: DAZ 3D Rate Limits
  slug: daz-3d-rate-limits
score:
  band: thin
  composite: 32.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 32.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.46
  coverage:
    artifact_dirs: 18
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 41.9
    discoverability: 48.3
    operational_transparency: 19.0
  previous_composite: 32.5
  provenance:
    conformance: first-party
    mcp: third-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/daz-3d/daz-3d-2026-09-02T145219.png
security:
- kind: domain-security
  name: DAZ 3D Domain Security
  slug: daz-3d-domain-security
  summary_line: TLSv1.3 · DMARC
slug: daz-3d
tags:
- 3D
- 3D Content
- Digital Assets
- Graphics
- Rendering
- Avatars
- Game Development
- AI Training Data
- Marketplace
- SDK
- Desktop Software
- Creator Tools
website: https://www.daz3d.com/
---
