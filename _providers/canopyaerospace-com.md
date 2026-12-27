---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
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
api_count: 1
apis:
- description: API reference not publicly documented; no machine-readable contract discovered.
  name: Canopy Aerospace API
  slug: canopy-aerospace-api
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/canopyaerospace-com/llms/canopyaerospace-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/canopyaerospace-com-llms.txt
- group: other
  href: https://artifacts.apis.io/canopyaerospace-com/hosts/canopyaerospace-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/canopyaerospace-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/canopyaerospace-com/vendors/canopyaerospace-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/canopyaerospace-com-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.canopy-ad.com/newsroom
- group: auth
  href: https://artifacts.apis.io/canopyaerospace-com/security/canopyaerospace-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/canopyaerospace-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.canopy-ad.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.canopy-ad.com/about
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.canopy-ad.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.canopy-ad.com/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://www.canopy-ad.com/contact
- group: commercial
  href: https://artifacts.apis.io/canopyaerospace-com/terms/canopyaerospace-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/canopyaerospace-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/canopyaerospace-com/privacy/canopyaerospace-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/canopyaerospace-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/canopyaerospace-com/eligibility/canopyaerospace-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/canopyaerospace-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/canopyaerospace-com/ai-preferences/canopyaerospace-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/canopyaerospace-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/canopyaerospace-com/data-license/canopyaerospace-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/canopyaerospace-com-data-license.yml
coverage:
  checked: '2026-10-29'
  detail: No public API documentation or machine-readable contract was found on the provider's hosts.
  evidence:
  - status: 0
    url: https://api.canopy-ad.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-10-29'
description: Canopy Aerospace & Defense delivers specialized materials and components for aerospace, defense, space launch, maritime, and power sectors. They provide advanced additive manufacturing, rapid prototyping, and engineered solutions that enable platforms to perform faster, cooler, and quieter, supporting mission success through innovative, reliable, and scalable production.
image: https://cdn.prod.website-files.com/67ed54ece0b3196c1247b3d9/691b67b46987330b14a03ad6_68af7d8727398a07b7a49832_Adobe%20Express%20-%20file.webp
layout: provider
modified: '2026-10-29'
name: Canopy Aerospace
nav: Providers
network: true
overview: 'Canopy Aerospace is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Aerospace, Defense, Manufacturing, and Innovation.


  Canopy Aerospace''s developer surface includes documentation, support, and 13 more developer resources.'
plans:
- name: Canopy Aerospace Plans Pricing
  plan_count: 0
  slug: canopyaerospace-com-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 0
  name: Canopy Aerospace Rate Limits
  slug: canopyaerospace-com-rate-limits
score:
  band: emerging
  composite: 15.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 15.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.31
  coverage:
    artifact_dirs: 26
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 66.1
    operational_transparency: 0.0
  previous_composite: 15.3
  provenance:
    conformance: unknown
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/canopyaerospace-com/canopyaerospace-com-2026-11-03T123132.png
security:
- kind: authentication
  name: Canopy Aerospace Authentication
  slug: canopyaerospace-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Canopy Aerospace Domain Security
  slug: canopyaerospace-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: canopyaerospace-com
tags:
- Company
- Aerospace
- Defense
- Manufacturing
- Innovation
website: https://www.canopy-ad.com/
---
