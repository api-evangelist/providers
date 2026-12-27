---
access_model:
  confidence: high
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST API for Relaticle CRM platform
  name: Relaticle API
  slug: relaticle-api
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/relaticle-com/rate-limits/relaticle-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/relaticle-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/relaticle-com/plans/relaticle-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/relaticle-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/relaticle-com/json-ld/relaticle-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/relaticle-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/relaticle-com/vocabulary/relaticle-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/relaticle-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/relaticle-com/data-model/relaticle-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/relaticle-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/relaticle-com/authentication/relaticle-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/relaticle-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/relaticle-com/conformance/relaticle-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/relaticle-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/relaticle-com/llms/relaticle-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/relaticle-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/relaticle-com/well-known/relaticle-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/relaticle-com-security.txt
- group: auth
  href: https://artifacts.apis.io/relaticle-com/well-known/relaticle-com-mcp-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/relaticle-com-mcp-security.txt
- group: auth
  href: https://artifacts.apis.io/relaticle-com/well-known/relaticle-com-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/relaticle-com-app-security.txt
- group: auth
  href: https://artifacts.apis.io/relaticle-com/well-known/relaticle-com-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/relaticle-com-api-security.txt
- group: agent
  href: https://artifacts.apis.io/relaticle-com/well-known/relaticle-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/relaticle-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/relaticle-com/hosts/relaticle-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/relaticle-com-hosts.yml
- group: auth
  title: ''
  type: Security
  url: https://relaticle.com/security
- group: company
  title: ''
  type: Newsroom
  url: https://relaticle.com/press
- group: start
  title: ''
  type: Login
  url: https://relaticle.com/login
- group: auth
  href: https://artifacts.apis.io/relaticle-com/security/relaticle-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/relaticle-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/relaticle-com/security/relaticle-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/relaticle-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://relaticle.com/
- group: docs
  title: ''
  type: Documentation
  url: https://relaticle.com/developers
- group: docs
  title: ''
  type: APIReference
  url: https://relaticle.com/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://relaticle.com/help/getting-started/track-a-deal-through-the-pipeline
- group: operate
  title: ''
  type: Support
  url: https://relaticle.com/help
- group: company
  title: ''
  type: Blog
  url: https://relaticle.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/relaticle
- group: commercial
  title: ''
  type: Pricing
  url: https://relaticle.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://relaticle.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://relaticle.com/terms-of-service
created: '2026-11-22'
description: Relaticle provides an open‑source AI‑powered customer relationship management (CRM) system that works with Claude, ChatGPT, and other AI models. It is aimed at users who sell to a named list of companies and offers features such as pipelines, custom attributes, and AI‑assisted data entry. The software can be self‑hosted under AGPL‑3.0 and is priced at $19 per workspace per month with unlimited users and a 14‑day free trial.
image: https://relaticle.com/images/open-graph.jpg?v=5
jsonld:
- class_count: 2
  name: Relaticle Com Context
  property_count: 2
  slug: relaticle-com-context
layout: provider
modified: '2026-11-22'
name: Relaticle, Inc.
nav: Providers
network: true
overview: 'Relaticle, Inc. is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include CRM, AI CRM, Open Source, Sales, and Self-Hosted.


  The Relaticle, Inc. catalog on APIs.io includes 1 JSON-LD context.


  Relaticle, Inc.''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 22 more developer resources.'
plans:
- name: Relaticle, Inc. Plans Pricing
  plan_count: 6
  slug: relaticle-com-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 1
  name: Relaticle, Inc. Rate Limits
  slug: relaticle-com-rate-limits
score:
  band: developing
  composite: 39.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    base: 37.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.88
  coverage:
    artifact_dirs: 18
    catalog_earned: 63.3
    catalog_earned_first_party: 20.0
    catalog_gap: 51.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 8.3
    contract_quality: 7.9
    developer_ergonomics: 46.5
    discoverability: 85.7
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 39.9
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Relaticle, Inc. Authentication
  slug: relaticle-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Relaticle, Inc. Domain Security
  slug: relaticle-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Relaticle, Inc. Vulnerability Disclosure
  slug: relaticle-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: relaticle-com
tags:
- CRM
- AI CRM
- Open Source
- Sales
- Self-Hosted
- Pricing
- Integration
website: https://relaticle.com/
---
