---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Open access
  onboarding: open
  pricing: paid
  public: true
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
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://rtb.network.tpsengage.com/api/sv
  baseurl_source: declared
  description: The Play API from TPS Engage — 1 operation(s) for play.
  name: TPS Engage Play API
  phrasing_intents:
  - id: getPlayByDeviceId
    intent: Get the media to play on a device
    question: What media is queued to play on a device right now?
  phrasing_ops: 1
  slug: tps-engage-play-api
- baseURL: https://rtb.network.tpsengage.com/api/sv
  baseurl_source: declared
  description: The Prefetch API from TPS Engage — 1 operation(s) for prefetch.
  name: TPS Engage Prefetch API
  phrasing_intents:
  - id: getPrefetchByDeviceId
    intent: Get media to prefetch for a device
    question: What media is scheduled to be prefetched for a device?
  phrasing_ops: 1
  slug: tps-engage-prefetch-api
artifact_total: 13
collections:
- collection_type: open
  name: Blindspot Pull Play API
  slug: open-tps-engage-play-api
- collection_type: open
  name: Blindspot Pull Play Prefetch API
  slug: open-tps-engage-prefetch-api
common:
- group: agent
  href: https://artifacts.apis.io/tps-engage/mcp/tps-engage-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/tps-engage-mcp.yml
- group: other
  href: https://artifacts.apis.io/tps-engage/overlays/tps-engage-blindspot-pull-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tps-engage-blindspot-pull-api-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/tps-engage/security/tps-engage-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tps-engage-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://seeblindspot.com/
- group: docs
  title: ''
  type: Documentation
  url: https://tpsengage.github.io/BlindspotPullApi/
- group: docs
  title: ''
  type: APIReference
  url: https://tpsengage.github.io/BlindspotPullApi/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/TPSEngage
- group: operate
  title: ''
  type: Support
  url: https://seeblindspot.com/contact/
- group: commercial
  title: ''
  type: Pricing
  url: https://seeblindspot.com/dooh-pricing-index/
- group: start
  title: ''
  type: SignUp
  url: https://portal.seeblindspot.com/join
- group: start
  title: ''
  type: Login
  url: https://portal.seeblindspot.com/auth/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://seeblindspot.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://seeblindspot.com/privacy-policy/
- group: start
  title: ''
  type: GettingStarted
  url: https://seeblindspot.com/create-your-first-campaign-in-less-than-5-minutes-step-by-step/
- group: agent
  href: https://artifacts.apis.io/tps-engage/llms/tps-engage-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tps-engage-llms.txt
- group: build
  href: https://artifacts.apis.io/tps-engage/packages/tps-engage-packages.yml
  title: ''
  type: Packages
  url: packages/tps-engage-packages.yml
- group: agent
  href: https://artifacts.apis.io/tps-engage/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/tps-engage/authentication/tps-engage-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tps-engage-authentication.yml
- group: design
  href: https://artifacts.apis.io/tps-engage/conventions/tps-engage-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tps-engage-conventions.yml
- group: design
  href: https://artifacts.apis.io/tps-engage/lifecycle/tps-engage-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tps-engage-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/tps-engage/plans/tps-engage-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tps-engage-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/tps-engage/rate-limits/tps-engage-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tps-engage-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/tps-engage/examples/tps-engage-examples.yml
  title: ''
  type: Examples
  url: examples/tps-engage-examples.yml
- group: auth
  href: https://artifacts.apis.io/tps-engage/security/tps-engage-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/tps-engage-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/tps-engage/security/tps-engage-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/tps-engage-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/tps-engage/security/tps-engage-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/tps-engage-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/tps-engage/security/tps-engage-trust-center.yml
  title: ''
  type: Compliance
  url: security/tps-engage-trust-center.yml
- group: commercial
  href: https://artifacts.apis.io/tps-engage/terms/tps-engage-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tps-engage-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tps-engage/privacy/tps-engage-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tps-engage-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tps-engage/eligibility/tps-engage-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tps-engage-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/tps-engage/ai-preferences/tps-engage-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/tps-engage-ai-preferences.yml
created: '2026-07-17'
description: 'TPS Engage, LLC operates Blindspot (seeblindspot.com), a self-serve programmatic digital out-of-home (DOOH) advertising platform: 3,000,000+ digital billboards and screens in 50+ countries bookable by the exact hour, with pay-per-play pricing, no minimums, and an agentic AI media planner (Blinky). The company publishes one public API — the Blindspot Pull API, the device-facing surface screen owners use to pull the creative to play, prefetch media, and log verified proof-of-play — documented with an OpenAPI 3.0 spec on the TPSEngage GitHub org. Originally added to the API Evangelist network as a Techstars portfolio lead, this profile has been enriched from Blindspot''s public surface.'
finops:
- has_sources: true
  method: derived
  name: TPS Engage Finops
  primary_unit: play
  service_category: ''
  slug: tps-engage-finops
  template: false
image: https://seeblindspot.com/wp-content/uploads/APU.COM-_The-One-Times-Square-NYC-Blindspot-1-1.jpg
layout: provider
modified: '2026-08-13'
name: TPS Engage
nav: Providers
network: true
overview: 'TPS Engage publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Play API and Prefetch API. Tagged areas include Company, Advertising, Digital Out Of Home, Digital Billboards, and Programmatic Advertising.


  The TPS Engage catalog on APIs.io includes 1 Spectral governance ruleset.


  TPS Engage''s developer surface includes documentation, API reference, support, pricing, signup flow, getting-started guide, authentication, and 24 more developer resources.'
plans:
- name: TPS Engage Plans Pricing
  plan_count: 5
  slug: tps-engage-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 0
  name: TPS Engage Rate Limits
  slug: tps-engage-rate-limits
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: TPS Engage API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: tps-engage-rules
score:
  band: strong
  composite: 56.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 15.1
      score: 35.6
      weight: 0.15
    base: 53.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.87
  coverage:
    artifact_dirs: 34
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 93.6
    contract_governance: 31.8
    contract_quality: 51.6
    developer_ergonomics: 45.9
    discoverability: 73.2
    operational_transparency: 14.3
  previous_composite: 56.9
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/tps-engage/tps-engage-2026-08-17T082415.png
security:
- kind: authentication
  name: TPS Engage Authentication
  slug: tps-engage-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: TPS Engage Domain Security
  slug: tps-engage-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: TPS Engage Vulnerability Disclosure
  slug: tps-engage-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: TPS Engage Trust Center
  slug: tps-engage-trust-center
  summary_line: trust center published
skill_count: 1
skills:
- name: tps-engage-play-and-log-media
  slug: tps-engage-play-and-log-media
  url: https://artifacts.apis.io/tps-engage/skills/tps-engage-play-and-log-media.md
slug: tps-engage
tags:
- Company
- Advertising
- Digital Out Of Home
- Digital Billboards
- Programmatic Advertising
- Media Buying
- Out-of-Home
website: https://seeblindspot.com/
---
