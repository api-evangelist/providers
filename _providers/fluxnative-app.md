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
    consent_identity: signal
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: operate
  title: ''
  type: Support
  url: https://fluxnative.app/legal/support
- group: commercial
  href: https://artifacts.apis.io/fluxnative-app/plans/fluxnative-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fluxnative-app-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/fluxnative-app/llms/fluxnative-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fluxnative-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/fluxnative-app/well-known/fluxnative-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fluxnative-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/fluxnative-app/hosts/fluxnative-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fluxnative-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/fluxnative-app/vendors/fluxnative-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fluxnative-app-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/minhcasi
- group: start
  title: ''
  type: GettingStarted
  url: https://fluxnative.app/docs/quickstart
- group: auth
  href: https://artifacts.apis.io/fluxnative-app/security/fluxnative-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fluxnative-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fluxnative.app/
- group: docs
  title: ''
  type: Documentation
  url: https://fluxnative.app/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://fluxnative.app/pricing
- group: company
  title: ''
  type: Blog
  url: https://fluxnative.app/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fluxnative.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fluxnative.app/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://fluxnative.app/status
- group: operate
  title: ''
  type: Changelog
  url: https://fluxnative.app/changelog
- group: company
  title: ''
  type: About
  url: https://fluxnative.app/about
- group: other
  title: ''
  type: Download
  url: https://fluxnative.app/download
coverage:
  checked: '2026-11-08'
  detail: Documentation is public HTML/Markdown but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract was found.
  evidence:
  - status: 200
    url: https://fluxnative.app/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-08'
description: FluxNative is an AI-powered app builder that enables users to create native iOS and Android applications by describing ideas, uploading screenshots, or providing Figma designs. The platform automates code generation, offering a free starter tier and paid plans for advanced features. It targets developers, designers, and businesses seeking rapid mobile app development without extensive coding.
image: https://fluxnative.app/og-fluxnative.png?v=2
layout: provider
modified: '2026-11-08'
name: FluxNative
nav: Providers
network: true
overview: 'FluxNative is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Mobile, App Builder, No-Code, and Low-Code.


  FluxNative''s developer surface includes support, getting-started guide, documentation, pricing, engineering blog, changelog, and 13 more developer resources.'
plans:
- name: FluxNative Plans Pricing
  plan_count: 5
  slug: fluxnative-app-plans-pricing
random_paper: 20
score:
  band: emerging
  composite: 23.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 23.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.66
  coverage:
    artifact_dirs: 14
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 55.4
    operational_transparency: 19.0
  previous_composite: 23.7
  provenance:
    conformance: unknown
    mcp: unknown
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
screenshot: https://apis.io/screenshots/fluxnative-app/fluxnative-app-2026-12-08T210152.png
security:
- kind: domain-security
  name: FluxNative Domain Security
  slug: fluxnative-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: fluxnative-app
tags:
- Artificial Intelligence
- Mobile
- App Builder
- No-Code
- Low-Code
- Company
website: https://fluxnative.app/
---
