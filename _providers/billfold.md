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
- description: API for Billfold point‑of‑sale platform
  name: Billfold API
  slug: billfold-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/billfold/plans/billfold-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/billfold-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/billfold/llms/billfold-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/billfold-llms.txt
- group: auth
  href: https://artifacts.apis.io/billfold/well-known/billfold-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/billfold-help-security.txt
- group: agent
  href: https://artifacts.apis.io/billfold/well-known/billfold-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/billfold-well-known.yml
- group: other
  href: https://artifacts.apis.io/billfold/hosts/billfold-hosts.yml
  title: ''
  type: Hosts
  url: hosts/billfold-hosts.yml
- group: other
  href: https://artifacts.apis.io/billfold/vendors/billfold-vendors.yml
  title: ''
  type: Vendors
  url: vendors/billfold-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.billfold.tech/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.billfold.tech/privacy-policy
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.billfold.tech/
- group: auth
  href: https://artifacts.apis.io/billfold/security/billfold-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/billfold-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.billfold.tech/
- group: docs
  title: ''
  type: Documentation
  url: https://help.billfoldpos.com/
- group: company
  title: ''
  type: Blog
  url: https://www.billfold.tech/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.billfold.tech/pricing
- group: operate
  title: ''
  type: Support
  url: https://help.billfoldpos.com/
- group: commercial
  href: https://artifacts.apis.io/billfold/terms/billfold-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/billfold-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/billfold/privacy/billfold-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/billfold-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/billfold/eligibility/billfold-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/billfold-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/billfold/data-license/billfold-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/billfold-data-license.yml
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 403
    url: https://portal.billfold.tech/mcp
  - status: 200
    url: https://www.nasdaqprivatemarket.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-09-28'
description: Billfold provides a cashless and contactless point‑of‑sale operating system for live events. Built by operators for operators, it unifies payments, devices, POS terminals, and workflow data into a single platform, offering real‑time revenue control, streamlined reporting, and enhanced guest experiences across festivals, conferences, venues, and venues of all sizes. The solution supports RFID, NFC, and traditional card payments, delivering a flexible, scalable, and secure event‑payment ecosystem.
image: https://cdn.prod.website-files.com/625c9425341435b0290d74d6/62da651bcb63071d86513f26_Billfold-logotype-color-gradient-RGB.png
layout: provider
modified: '2026-09-28'
name: Billfold
nav: Providers
network: true
overview: 'Billfold is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Payments, Event, Point-of-Sale, RFID, and Cashless.


  Billfold''s developer surface includes documentation, engineering blog, pricing, support, and 15 more developer resources.'
plans:
- name: Billfold Plans Pricing
  plan_count: 17
  slug: billfold-plans-pricing
random_paper: 0
score:
  band: emerging
  composite: 25.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.69
      facet: regulatory
      mean: 19.5
      score: 14.9
      weight: 0.15
    base: 26.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.93
  coverage:
    artifact_dirs: 14
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 75.0
    operational_transparency: 9.5
  previous_composite: 25.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 14.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/billfold/billfold-2026-10-11T102209.png
security:
- kind: domain-security
  name: Billfold Domain Security
  slug: billfold-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: billfold
tags:
- Payments
- Event
- Point-of-Sale
- RFID
- Cashless
website: https://www.billfold.tech/
---
