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
- description: API for Tonpit AI video studio platform
  name: Tonpit API
  slug: tonpit-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/tonpit-com/plans/tonpit-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tonpit-com-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.tonpit.com/security
- group: agent
  href: https://artifacts.apis.io/tonpit-com/llms/tonpit-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tonpit-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/tonpit-com/well-known/tonpit-com-tonpit-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/tonpit-com-tonpit-security.txt
- group: auth
  href: https://artifacts.apis.io/tonpit-com/well-known/tonpit-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/tonpit-com-security.txt
- group: agent
  href: https://artifacts.apis.io/tonpit-com/well-known/tonpit-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tonpit-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/tonpit-com/hosts/tonpit-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tonpit-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/tonpit-com/vendors/tonpit-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tonpit-com-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.tonpit.com/security
- group: auth
  href: https://artifacts.apis.io/tonpit-com/security/tonpit-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/tonpit-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/tonpit-com/security/tonpit-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/tonpit-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/tonpit-com/security/tonpit-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tonpit-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.tonpit.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.tonpit.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://www.tonpit.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.tonpit.com/blog
- group: operate
  title: ''
  type: Roadmap
  url: https://www.tonpit.com/roadmap
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tonpit.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tonpit.com/terms
coverage:
  checked: '2026-11-26'
  detail: Documentation pages exist but no machine‑readable OpenAPI, GraphQL, AsyncAPI, gRPC or WSDL contracts were found.
  evidence:
  - status: 200
    url: https://www.tonpit.com/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-26'
description: Tonpit is an AI video studio that enables users to create, edit, and publish video content using artificial intelligence. It offers tools for footage generation, animation, voice‑over, music, and timeline editing, all integrated with popular AI agents like Claude and ChatGPT. Users can work with Tonpit’s built‑in agent or connect their own, streamlining video production for marketing, ads, explainer videos, and more.
image: https://www.tonpit.com/opengraph-image?78220ee954979972
layout: provider
modified: '2026-11-26'
name: Tonpit
nav: Providers
network: true
overview: 'Tonpit is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Video, Automation, Creative, and Platform.


  Tonpit''s developer surface includes documentation, pricing, engineering blog, and 16 more developer resources.'
plans:
- name: Tonpit Plans Pricing
  plan_count: 5
  slug: tonpit-com-plans-pricing
random_paper: 34
score:
  band: emerging
  composite: 24.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.06
      facet: regulatory
      mean: 15.1
      score: 28.8
      weight: 0.15
    base: 22.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.63
  coverage:
    artifact_dirs: 12
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 75.0
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Tonpit Domain Security
  slug: tonpit-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Tonpit Vulnerability Disclosure
  slug: tonpit-com-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Tonpit Trust Center
  slug: tonpit-com-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: tonpit-com
tags:
- Artificial Intelligence
- Video
- Automation
- Creative
- Platform
website: https://www.tonpit.com/
---
