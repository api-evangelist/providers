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
api_count: 1
apis:
- description: Developer portal providing API reference for EZVIZ smart home devices.
  name: EZVIZ Developer API
  slug: ezviz-developer-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/ezviz/hosts/ezviz-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ezviz-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.ezviz.com/newsroom
- group: start
  href: https://www.ezviz.com/developer/index
  title: ''
  type: DeveloperPortal
  url: https://www.ezviz.com/developer/index?utm_source=us_footer&utm_medium=footer5_3&utm_campaign=web_us_footer
- group: auth
  href: https://artifacts.apis.io/ezviz/security/ezviz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ezviz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ezviz.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.ezviz.com/developer/index
- group: company
  title: ''
  type: Blog
  url: https://www.ezviz.com/blog
- group: operate
  title: ''
  type: Support
  url: https://support.ezviz.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ezviz.com/us/legal/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ezviz.com/us/p/legal/terms-of-service
- group: commercial
  title: ''
  type: Pricing
  url: https://www.ezviz.com/us/cloudplay
- group: start
  title: ''
  type: GettingStarted
  url: https://www.ezviz.com/us/page/about-ezviz
- group: commercial
  href: https://artifacts.apis.io/ezviz/terms/ezviz-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ezviz-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ezviz/privacy/ezviz-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ezviz-privacy-policy.yml
- group: docs
  href: https://artifacts.apis.io/ezviz/ai-preferences/ezviz-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ezviz-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/ezviz/data-license/ezviz-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ezviz-data-license.yml
coverage:
  checked: '2026-10-28'
  detail: Developer portal pages are rendered via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://www.ezviz.com/developer/index
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-28'
description: EZVIZ provides smart home security cameras, video doorbells, and related IoT devices, offering cloud storage, AI-powered motion detection, and mobile app control. The company operates globally, with regional sites for the US, Europe, and Asia, and publishes developer resources, API documentation, and support portals for integration with third‑party services.
layout: provider
modified: '2026-10-28'
name: EZVIZ
nav: Providers
network: true
overview: 'EZVIZ is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Security Cameras, Smart Home, Smart Entry, Smart Home Appliance, and Cloud Play.


  EZVIZ''s developer surface includes documentation, engineering blog, support, pricing, getting-started guide, and 11 more developer resources.'
random_paper: 8
score:
  band: emerging
  composite: 18.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 19.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.9
  coverage:
    artifact_dirs: 13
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
    developer_ergonomics: 32.6
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 18.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ezviz/ezviz-2026-11-03T131753.png
security:
- kind: domain-security
  name: EZVIZ Domain Security
  slug: ezviz-domain-security
  summary_line: TLSv1.2 · DMARC
slug: ezviz
tags:
- Security Cameras
- Smart Home
- Smart Entry
- Smart Home Appliance
- Cloud Play
- Home Automation
website: https://ezviz.com/
---
