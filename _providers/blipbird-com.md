---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 56.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Blipbird Agentic Access
  operation_count: 30
  slug: blipbird-com-agentic-access
  summary_line: 30 operations · 1 acting
api_count: 1
apis:
- baseURL: https://api.blipbird.com/v1
  baseurl_source: declared
  description: The account API from Blipbird, for account.
  name: Blipbird Account API
  slug: blipbird-com-account-api
- baseURL: https://api.blipbird.com/v1
  baseurl_source: declared
  description: The Agent sign-up API from Blipbird, for agent sign-up.
  name: Blipbird Agent sign-up API
  slug: blipbird-com-agent-sign-up-api
- baseURL: https://api.blipbird.com/v1
  baseurl_source: declared
  description: The x API from Blipbird, for x.
  name: Blipbird X API
  slug: blipbird-com-x-api
artifact_total: 13
common:
- group: agent
  href: https://artifacts.apis.io/blipbird-com/agentic-access/blipbird-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/blipbird-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/blipbird-com/rate-limits/blipbird-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/blipbird-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/blipbird-com/plans/blipbird-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/blipbird-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/blipbird-com/rules/blipbird-com-rules.yml
  title: ''
  type: Spectral
  url: rules/blipbird-com-rules.yml
- group: design
  href: https://artifacts.apis.io/blipbird-com/json-ld/blipbird-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/blipbird-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/blipbird-com/vocabulary/blipbird-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/blipbird-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/blipbird-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/blipbird-com/data-model/blipbird-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/blipbird-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/blipbird-com/changelog/blipbird-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/blipbird-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/blipbird-com/conventions/blipbird-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/blipbird-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/blipbird-com/conventions/blipbird-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/blipbird-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/blipbird-com/security/blipbird-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/blipbird-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/blipbird-com/authentication/blipbird-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/blipbird-com-authentication.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://blipbird.com/docs/versioning.md
- group: design
  href: https://artifacts.apis.io/blipbird-com/lifecycle/blipbird-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/blipbird-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/blipbird-com/errors/blipbird-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/blipbird-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/blipbird-com/conformance/blipbird-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/blipbird-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/blipbird-com/llms/blipbird-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/blipbird-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/blipbird-com/well-known/blipbird-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/blipbird-com-security.txt
- group: auth
  href: https://artifacts.apis.io/blipbird-com/well-known/blipbird-com-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/blipbird-com-api-security.txt
- group: agent
  href: https://artifacts.apis.io/blipbird-com/well-known/blipbird-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/blipbird-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/blipbird-com/hosts/blipbird-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/blipbird-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/blipbird-com/vendors/blipbird-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/blipbird-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://blipbird.com/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://status.blipbird.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://blipbird.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://blipbird.com/pricing
- group: start
  title: ''
  type: Login
  url: https://blipbird.com/auth/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://blipbird.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://blipbird.com/blog
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.blipbird.com`
- group: docs
  title: ''
  type: APIReference
  url: https://blipbird.com/docs/x
- group: auth
  href: https://artifacts.apis.io/blipbird-com/security/blipbird-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/blipbird-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/blipbird-com/security/blipbird-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/blipbird-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://blipbird.com/
- group: docs
  title: ''
  type: Documentation
  url: https://blipbird.com/docs
created: '2026-12-19'
description: Blipbird provides a cheap social media API for X, allowing developers to search posts, read profiles, retrieve replies, followers, and lists. The service offers a free tier where failed and empty requests incur no cost, and pricing is based per result. It aims to simplify integration with X by exposing a read‑only REST API covering many common endpoints.
image: https://blipbird.com/og/v1/card.png
json_schemas:
- name: DryRun
  property_count: 5
  slug: blipbird-com-dry-run
jsonld:
- class_count: 2
  name: Blipbird Com Context
  property_count: 6
  slug: blipbird-com-context
layout: provider
modified: '2026-12-19'
name: Blipbird
nav: Providers
network: true
overview: 'Blipbird publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Account API, Agent sign-up API, and X API. Tagged areas include Company, Social Media, X, Search, and Free Tier.


  The Blipbird catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Blipbird''s developer surface includes changelog, authentication, pricing, engineering blog, API reference, documentation, and 30 more developer resources.'
plans:
- name: Blipbird Plans Pricing
  plan_count: 6
  slug: blipbird-com-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 1
  name: Blipbird Rate Limits
  slug: blipbird-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Blipbird API Rules
  rule_count: 55
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 5
  slug: blipbird-com-rules
score:
  band: strong
  composite: 60.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.16
  coverage:
    artifact_dirs: 24
    catalog_earned: 73.2
    catalog_earned_first_party: 20.0
    catalog_gap: 41.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 63.9
    developer_ergonomics: 45.8
    discoverability: 83.9
    operational_transparency: 64.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Blipbird Authentication
  slug: blipbird-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Blipbird Domain Security
  slug: blipbird-com-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Blipbird Vulnerability Disclosure
  slug: blipbird-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: search-posts
  slug: blipbird-com-search-posts
  url: https://artifacts.apis.io/blipbird-com/skills/blipbird-com-search-posts.md
slug: blipbird-com
tags:
- Company
- Social Media
- X
- Search
- Free Tier
website: https://blipbird.com/
---
