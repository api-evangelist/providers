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
- description: PointBagel provides a credit‑card points optimization service with read‑only Plaid connections; the public site does not expose a machine‑readable API specification.
  name: PointBagel API
  slug: pointbagel-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/pointbagel-com/plans/pointbagel-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pointbagel-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/pointbagel-com/llms/pointbagel-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pointbagel-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/pointbagel-com/well-known/pointbagel-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/pointbagel-com-security.txt
- group: agent
  href: https://artifacts.apis.io/pointbagel-com/well-known/pointbagel-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pointbagel-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/pointbagel-com/hosts/pointbagel-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pointbagel-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/pointbagel-com/vendors/pointbagel-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pointbagel-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pointbagel.com/terms
- group: operate
  title: ''
  type: Support
  url: https://pointbagel.com/help/issuer-rules
- group: start
  title: ''
  type: SignUp
  url: https://pointbagel.com/register
- group: auth
  title: ''
  type: Security
  url: https://pointbagel.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pointbagel.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://pointbagel.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://pointbagel.com/blog
- group: auth
  href: https://artifacts.apis.io/pointbagel-com/security/pointbagel-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/pointbagel-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/pointbagel-com/security/pointbagel-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pointbagel-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pointbagel.com/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://pointbagel.com/api/mcp
  - status: 200
    url: https://pointbagel.com/
  reason: partner-login
  state: gated
created: '2026-11-21'
description: PointBagel is an accuracy‑first credit‑card points optimizer that helps users maximize the value of their rewards. Founded by Nick Spirakus, the platform aggregates real‑world earning caps, transaction data via read‑only Plaid connections, and proprietary research to calculate effective point values. It offers free audits, AI‑driven recommendations, and detailed methodology pages, aiming to provide transparent, data‑backed guidance for multi‑card portfolios across major issuers.
image: https://pointbagel.com/opengraph-image?80b174cb112cb1a2
layout: provider
modified: '2026-11-21'
name: PointBagel
nav: Providers
network: true
overview: 'PointBagel is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  PointBagel''s developer surface includes support, signup flow, pricing, engineering blog, and 12 more developer resources.'
plans:
- name: PointBagel Plans Pricing
  plan_count: 3
  slug: pointbagel-com-plans-pricing
random_paper: 25
score:
  band: emerging
  composite: 23.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.52
      facet: regulatory
      mean: 15.1
      score: 25.2
      weight: 0.15
    base: 21.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.1
  coverage:
    artifact_dirs: 11
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 66.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PointBagel Domain Security
  slug: pointbagel-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: PointBagel Vulnerability Disclosure
  slug: pointbagel-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: pointbagel-com
tags:
- Company
website: https://pointbagel.com/
---
