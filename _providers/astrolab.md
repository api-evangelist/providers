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
  score: 10.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API documentation is behind Cloudflare Access login, no machine-readable spec discovered.
  name: AstroLab API
  slug: astrolab-api
artifact_total: 3
common:
- group: company
  title: ''
  type: Blog
  url: https://www.astrolab.space/category/news/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.astrolab.space/category/news/feed/
- group: auth
  href: https://artifacts.apis.io/astrolab/security/astrolab-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/astrolab-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/astrolab/well-known/astrolab-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/astrolab-security.txt
- group: auth
  href: https://artifacts.apis.io/astrolab/well-known/astrolab-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/astrolab-docs-security.txt
- group: agent
  href: https://artifacts.apis.io/astrolab/well-known/astrolab-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/astrolab-well-known.yml
- group: other
  href: https://artifacts.apis.io/astrolab/hosts/astrolab-hosts.yml
  title: ''
  type: Hosts
  url: hosts/astrolab-hosts.yml
- group: other
  href: https://artifacts.apis.io/astrolab/vendors/astrolab-vendors.yml
  title: ''
  type: Vendors
  url: vendors/astrolab-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://www.astrolab.space/login/
- group: auth
  href: https://artifacts.apis.io/astrolab/security/astrolab-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/astrolab-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/astrolab/security/astrolab-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/astrolab-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.astrolab.space/
- group: docs
  title: ''
  type: Documentation
  url: https://www.astrolab.space/about/
- group: company
  title: ''
  type: Blog
  url: https://www.astrolab.space/news/
- group: operate
  title: ''
  type: Support
  url: https://www.astrolab.space/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.astrolab.space/legal/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.astrolab.space/legal/
- group: commercial
  href: https://artifacts.apis.io/astrolab/terms/astrolab-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/astrolab-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/astrolab/privacy/astrolab-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/astrolab-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/astrolab/eligibility/astrolab-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/astrolab-eligibility.yml
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://www.nasdaqprivatemarket.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-09-26'
description: Astrolab designs, builds, and operates planetary surface mobility platforms and infrastructure for sustained human and commercial activities on the Moon and Mars. Their flagship rovers, FLIP and FLEX, aim to deliver payloads, power, and logistics support for lunar missions, with upcoming launches scheduled for 2026 and beyond.
layout: provider
modified: '2026-10-06'
name: AstroLab
nav: Providers
network: true
overview: 'AstroLab is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Space, Robotics, Lunar, and Exploration.


  AstroLab''s developer surface includes engineering blog, documentation, support, and 17 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 20.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.01
      facet: regulatory
      mean: 15.1
      score: 28.5
      weight: 0.15
    base: 18.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.6
  coverage:
    artifact_dirs: 11
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 64.3
    operational_transparency: 9.5
  previous_composite: 20.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/astrolab/astrolab-2026-10-11T100629.png
security:
- kind: domain-security
  name: AstroLab Domain Security
  slug: astrolab-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: AstroLab Vulnerability Disclosure
  slug: astrolab-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: astrolab
tags:
- Company
- Space
- Robotics
- Lunar
- Exploration
website: https://www.astrolab.space/
---
