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
    cli: half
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
  score: 20.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API reference page listing endpoints for SEO, backlink, AI visibility, and other services.
  name: VerifiedDR API
  slug: verifieddr-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/verifieddr-com/plans/verifieddr-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/verifieddr-com-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/verifieddr-com/cli/verifieddr-com-cli.yml
  title: ''
  type: CLI
  url: cli/verifieddr-com-cli.yml
- group: auth
  href: https://artifacts.apis.io/verifieddr-com/authentication/verifieddr-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/verifieddr-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/verifieddr-com/conformance/verifieddr-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/verifieddr-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/verifieddr-com/llms/verifieddr-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/verifieddr-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/verifieddr-com/well-known/verifieddr-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/verifieddr-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/verifieddr-com/hosts/verifieddr-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/verifieddr-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/verifieddr-com/vendors/verifieddr-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/verifieddr-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://verifieddr.com/terms
- group: operate
  title: ''
  type: Support
  url: https://verifieddr.com/support
- group: auth
  title: ''
  type: Security
  url: https://verifieddr.com/category/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://verifieddr.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://verifieddr.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://verifieddr.com/category/media
- group: start
  title: ''
  type: Login
  url: https://verifieddr.com/login
- group: company
  title: ''
  type: Blog
  url: https://verifieddr.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://verifieddr.com/api/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://verifieddr.com/agents
- group: auth
  href: https://artifacts.apis.io/verifieddr-com/security/verifieddr-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/verifieddr-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://verifieddr.com/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://verifieddr.com/api/mcp
  - status: 200
    url: https://verifieddr.com/
  reason: partner-login
  state: gated
created: '2026-11-27'
description: VerifiedDR provides a platform to help websites improve their domain rating and trustworthiness by discovering relevant backlink opportunities, offering link exchange proposals, and delivering analytics on AI citations, organic traffic, and ranking improvements. The service includes a free tier with basic SEO reports and paid plans for advanced link building and monitoring features.
image: https://verifieddr.com/og/page/home?v=20260825a
layout: provider
modified: '2026-11-27'
name: VerifiedDR
nav: Providers
network: true
overview: 'VerifiedDR is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include SEO, Backlink, Analytics, Trust, and Domain Rating.


  VerifiedDR''s developer surface includes CLI, authentication, support, pricing, engineering blog, API reference, getting-started guide, and 13 more developer resources.'
plans:
- name: VerifiedDR Plans Pricing
  plan_count: 4
  slug: verifieddr-com-plans-pricing
random_paper: 24
score:
  band: thin
  composite: 33.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    base: 31.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.38
  coverage:
    artifact_dirs: 14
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
    developer_ergonomics: 46.5
    discoverability: 66.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.4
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
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: VerifiedDR Authentication
  slug: verifieddr-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: VerifiedDR Domain Security
  slug: verifieddr-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: verifieddr-com
tags:
- SEO
- Backlink
- Analytics
- Trust
- Domain Rating
website: https://verifieddr.com/
---
