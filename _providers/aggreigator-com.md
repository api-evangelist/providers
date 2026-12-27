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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/aggreigator-com/plans/aggreigator-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aggreigator-com-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/aggreigator-com/security/aggreigator-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/aggreigator-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/aggreigator-com/well-known/aggreigator-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/aggreigator-com-security.txt
- group: agent
  href: https://artifacts.apis.io/aggreigator-com/well-known/aggreigator-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aggreigator-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/aggreigator-com/hosts/aggreigator-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aggreigator-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/aggreigator-com/vendors/aggreigator-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aggreigator-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://aggreigator.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aggreigator.com/
- group: auth
  href: https://artifacts.apis.io/aggreigator-com/security/aggreigator-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/aggreigator-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/aggreigator-com/security/aggreigator-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aggreigator-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aggreigator.com/
- group: company
  title: ''
  type: Blog
  url: https://aggreigator.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://aggreigator.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://aggreigator.com/faq
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aggreigator.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aggreigator.com/privacy
- group: commercial
  href: https://artifacts.apis.io/aggreigator-com/terms/aggreigator-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aggreigator-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/aggreigator-com/privacy/aggreigator-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aggreigator-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/aggreigator-com/eligibility/aggreigator-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/aggreigator-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/aggreigator-com/ai-preferences/aggreigator-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/aggreigator-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/aggreigator-com/data-license/aggreigator-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/aggreigator-com-data-license.yml
coverage:
  checked: '2026-11-01'
  detail: Documentation pages return JavaScript-rendered error shells preventing machine-readable extraction.
  evidence:
  - status: 200
    url: https://docs.aggreigator.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-01'
description: AggREIgator is a software platform for real estate wholesalers, offering tools to calculate ARV, MAO, exit strategies, and manage deals from offer to assignment. The portal provides free calculators, pricing plans, and a marketplace for investors, supporting operations across many US states while ensuring compliance and providing extensive documentation and support resources.
layout: provider
modified: '2026-11-01'
name: AggREIgator
nav: Providers
network: true
overview: 'AggREIgator is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Real Estate, Wholesaling, Platform, Tools, and Finance.


  AggREIgator''s developer surface includes documentation, engineering blog, pricing, support, and 17 more developer resources.'
plans:
- name: AggREIgator Plans Pricing
  plan_count: 5
  slug: aggreigator-com-plans-pricing
random_paper: 8
score:
  band: emerging
  composite: 25.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.19
      facet: regulatory
      mean: 15.1
      score: 23.0
      weight: 0.15
    base: 24.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.6
  coverage:
    artifact_dirs: 16
    catalog_earned: 37.0
    catalog_earned_first_party: 12.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 55.4
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aggreigator-com/aggreigator-com-2026-12-08T091914.png
security:
- kind: domain-security
  name: AggREIgator Domain Security
  slug: aggreigator-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: AggREIgator Vulnerability Disclosure
  slug: aggreigator-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: aggreigator-com
tags:
- Real Estate
- Wholesaling
- Platform
- Tools
- Finance
website: https://aggreigator.com/
---
