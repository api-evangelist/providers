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
- group: agent
  href: https://artifacts.apis.io/chaevi/well-known/chaevi-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/chaevi-well-known.yml
- group: other
  href: https://artifacts.apis.io/chaevi/hosts/chaevi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/chaevi-hosts.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.chaevi.com/en/company/price.php
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.chaevi.com/login.php
- group: docs
  title: ''
  type: Documentation
  url: https://dev.chaevi.com/
- group: auth
  href: https://artifacts.apis.io/chaevi/security/chaevi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chaevi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.chaevi.com/en/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.chaevi.com/en/member/join_select.php
- group: operate
  title: ''
  type: Support
  url: https://www.chaevi.com/en/customer/faq.php
- group: company
  title: ''
  type: Blog
  url: https://blog.naver.com/chaevibrand
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.chaevi.com/en/etc/privacy.php
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.chaevi.com/en/etc/agreement.php
- group: commercial
  href: https://artifacts.apis.io/chaevi/terms/chaevi-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/chaevi-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/chaevi/privacy/chaevi-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/chaevi-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/chaevi/eligibility/chaevi-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/chaevi-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/chaevi/ai-preferences/chaevi-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/chaevi-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/chaevi/data-license/chaevi-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/chaevi-data-license.yml
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://www.chaevi.com/en/
  - status: 200
    url: https://www.nasdaqprivatemarket.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-07'
description: Chaevi provides comprehensive electric vehicle (EV) charging solutions, offering a network of charging stations, a mobile app for locating and managing charging, and services for property owners and businesses to install and operate chargers. The company focuses on expanding EV infrastructure across multiple regions, delivering fast charging, membership programs, and integrated payment solutions to support the growing demand for sustainable transportation.
image: https://www.chaevi.com/images/common/logo.png
layout: provider
modified: '2026-10-07'
name: Chaevi
nav: Providers
network: true
overview: 'Chaevi is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include EV Charging, Charging Stations, Mobility, Charging App, and Membership.


  Chaevi''s developer surface includes pricing, documentation, getting-started guide, support, engineering blog, and 12 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 19.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.87
      facet: regulatory
      mean: 13.2
      score: 7.4
      weight: 0.15
    base: 20.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.47
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 19.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 7.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/chaevi/chaevi-2026-11-03T123751.png
security:
- kind: domain-security
  name: Chaevi Domain Security
  slug: chaevi-domain-security
  summary_line: TLSv1.2 · DMARC
slug: chaevi
tags:
- EV Charging
- Charging Stations
- Mobility
- Charging App
- Membership
- Customer Lounge
website: https://www.chaevi.com/en/
---
