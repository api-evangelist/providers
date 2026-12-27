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
  band: agent-ready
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
  score: 34.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Mastheads API provides endpoints to list editions, articles, and manage content via full-access keys.
  name: Mastheads API
  slug: mastheads-api
- baseURL: https://api.mastheads.app
  baseurl_source: declared
  description: 'Mastheads API as documented publicly: 11 operations. Contract generated from the documentation by API Evangelist (2026-11-18); not the provider''s own document.'
  name: Mastheads API
  slug: mastheads-app-api
artifact_total: 8
common:
- group: operate
  href: https://artifacts.apis.io/mastheads-app/rate-limits/mastheads-app-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mastheads-app-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/mastheads-app/plans/mastheads-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mastheads-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/mastheads-app/rules/mastheads-app-rules.yml
  title: ''
  type: Spectral
  url: rules/mastheads-app-rules.yml
- group: design
  href: https://artifacts.apis.io/mastheads-app/vocabulary/mastheads-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mastheads-app-vocabulary.yml
- group: auth
  href: https://artifacts.apis.io/mastheads-app/security/mastheads-app-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/mastheads-app-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mastheads-app/authentication/mastheads-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mastheads-app-authentication.yml
- group: design
  href: https://artifacts.apis.io/mastheads-app/conformance/mastheads-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mastheads-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mastheads-app/llms/mastheads-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mastheads-app-llms.txt
- group: auth
  href: https://artifacts.apis.io/mastheads-app/well-known/mastheads-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mastheads-app-security.txt
- group: auth
  href: https://artifacts.apis.io/mastheads-app/well-known/mastheads-app-dash-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mastheads-app-dash-security.txt
- group: agent
  href: https://artifacts.apis.io/mastheads-app/well-known/mastheads-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mastheads-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/mastheads-app/hosts/mastheads-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mastheads-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/mastheads-app/vendors/mastheads-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mastheads-app-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://mastheads.app/trust
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mastheads.app/legal/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://mastheads.app/status
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mastheads.app/legal/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://mastheads.app/pricing
- group: start
  title: ''
  type: Login
  url: https://dash.mastheads.app/signin
- group: docs
  title: ''
  type: Documentation
  url: https://mastheads.app/docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://mastheads.app/changelog
- group: company
  title: ''
  type: Blog
  url: https://mastheads.app/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://mastheads.app/docs/getting-started/quick-start
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.mastheads.app</span
- group: auth
  href: https://artifacts.apis.io/mastheads-app/security/mastheads-app-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mastheads-app-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mastheads-app/security/mastheads-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mastheads-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mastheads.app/
created: '2026-11-18'
description: Mastheads is an autonomous publishing platform that produces source‑backed articles written by real authors. It emphasizes fact‑checked content, inline citations, and editorial control, aiming to counter AI‑generated slop. The service offers a newsroom‑style workflow, content automation tools, and a focus on transparency and credibility in AI‑driven publishing.
image: https://mastheads.app/og.jpg
layout: provider
modified: '2026-11-18'
name: Mastheads
nav: Providers
network: true
overview: 'Mastheads is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Newsroom, Content, and Publishing.


  The Mastheads catalog on APIs.io includes 1 Spectral governance ruleset.


  Mastheads'' developer surface includes authentication, pricing, documentation, changelog, engineering blog, getting-started guide, and 21 more developer resources.'
plans:
- name: Mastheads Plans Pricing
  plan_count: 2
  slug: mastheads-app-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 3
  name: Mastheads Rate Limits
  slug: mastheads-app-rate-limits
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: Mastheads API Rules
  rule_count: 35
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 1
  slug: mastheads-app-rules
score:
  band: developing
  composite: 45.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 15.1
      score: 33.1
      weight: 0.15
    base: 42.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.6
  coverage:
    artifact_dirs: 19
    catalog_earned: 62.8
    catalog_earned_first_party: 20.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 22.0
    contract_quality: 13.5
    developer_ergonomics: 39.5
    discoverability: 83.9
    operational_transparency: 66.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 45.6
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mastheads-app/mastheads-app-2026-12-08T230328.png
security:
- kind: authentication
  name: Mastheads Authentication
  slug: mastheads-app-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Mastheads Domain Security
  slug: mastheads-app-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Mastheads Vulnerability Disclosure
  slug: mastheads-app-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: mastheads-app
tags:
- Company
- Artificial Intelligence
- Newsroom
- Content
- Publishing
website: https://mastheads.app/
---
