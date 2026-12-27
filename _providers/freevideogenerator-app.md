---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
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
- description: API for FreeVideoGenerator AI video generation service
  name: FreeVideoGenerator API
  slug: freevideogenerator-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/freevideogenerator-app/plans/freevideogenerator-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/freevideogenerator-app-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/freevideogenerator-app/changelog/freevideogenerator-app-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/freevideogenerator-app-changelog.yml
- group: auth
  href: https://artifacts.apis.io/freevideogenerator-app/authentication/freevideogenerator-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/freevideogenerator-app-authentication.yml
- group: design
  href: https://artifacts.apis.io/freevideogenerator-app/conformance/freevideogenerator-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/freevideogenerator-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/freevideogenerator-app/llms/freevideogenerator-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/freevideogenerator-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/freevideogenerator-app/well-known/freevideogenerator-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/freevideogenerator-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/freevideogenerator-app/hosts/freevideogenerator-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/freevideogenerator-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/freevideogenerator-app/vendors/freevideogenerator-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/freevideogenerator-app-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://freevideogenerator.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://freevideogenerator.app/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://freevideogenerator.app/changelog
- group: company
  title: ''
  type: Blog
  url: https://freevideogenerator.app/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://freevideogenerator.app/mcp
- group: auth
  href: https://artifacts.apis.io/freevideogenerator-app/security/freevideogenerator-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/freevideogenerator-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://freevideogenerator.app/
- group: docs
  title: ''
  type: Documentation
  url: https://freevideogenerator.app/about
- group: commercial
  title: ''
  type: Pricing
  url: https://freevideogenerator.app/pricing
coverage:
  checked: '2026-11-09'
  detail: Documentation pages are JavaScript-rendered, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://freevideogenerator.app/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-08'
description: FreeVideoGenerator provides an AI-powered video generation service that transforms text or images into short video clips. Users can start with free starter credits, compare model costs, and download videos without watermarks. The platform offers a product team page detailing AI video creation, pricing of credits, privacy controls, and editorial source management. It includes documentation, pricing, and support resources for developers and creators.
image: https://asset.freevideogenerator.app/media/site-2026-10-18-v1/images/og/freevideogenerator-v2.jpg
layout: provider
modified: '2026-11-08'
name: FreeVideoGenerator
nav: Providers
network: true
overview: 'FreeVideoGenerator is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Video, Generation, Free Credits, and Creator Tools.


  FreeVideoGenerator''s developer surface includes changelog, authentication, engineering blog, getting-started guide, documentation, pricing, and 11 more developer resources.'
plans:
- name: FreeVideoGenerator Plans Pricing
  plan_count: 6
  slug: freevideogenerator-app-plans-pricing
random_paper: 6
score:
  band: thin
  composite: 28.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 27.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.17
  coverage:
    artifact_dirs: 15
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 64.3
    operational_transparency: 14.3
  previous_composite: 28.2
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/freevideogenerator-app/freevideogenerator-app-2026-12-08T210813.png
security:
- kind: authentication
  name: FreeVideoGenerator Authentication
  slug: freevideogenerator-app-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: FreeVideoGenerator Domain Security
  slug: freevideogenerator-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: freevideogenerator-app
tags:
- Artificial Intelligence
- Video
- Generation
- Free Credits
- Creator Tools
website: https://freevideogenerator.app/
---
