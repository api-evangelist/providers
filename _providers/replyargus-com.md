---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    auth_clarity: bearer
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Reply Argus API as documented publicly: 7 operations. Contract generated from the documentation by API Evangelist (2026-11-23); not the provider''s own document.'
  name: Reply Argus API
  slug: replyargus-com-api
artifact_total: 6
common:
- group: operate
  href: https://artifacts.apis.io/replyargus-com/rate-limits/replyargus-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/replyargus-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/replyargus-com/plans/replyargus-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/replyargus-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/replyargus-com/rules/replyargus-com-rules.yml
  title: ''
  type: Spectral
  url: rules/replyargus-com-rules.yml
- group: design
  href: https://artifacts.apis.io/replyargus-com/vocabulary/replyargus-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/replyargus-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/replyargus-com/conformance/replyargus-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/replyargus-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/replyargus-com/llms/replyargus-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/replyargus-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/replyargus-com/well-known/replyargus-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/replyargus-com-security.txt
- group: auth
  href: https://artifacts.apis.io/replyargus-com/well-known/replyargus-com-replyargus-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/replyargus-com-replyargus-security.txt
- group: agent
  href: https://artifacts.apis.io/replyargus-com/well-known/replyargus-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/replyargus-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/replyargus-com/hosts/replyargus-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/replyargus-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/replyargus-com/vendors/replyargus-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/replyargus-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.replyargus.com/legal/terms
- group: auth
  title: ''
  type: Security
  url: https://www.replyargus.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.replyargus.com/legal/privacy
- group: start
  title: ''
  type: Login
  url: https://www.replyargus.com/login
- group: docs
  title: ''
  type: APIReference
  url: https://www.replyargus.com/reference/app-review-replies
- group: start
  title: ''
  type: GettingStarted
  url: https://www.replyargus.com/blog/manage-app-reviews-from-claude
- group: auth
  href: https://artifacts.apis.io/replyargus-com/security/replyargus-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/replyargus-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/replyargus-com/security/replyargus-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/replyargus-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.replyargus.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.replyargus.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.replyargus.com/blog
coverage:
  checked: '2026-11-23'
  detail: Provider documentation pages are HTML without any published OpenAPI, GraphQL, or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://www.replyargus.com/reference/app-review-replies
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-23'
description: Reply Argus provides AI‑powered app review management for iOS App Store and Google Play. It helps developers and agencies draft, translate, and publish replies to user reviews across both stores, supporting over 100 languages. The platform offers features such as automated drafting, translation, sentiment analysis, and workflow tools, aiming to improve app ratings and developer‑user communication.
image: https://www.replyargus.com/opengraph-image-pwu6ef?fe72a292f13d83dd
layout: provider
modified: '2026-11-23'
name: Reply Argus
nav: Providers
network: true
overview: 'Reply Argus is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include App Review Management, Artificial Intelligence, Mobile App, and Customer Service.


  The Reply Argus catalog on APIs.io includes 1 Spectral governance ruleset.


  Reply Argus'' developer surface includes API reference, getting-started guide, pricing, engineering blog, and 18 more developer resources.'
plans:
- name: Reply Argus Plans Pricing
  plan_count: 4
  slug: replyargus-com-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 2
  name: Reply Argus Rate Limits
  slug: replyargus-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 73
  extends:
  - spectral:oas
  name: Reply Argus API Rules
  rule_count: 32
  severity_counts:
    error: 30
    hint: 0
    info: 1
    warn: 1
  slug: replyargus-com-rules
score:
  band: thin
  composite: 33.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.28
      facet: regulatory
      mean: 15.1
      score: 23.6
      weight: 0.15
    base: 32.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.76
  coverage:
    artifact_dirs: 17
    catalog_earned: 52.8
    catalog_earned_first_party: 20.0
    catalog_gap: 62.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 12.0
    developer_ergonomics: 20.9
    discoverability: 66.1
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.8
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Reply Argus Domain Security
  slug: replyargus-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Reply Argus Vulnerability Disclosure
  slug: replyargus-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: replyargus-com
tags:
- App Review Management
- Artificial Intelligence
- Mobile App
- Customer Service
website: https://www.replyargus.com/
---
