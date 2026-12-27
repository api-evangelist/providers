---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    agentic_access: derived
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
  score: 6.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Bitcall Agentic Access
  operation_count: 1
  slug: bitcall-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 1
apis:
- description: Rent numbers and receive one-time passcodes via the Bitcall OTP API.
  name: OTP
  slug: otp
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/bitcall/agentic-access/bitcall-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bitcall-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/bitcall/rate-limits/bitcall-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bitcall-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/bitcall/rules/bitcall-rules.yml
  title: ''
  type: Spectral
  url: rules/bitcall-rules.yml
- group: design
  href: https://artifacts.apis.io/bitcall/conventions/bitcall-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bitcall-conventions.yml
- group: auth
  href: https://artifacts.apis.io/bitcall/authentication/bitcall-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bitcall-authentication.yml
- group: design
  href: https://artifacts.apis.io/bitcall/conformance/bitcall-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bitcall-conformance.yml
- group: agent
  href: https://artifacts.apis.io/bitcall/llms/bitcall-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bitcall-llms.txt
- group: other
  href: https://artifacts.apis.io/bitcall/hosts/bitcall-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bitcall-hosts.yml
- group: other
  href: https://artifacts.apis.io/bitcall/vendors/bitcall-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bitcall-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bitcall.io/legal/terms
- group: operate
  title: ''
  type: Support
  url: https://bitcall.io/help-center
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bitcall.io/legal/privacy
- group: start
  title: ''
  type: Login
  url: https://panel.bitcall.io/en/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.bitcall.io
- group: company
  title: ''
  type: Blog
  url: https://bitcall.io/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.bitcall.io/docs/quickstart
- group: auth
  href: https://artifacts.apis.io/bitcall/security/bitcall-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bitcall-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bitcall.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.bitcall.io
- group: commercial
  href: https://artifacts.apis.io/bitcall/terms/bitcall-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bitcall-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bitcall/privacy/bitcall-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bitcall-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bitcall/eligibility/bitcall-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bitcall-eligibility.yml
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://bitcall.io
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-03'
description: Bitcall provides a self‑service telecom platform offering cheap international voice termination, virtual numbers, SMS OTP verification, eSIM data plans, HLR/number lookup and account balance services, all accessible via a unified API key. Users can rent numbers, send bulk SMS, obtain one‑time passcodes, and manage eSIM subscriptions through the Bitcall API gateway.
image: https://bitcall.io/images/og/bitcall-home-en.jpg
layout: provider
modified: '2026-10-03'
name: Bitcall
nav: Providers
network: true
overview: 'Bitcall is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Telecommunications, VoIP, SMS, and eSIM.


  The Bitcall catalog on APIs.io includes 1 Spectral governance ruleset.


  Bitcall''s developer surface includes authentication, support, engineering blog, getting-started guide, documentation, and 17 more developer resources.'
random_paper: 11
rate_limits:
- limit_count: 1
  name: Bitcall Rate Limits
  slug: bitcall-rate-limits
rules:
- authorship: generated
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: Bitcall API Rules
  rule_count: 10
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 1
  slug: bitcall-rules
score:
  band: thin
  composite: 28.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 20.4
      score: 17.0
      weight: 0.15
    base: 28.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.99
  coverage:
    artifact_dirs: 18
    catalog_earned: 44.5
    catalog_earned_first_party: 8.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 48.8
    discoverability: 64.3
    operational_transparency: 19.0
  previous_composite: 28.0
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bitcall/bitcall-2026-11-03T121812.png
security:
- kind: authentication
  name: Bitcall Authentication
  slug: bitcall-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Bitcall Domain Security
  slug: bitcall-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bitcall
tags:
- Telecommunications
- VoIP
- SMS
- eSIM
website: https://bitcall.io
---
