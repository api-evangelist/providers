---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/blackcircle/hosts/blackcircle-hosts.yml
  title: ''
  type: Hosts
  url: hosts/blackcircle-hosts.yml
- group: other
  href: https://artifacts.apis.io/blackcircle/vendors/blackcircle-vendors.yml
  title: ''
  type: Vendors
  url: vendors/blackcircle-vendors.yml
- group: auth
  href: https://artifacts.apis.io/blackcircle/security/blackcircle-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/blackcircle-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://theblackcircle.com
- group: start
  title: ''
  type: GettingStarted
  url: https://theblackcircle.com/request-access
- group: start
  title: ''
  type: SignUp
  url: https://theblackcircle.com/request-access
- group: commercial
  title: ''
  type: TermsOfService
  url: https://theblackcircle.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://theblackcircle.com/privacy-policy
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/theblackcircle/workspace
- group: commercial
  href: https://artifacts.apis.io/blackcircle/terms/blackcircle-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/blackcircle-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/blackcircle/privacy/blackcircle-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/blackcircle-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/blackcircle/eligibility/blackcircle-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/blackcircle-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/blackcircle/ai-preferences/blackcircle-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/blackcircle-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/blackcircle/data-license/blackcircle-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/blackcircle-data-license.yml
coverage:
  checked: '2026-09-29'
  detail: The Blackcircle website serves HTML pages rendered via JavaScript, providing no machine‑readable API specifications.
  evidence:
  - status: 404
    url: https://theblackcircle.com/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-09-29'
description: Blackcircle is a multi-jurisdictional private wealth management platform offering wealth planning, investment management, secondary market deals, and tailored solutions including gold and Bitcoin-backed financing. Operating across BVI, Cayman, and ADGM, it serves professional and institutional clients with a privacy‑first, concierge approach, regulated under relevant financial authorities.
image: https://theblackcircle.com/logo-2-line-white.png
layout: provider
modified: '2026-09-29'
name: Blackcircle
nav: Providers
network: true
overview: 'Blackcircle is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Wealth Management, Private Banking, Investment, and Multi-jurisdictional.


  Blackcircle''s developer surface includes getting-started guide, signup flow, and 12 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 15.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.76
      facet: regulatory
      mean: 20.4
      score: 8.7
      weight: 0.15
    base: 16.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.11
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 15.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/blackcircle/blackcircle-2026-11-03T121831.png
security:
- kind: domain-security
  name: Blackcircle Domain Security
  slug: blackcircle-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: blackcircle
tags:
- Company
- Wealth Management
- Private Banking
- Investment
- Multi-jurisdictional
website: https://theblackcircle.com
---
