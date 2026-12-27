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
- description: Verification API records outcomes and evidence for your product.
  name: Trust Me Bro Verification API
  slug: trust-me-bro-verification-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/trustmebro-to/plans/trustmebro-to-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/trustmebro-to-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/trustmebro-to/security/trustmebro-to-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/trustmebro-to-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/trustmebro-to/llms/trustmebro-to-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trustmebro-to-llms.txt
- group: auth
  href: https://artifacts.apis.io/trustmebro-to/well-known/trustmebro-to-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/trustmebro-to-security.txt
- group: agent
  href: https://artifacts.apis.io/trustmebro-to/well-known/trustmebro-to-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/trustmebro-to-well-known.yml
- group: other
  href: https://artifacts.apis.io/trustmebro-to/hosts/trustmebro-to-hosts.yml
  title: ''
  type: Hosts
  url: hosts/trustmebro-to-hosts.yml
- group: other
  href: https://artifacts.apis.io/trustmebro-to/vendors/trustmebro-to-vendors.yml
  title: ''
  type: Vendors
  url: vendors/trustmebro-to-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://trustmebro.to/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://trustmebro.to/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://trustmebro.to/pricing
- group: start
  title: ''
  type: Login
  url: https://trustmebro.to/login
- group: company
  title: ''
  type: Blog
  url: https://trustmebro.to/blog
- group: auth
  href: https://artifacts.apis.io/trustmebro-to/security/trustmebro-to-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/trustmebro-to-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/trustmebro-to/security/trustmebro-to-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trustmebro-to-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://trustmebro.to/
created: '2026-11-27'
description: Trust Me Bro provides a browser extension and web platform that lets users submit claims for automated fact‑checking. It aggregates evidence from scholarly sources, news outlets and fact‑checking organisations, presenting verdicts (supported, refuted or uncertain) along with citations. The service also offers an API for programmatic claim verification and a public receipt system for transparency.
image: https://trustmebro.to/og/site.png
layout: provider
modified: '2026-11-27'
name: Trust Me Bro
nav: Providers
network: true
overview: 'Trust Me Bro is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fact Checking, Artificial Intelligence, Browser Extension, and Privacy.


  Trust Me Bro''s developer surface includes pricing, engineering blog, and 13 more developer resources.'
plans:
- name: Trust Me Bro Plans Pricing
  plan_count: 3
  slug: trustmebro-to-plans-pricing
random_paper: 23
score:
  band: emerging
  composite: 24.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.73
      facet: regulatory
      mean: 15.1
      score: 26.6
      weight: 0.15
    base: 22.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.15
  coverage:
    artifact_dirs: 12
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 83.9
    operational_transparency: 9.5
  previous_composite: 24.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Trust Me Bro Domain Security
  slug: trustmebro-to-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Trust Me Bro Vulnerability Disclosure
  slug: trustmebro-to-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: trustmebro-to
tags:
- Company
- Fact Checking
- Artificial Intelligence
- Browser Extension
- Privacy
website: https://trustmebro.to/
---
