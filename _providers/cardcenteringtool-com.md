---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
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
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/cardcenteringtool-com/plans/cardcenteringtool-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cardcenteringtool-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/cardcenteringtool-com/llms/cardcenteringtool-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cardcenteringtool-com-llms.txt
- group: other
  href: https://artifacts.apis.io/cardcenteringtool-com/hosts/cardcenteringtool-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cardcenteringtool-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/cardcenteringtool-com/vendors/cardcenteringtool-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cardcenteringtool-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cardcenteringtool.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cardcenteringtool.com/privacy
- group: start
  title: ''
  type: Login
  url: https://www.cardcenteringtool.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://www.cardcenteringtool.com/guides
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.cardcenteringtool.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://blog.cardcenteringtool.com/
- group: auth
  href: https://artifacts.apis.io/cardcenteringtool-com/security/cardcenteringtool-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cardcenteringtool-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.cardcenteringtool.com/
- group: commercial
  href: https://artifacts.apis.io/cardcenteringtool-com/terms/cardcenteringtool-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cardcenteringtool-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cardcenteringtool-com/privacy/cardcenteringtool-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cardcenteringtool-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cardcenteringtool-com/eligibility/cardcenteringtool-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cardcenteringtool-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cardcenteringtool-com/ai-preferences/cardcenteringtool-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cardcenteringtool-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cardcenteringtool-com/data-license/cardcenteringtool-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cardcenteringtool-com-data-license.yml
coverage:
  checked: '2026-11-03'
  detail: The provider offers a card grading web app but publishes no public API documentation or machine‑readable contracts.
  evidence:
  - status: 200
    url: https://www.cardcenteringtool.com/
  reason: tenant-only
  state: none
created: '2026-11-03'
description: Card Centering Tool provides a platform for grading, centering measurement, live pricing, and portfolio tracking of trading cards, including Pokémon, TCG, sports and entertainment cards. Users can measure card centering, obtain AI-driven grades, view real-time market values for over 1.5 million cards, and manage their collections through a comprehensive dashboard.
image: https://www.cardcenteringtool.com/og-card.png
layout: provider
modified: '2026-11-03'
name: Card Centering Tool
nav: Providers
network: true
overview: 'Card Centering Tool is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Cards, Grading, Trading Cards, and Marketplace.


  Card Centering Tool''s developer surface includes documentation, changelog, engineering blog, and 14 more developer resources.'
plans:
- name: Card Centering Tool Plans Pricing
  plan_count: 1
  slug: cardcenteringtool-com-plans-pricing
random_paper: 19
score:
  band: emerging
  composite: 19.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.76
      facet: regulatory
      mean: 19.5
      score: 7.8
      weight: 0.15
    base: 20.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.98
  coverage:
    artifact_dirs: 15
    catalog_earned: 30.0
    catalog_earned_first_party: 8.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 46.4
    operational_transparency: 14.3
  previous_composite: 19.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Card Centering Tool Domain Security
  slug: cardcenteringtool-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: cardcenteringtool-com
tags:
- Cards
- Grading
- Trading Cards
- Marketplace
website: https://www.cardcenteringtool.com/
---
