---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://aeterlink.com/en/news/feed/
- group: company
  title: ''
  type: Website
  url: https://aeterlink.com/en/
- group: other
  title: ''
  type: Company
  url: https://aeterlink.com/en/company/
- group: other
  title: ''
  type: Technology
  url: https://aeterlink.com/en/technology/
- group: company
  title: ''
  type: News
  url: https://aeterlink.com/en/news/
- group: operate
  title: ''
  type: Contact
  url: https://aeterlink.com/en/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aeterlink.com/en/privacy_policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aeterlink.com/wp-content/uploads/airplug_term_of_service.pdf
- group: company
  title: ''
  type: Careers
  url: https://aeterlink.com/recruit/
- group: company
  title: ''
  type: Blog
  url: https://note.com/aeterlink
- group: agent
  href: https://artifacts.apis.io/aeterlinkcorp/llms/aeterlinkcorp-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aeterlinkcorp-llms.txt
- group: auth
  href: https://artifacts.apis.io/aeterlinkcorp/security/aeterlinkcorp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aeterlinkcorp-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/aeterlinkcorp/plans/aeterlinkcorp-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aeterlinkcorp-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/aeterlinkcorp/rate-limits/aeterlinkcorp-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/aeterlinkcorp-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/aeterlinkcorp/terms/aeterlinkcorp-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aeterlinkcorp-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/aeterlinkcorp/privacy/aeterlinkcorp-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aeterlinkcorp-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/aeterlinkcorp/eligibility/aeterlinkcorp-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/aeterlinkcorp-eligibility.yml
coverage:
  checked: '2026-09-12'
  detail: Aeterlink's own engineering article names two AirPlug integration surfaces — a "Cloud API" on AirPlug Cloud and a "Direct API" on the Sumit edge computer — but neither has any public reference, base URL or spec, and the only route to technical material is the document-request form at /en/documents/, which emails brochures after a company name and email are submitted.
  evidence:
  - status: 200
    url: https://aeterlink.com/en/documents/
  - status: 200
    url: https://note.com/aeterlink/n/nfe9fd1486ef2
  - status: 404
    url: https://aeterlink.com/openapi.json
  - status: 404
    url: https://airplug-wpt.com/openapi.json
  - status: 404
    url: https://aeterlink.com/.well-known/api-catalog
  reason: sales-gate
  state: gated
created: '2026-09-12'
description: Aeterlink Corp. is a Tokyo-headquartered deep-tech company, originating from Stanford University research, that develops, manufactures and sells spatial (microwave) wireless power transfer systems under the AirPlug brand. AirPlug delivers power to battery-free IoT sensors and devices at distances of roughly 15-20 meters with bidirectional data communication, and is sold into factory automation, building management and medical implant applications. Founded in August 2020, the company operates offices in Tokyo, Indianapolis and Bangkok, and is active in the international standardization of spatial wireless power transfer. Aeterlink publishes no public developer program, API reference or machine-readable API contract; its product materials are distributed by request form.
image: https://aeterlink.com/wp-content/uploads/ogp/ogp_new_en.png
layout: provider
modified: '2026-10-06'
name: Aeterlink
nav: Providers
network: true
overview: 'Aeterlink is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Wireless Power, IoT, Hardware, and Industrial Automation.


  Aeterlink''s developer surface includes product news, engineering blog, and 15 more developer resources.'
plans:
- name: Aeterlink Plans Pricing
  plan_count: 0
  slug: aeterlinkcorp-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 0
  name: Aeterlink Rate Limits
  slug: aeterlinkcorp-rate-limits
score:
  band: minimal
  composite: 10.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.9
      facet: regulatory
      mean: 13.2
      score: 7.2
      weight: 0.15
    base: 11.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.81
  coverage:
    artifact_dirs: 13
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
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 10.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 7.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aeterlinkcorp/aeterlinkcorp-2026-10-11T093119.png
security:
- kind: domain-security
  name: Aeterlink Domain Security
  slug: aeterlinkcorp-domain-security
  summary_line: TLSv1.3
slug: aeterlinkcorp
tags:
- Company
- Wireless Power
- IoT
- Hardware
- Industrial Automation
- Building Management
- Medical Devices
- Deep Tech
- Japan
website: https://aeterlink.com/en/
---
