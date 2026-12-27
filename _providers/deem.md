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
- group: operate
  href: https://artifacts.apis.io/deem/changelog/deem-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/deem-changelog.yml
- group: other
  href: https://artifacts.apis.io/deem/hosts/deem-hosts.yml
  title: ''
  type: Hosts
  url: hosts/deem-hosts.yml
- group: other
  href: https://artifacts.apis.io/deem/vendors/deem-vendors.yml
  title: ''
  type: Vendors
  url: vendors/deem-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.deem.com/terms-of-use
- group: operate
  title: ''
  type: Support
  url: https://www.deem.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.deem.com/privacy
- group: other
  title: ''
  type: Leadership
  url: https://www.deem.com/about/leadership
- group: start
  title: ''
  type: GettingStarted
  url: https://www.deem.com/get-started
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.deem.com/release-notes
- group: company
  title: ''
  type: Blog
  url: https://www.deem.com/resources/blog
- group: auth
  href: https://artifacts.apis.io/deem/security/deem-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/deem-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.deem.com
- group: commercial
  href: https://artifacts.apis.io/deem/terms/deem-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/deem-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/deem/privacy/deem-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/deem-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/deem/eligibility/deem-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/deem-eligibility.yml
coverage:
  checked: '2026-10-22'
  detail: Deem's website provides no developer documentation or API reference pages.
  evidence:
  - status: 200
    url: https://www.deem.com
  reason: no-developer-program
  state: none
created: '2026-10-22'
description: Deem provides a cloud‑based corporate travel management platform that helps organizations book, manage, and optimize business travel. The solution offers policy enforcement, expense integration, real‑time travel safety, and analytics, serving finance, HR, and travel managers to control costs and improve traveler experience.
image: https://logos-world.net/wp-content/uploads/2021/06/Deem-Logo.png
layout: provider
modified: '2026-10-22'
name: Deem
nav: Providers
network: true
overview: 'Deem is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Travel, Software-as-a-Service, Corporate Travel, Expense Management, and Automation.


  Deem''s developer surface includes changelog, support, getting-started guide, engineering blog, and 11 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 15.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 16.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.46
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 50.0
    operational_transparency: 14.3
  previous_composite: 15.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/deem/deem-2026-11-03T130410.png
security:
- kind: domain-security
  name: Deem Domain Security
  slug: deem-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: deem
tags:
- Travel
- Software-as-a-Service
- Corporate Travel
- Expense Management
- Automation
website: https://www.deem.com
---
