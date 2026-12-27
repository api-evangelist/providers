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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Bilt provides a mobile app builder platform; API details are described in their documentation pages.
  name: Bilt API
  slug: bilt-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/bilt-me/plans/bilt-me-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bilt-me-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/bilt-me/changelog/bilt-me-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/bilt-me-changelog.yml
- group: auth
  title: ''
  type: Security
  url: https://bilt.me/aup
- group: design
  href: https://artifacts.apis.io/bilt-me/conformance/bilt-me-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bilt-me-conformance.yml
- group: agent
  href: https://artifacts.apis.io/bilt-me/llms/bilt-me-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bilt-me-llms.txt
- group: auth
  href: https://artifacts.apis.io/bilt-me/well-known/bilt-me-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bilt-me-security.txt
- group: agent
  href: https://artifacts.apis.io/bilt-me/well-known/bilt-me-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bilt-me-well-known.yml
- group: other
  href: https://artifacts.apis.io/bilt-me/hosts/bilt-me-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bilt-me-hosts.yml
- group: other
  href: https://artifacts.apis.io/bilt-me/vendors/bilt-me-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bilt-me-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bilt.me/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bilt.me/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://bilt.me/pricing
- group: start
  title: ''
  type: Login
  url: https://app.bilt.me/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://bilt.me/changelog
- group: company
  title: ''
  type: Blog
  url: https://bilt.me/blog
- group: docs
  title: ''
  type: Documentation
  url: https://help.bilt.me/
- group: auth
  href: https://artifacts.apis.io/bilt-me/security/bilt-me-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/bilt-me-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/bilt-me/security/bilt-me-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bilt-me-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bilt.me/
- group: commercial
  href: https://artifacts.apis.io/bilt-me/terms/bilt-me-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bilt-me-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bilt-me/privacy/bilt-me-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bilt-me-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bilt-me/eligibility/bilt-me-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bilt-me-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bilt-me/ai-preferences/bilt-me-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bilt-me-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bilt-me/data-license/bilt-me-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bilt-me-data-license.yml
coverage:
  checked: '2026-11-02'
  detail: Provider's documentation pages are rendered via JavaScript, preventing machine‑readable contract discovery.
  evidence:
  - status: 200
    url: https://help.bilt.me/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-02'
description: Bilt is a small Estonian company building an AI‑powered mobile app builder. Their platform lets anyone describe an app idea and receive a production‑ready native iOS and Android app, eliminating the need for traditional development. The service targets startups and businesses seeking rapid, cost‑effective mobile presence without coding.
image: https://bilt.me/og-image.png
layout: provider
modified: '2026-11-02'
name: Bilt
nav: Providers
network: true
overview: 'Bilt is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Mobile, Artificial Intelligence, No-Code, App Builder, and Estonia.


  Bilt''s developer surface includes changelog, pricing, engineering blog, documentation, and 20 more developer resources.'
plans:
- name: Bilt Plans Pricing
  plan_count: 5
  slug: bilt-me-plans-pricing
random_paper: 2
score:
  band: thin
  composite: 30.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.44
      facet: regulatory
      mean: 15.1
      score: 24.7
      weight: 0.15
    base: 28.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.0
  coverage:
    artifact_dirs: 18
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 75.0
    operational_transparency: 23.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - estonia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.0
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
    score: 24.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Bilt Domain Security
  slug: bilt-me-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Bilt Vulnerability Disclosure
  slug: bilt-me-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: bilt-me
tags:
- Mobile
- Artificial Intelligence
- No-Code
- App Builder
- Estonia
website: https://bilt.me/
---
