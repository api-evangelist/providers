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
- group: auth
  href: https://artifacts.apis.io/aistech/security/aistech-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aistech-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/aistech/llms/aistech-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aistech-llms.txt
- group: company
  title: ''
  type: Website
  url: https://aistechspace.com
- group: company
  title: ''
  type: Blog
  url: https://aistechspace.com/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aistechspace.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aistechspace.com/privacy-policy/
- group: other
  title: ''
  type: CookiePolicy
  url: https://aistechspace.com/cookie-policy/
- group: operate
  title: ''
  type: ContactUs
  url: https://aistechspace.com/contact-us/
- group: company
  title: ''
  type: Careers
  url: https://aistechspace.com/careers/
- group: commercial
  href: https://artifacts.apis.io/aistech/terms/aistech-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aistech-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/aistech/privacy/aistech-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aistech-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/aistech/eligibility/aistech-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/aistech-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/aistech/data-license/aistech-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/aistech-data-license.yml
coverage:
  checked: 2026-09-21
  detail: The provider's website does not expose any machine‑readable API specification such as OpenAPI, GraphQL SDL, or AsyncAPI.
  evidence:
  - status: 200
    url: https://aistechspace.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-09-21'
description: Aistech Space is a European leader providing proprietary high‑resolution thermal imagery and geospatial intelligence from its own satellite constellation. The company captures the human activity layer of Earth, delivering on‑demand thermal data for security, defense, infrastructure monitoring, maritime, natural hazards, and agriculture, enabling decisive action across industries.
layout: provider
modified: '2026-09-21'
name: Aistech
nav: Providers
network: true
overview: 'Aistech is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Space, Satellite, Thermal Imagery, and Geospatial Intelligence.


  Aistech''s developer surface includes engineering blog and 12 more developer resources.'
random_paper: 17
score:
  band: minimal
  composite: 10.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 11.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.61
  coverage:
    artifact_dirs: 12
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 51.8
    operational_transparency: 0.0
  previous_composite: 10.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aistech/aistech-2026-10-11T093458.png
security:
- kind: domain-security
  name: Aistech Domain Security
  slug: aistech-domain-security
  summary_line: TLSv1.3
slug: aistech
tags:
- Company
- Space
- Satellite
- Thermal Imagery
- Geospatial Intelligence
website: https://aistechspace.com
---
