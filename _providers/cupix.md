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
  href: https://artifacts.apis.io/cupix/hosts/cupix-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cupix-hosts.yml
- group: other
  href: https://artifacts.apis.io/cupix/vendors/cupix-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cupix-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cupix.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cupix.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.cupix.com/pricing
- group: auth
  href: https://artifacts.apis.io/cupix/security/cupix-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cupix-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.cupix.com
- group: commercial
  href: https://artifacts.apis.io/cupix/terms/cupix-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cupix-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cupix/privacy/cupix-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cupix-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cupix/eligibility/cupix-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cupix-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cupix/ai-preferences/cupix-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cupix-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cupix/data-license/cupix-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cupix-data-license.yml
coverage:
  checked: '2026-10-12'
  detail: OpenAPI endpoint https://app.cupix.com/openapi.json returns HTML instead of a machine‑readable spec.
  evidence:
  - status: 200
    url: https://app.cupix.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-12'
description: Cupix provides an AI‑powered 4D digital twin platform that transforms 360° video, laser scans, drone imagery and BIM data into detailed, measurable 3‑D models. It enables construction, oil & gas, manufacturing, and government teams to visualize, track progress, verify designs, and collaborate remotely, reducing site visits and rework while improving productivity and safety.
image: https://cdn.prod.website-files.com/60a1d24dc3ad906020ec0b79/6a9d748706be28b14a2df4d8_meta%20graph%20image-home-100.jpg
layout: provider
modified: '2026-10-12'
name: Cupix
nav: Providers
network: true
overview: 'Cupix is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Construction, Spatial Intelligence, Digital Twin, and Artificial Intelligence.


  Cupix''s developer surface includes pricing and 11 more developer resources.'
random_paper: 33
score:
  band: emerging
  composite: 12.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 13.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.86
  coverage:
    artifact_dirs: 13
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
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 12.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cupix/cupix-2026-11-03T125955.png
security:
- kind: domain-security
  name: Cupix Domain Security
  slug: cupix-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cupix
tags:
- Company
- Construction
- Spatial Intelligence
- Digital Twin
- Artificial Intelligence
website: https://www.cupix.com
---
