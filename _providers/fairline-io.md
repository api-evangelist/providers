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
    agent_skills: documented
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
  score: 1.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: MLB, NHL, EPL, and NFL projection model API
  name: Fairline API
  slug: fairline-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/fairline-io/plans/fairline-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fairline-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/fairline-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/fairline-io/security/fairline-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/fairline-io-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/fairline-io/conformance/fairline-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fairline-io-conformance.yml
- group: auth
  href: https://artifacts.apis.io/fairline-io/well-known/fairline-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/fairline-io-security.txt
- group: agent
  href: https://artifacts.apis.io/fairline-io/well-known/fairline-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fairline-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/fairline-io/hosts/fairline-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fairline-io-hosts.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://fairline.io/pricing
- group: auth
  href: https://artifacts.apis.io/fairline-io/security/fairline-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/fairline-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/fairline-io/security/fairline-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fairline-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fairline.io/
- group: docs
  title: ''
  type: Documentation
  url: https://fairline.io/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://fairline.io/getting-started
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fairline.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fairline.io/privacy
created: '2026-11-07'
description: Fairline provides independent sports betting analytics models for MLB, NHL, EPL, and NFL. Their models price each game against the book without using live book prices, offering fair odds and closing line value insights. The company aims to deliver transparent, data‑driven betting analytics for professional and recreational bettors.
image: https://fairline.io/opengraph-image?82d2c245927e0ee8
layout: provider
modified: '2026-11-07'
name: Fairline
nav: Providers
network: true
overview: 'Fairline is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Sports Betting, Analytics, MLB, NHL, and EPL.


  Fairline''s developer surface includes pricing, documentation, getting-started guide, and 12 more developer resources.'
plans:
- name: Fairline Plans Pricing
  plan_count: 2
  slug: fairline-io-plans-pricing
random_paper: 23
score:
  band: emerging
  composite: 18.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    base: 16.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.98
  coverage:
    artifact_dirs: 12
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 6.3
    discoverability: 64.3
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.0
  provenance:
    conformance: derived
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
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
- kind: domain-security
  name: Fairline Domain Security
  slug: fairline-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Fairline Vulnerability Disclosure
  slug: fairline-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: health
  slug: fairline-io-health
  url: https://artifacts.apis.io/fairline-io/skills/fairline-io-health.md
slug: fairline-io
tags:
- Sports Betting
- Analytics
- MLB
- NHL
- EPL
- NFL
website: https://fairline.io/
---
