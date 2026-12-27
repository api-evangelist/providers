---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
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
    mcp_server: verified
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
  score: 25.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote MCP server (streamable-http) published in the official MCP Registry as ch.cowork24/booking, described there as "Search, price and book Swiss coworking spaces, offices and meeting rooms on cowor
  name: cowork24 Booking MCP Server
  slug: booking-mcp
artifact_total: 7
common:
- group: design
  href: https://artifacts.apis.io/cowork24-ch/conventions/cowork24-ch-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cowork24-ch-conventions.yml
- group: design
  href: https://artifacts.apis.io/cowork24-ch/lifecycle/cowork24-ch-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cowork24-ch-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cowork24-ch/conformance/cowork24-ch-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cowork24-ch-conformance.yml
- group: operate
  href: https://artifacts.apis.io/cowork24-ch/changelog/cowork24-ch-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/cowork24-ch-changelog.yml
- group: auth
  href: https://artifacts.apis.io/cowork24-ch/security/cowork24-ch-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/cowork24-ch-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cowork24-ch/authentication/cowork24-ch-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cowork24-ch-authentication.yml
- group: auth
  href: https://artifacts.apis.io/cowork24-ch/scopes/cowork24-ch-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/cowork24-ch-scopes.yml
- group: agent
  href: https://artifacts.apis.io/cowork24-ch/llms/cowork24-ch-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cowork24-ch-llms.txt
- group: auth
  href: https://artifacts.apis.io/cowork24-ch/well-known/cowork24-ch-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cowork24-ch-security.txt
- group: auth
  href: https://artifacts.apis.io/cowork24-ch/well-known/cowork24-ch-cowork24-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cowork24-ch-cowork24-security.txt
- group: agent
  href: https://artifacts.apis.io/cowork24-ch/well-known/cowork24-ch-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cowork24-ch-well-known.yml
- group: other
  href: https://artifacts.apis.io/cowork24-ch/hosts/cowork24-ch-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cowork24-ch-hosts.yml
- group: build
  href: https://artifacts.apis.io/cowork24-ch/integrations/cowork24-ch-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/cowork24-ch-integration-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.cowork24.ch/
- group: auth
  href: https://artifacts.apis.io/cowork24-ch/security/cowork24-ch-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cowork24-ch-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cowork24-ch/security/cowork24-ch-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cowork24-ch-domain-security.yml
- group: operate
  title: ''
  type: Support
  url: https://www.cowork24.ch/support
- group: operate
  title: ''
  type: FAQ
  url: https://www.cowork24.ch/p/faq
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cowork24.ch/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cowork24.ch/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cowork24-ch/
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/cowork24.ch
- group: commercial
  href: https://artifacts.apis.io/cowork24-ch/terms/cowork24-ch-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cowork24-ch-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cowork24-ch/privacy/cowork24-ch-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cowork24-ch-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cowork24-ch/eligibility/cowork24-ch-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cowork24-ch-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cowork24-ch/ai-preferences/cowork24-ch-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cowork24-ch-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cowork24-ch/data-license/cowork24-ch-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cowork24-ch-data-license.yml
created: '2026-11-04'
description: cowork24 (cowork24.ch) is a Swiss online marketplace for flexible workspace, operated by Pinnacle Interactive GmbH, Herzogstrasse 10, 5000 Aarau, Switzerland. It lists coworking desks (day passes, fixed desks), meeting rooms and private or team offices across Swiss cities such as Zurich, Bern, Basel, Geneva, Lausanne, Lucerne, St. Gallen, Winterthur and Zug, bookable by the hour, day or month with prices in CHF. Space owners list for free; the site is in German (de-CH) and also carries an airport-lounge directory booked through partner LoungePair. cowork24 publishes a remote MCP server (ch.cowork24/booking, https://mcp.cowork24.ch/mcp) in the official MCP Registry for searching, pricing and booking spaces.
image: https://sharetribe-assets.imgix.net/68a32a0c-65b6-47ae-97b1-43643e03bc76/raw/84/b9ca0a2996607da9228d16c9e22035b83cc46a?auto=format&fit=clip&h=630&w=1200&s=fad242b4341fb430bb03e0d45fb2d5d6
layout: provider
modified: '2026-11-04'
name: cowork24
nav: Providers
network: true
overview: 'cowork24 is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Co-Working, Workspace Booking, Meeting Rooms, and Marketplace.


  cowork24''s developer surface includes changelog, authentication, support, FAQ, and 23 more developer resources.'
plans:
- name: cowork24 Plans Pricing
  plan_count: 0
  slug: cowork24-ch-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 0
  name: cowork24 Rate Limits
  slug: cowork24-ch-rate-limits
scopes:
- name: cowork24 Scopes
  scope_count: 1
  slug: cowork24-ch-scopes
  summary_line: 1 scope
score:
  band: thin
  composite: 27.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.93
      facet: regulatory
      mean: 15.1
      score: 41.3
      weight: 0.15
    base: 23.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.35
  coverage:
    artifact_dirs: 22
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 85.0
    operational_transparency: 23.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - switzerland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.3
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: cowork24 Authentication
  slug: cowork24-ch-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: cowork24 Domain Security
  slug: cowork24-ch-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: cowork24 Vulnerability Disclosure
  slug: cowork24-ch-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: cowork24-ch
tags:
- Company
- Co-Working
- Workspace Booking
- Meeting Rooms
- Marketplace
- Switzerland
- MCP
website: https://www.cowork24.ch/
---
