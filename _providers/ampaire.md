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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/ampaire/security/ampaire-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ampaire-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ampaire.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ampaire.com/privacypolicy
- group: other
  href: https://artifacts.apis.io/ampaire/privacy/ampaire-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ampaire-privacy-policy.yml
created: '2026-07-17'
description: Ampaire is a Long Beach, California electric aviation company that develops hybrid-electric propulsion systems for aircraft. Its AmpDrive powertrain retrofits and powers regional aircraft, and the company reports more than 30,000 flight miles with a stated goal of cutting fuel consumption, maintenance costs, and noise. Ampaire is backed by Techstars and has worked with partners including NASA and ARPA-E. The company currently exposes no public API, developer portal, or documentation surface; this profile is maintained in the API Evangelist network as a company record awaiting any future developer program.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ampaire.png
layout: provider
modified: '2026-07-17'
name: Ampaire
nav: Providers
network: true
overview: Ampaire is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Aviation, Aerospace, Electric Aircraft, and Hybrid-Electric.
random_paper: 15
score:
  band: minimal
  composite: 6.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 8.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.72
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 6.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ampaire/ampaire-2026-07-25T200119.png
security:
- kind: domain-security
  name: Ampaire Domain Security
  slug: ampaire-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ampaire
tags:
- Company
- Aviation
- Aerospace
- Electric Aircraft
- Hybrid-Electric
- Sustainability
- Clean Technology
- Transportation
website: https://ampaire.com/
---
