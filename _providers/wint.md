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
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://wint.ai/
- group: company
  title: ''
  type: Blog
  url: https://wint.ai/blog/
- group: operate
  title: ''
  type: Support
  url: https://wint.ai/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wint.ai/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://wint.ai/customer-terms-and-conditions/
- group: auth
  href: https://artifacts.apis.io/wint/security/wint-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wint-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/wint/terms/wint-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/wint-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/wint/privacy/wint-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/wint-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/wint/eligibility/wint-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/wint-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/wint/data-license/wint-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/wint-data-license.yml
created: '2026-07-17'
description: WINT (also styled Wint) is an AI-powered water management and leak-detection platform for commercial and industrial facilities. Its IoT flow sensors, automated shut-off valves, and 24/7 staffed monitoring center use signal processing and anomaly detection to catch leaks in real time across main feeds, domestic cold and hot water, HVAC loops, cooling towers, and irrigation systems, reporting 20-25% average water-consumption reduction and up to 90% less water damage and insurance loss. WINT is backed by Insight Partners and carries NSF International, ISO, and USGBC affiliations. During enrichment no public developer API, documentation, well-known discovery surface, OpenAPI, or SDK was found; this profile captures the company's public web properties and a live domain-security probe.
image: https://wint.ai/wp-content/uploads/2024/01/fav-300x300-1.webp
layout: provider
modified: '2026-07-21'
name: WINT
nav: Providers
network: true
overview: 'WINT is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Water Management, Leak Detection, Water Intelligence, and IoT.


  WINT''s developer surface includes engineering blog, support, and 8 more developer resources.'
random_paper: 10
score:
  band: emerging
  composite: 12.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 12.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.24
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 12.2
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
screenshot: https://apis.io/screenshots/wint/wint-2026-09-02T170816.png
security:
- kind: domain-security
  name: WINT Domain Security
  slug: wint-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: wint
tags:
- Company
- Water Management
- Leak Detection
- Water Intelligence
- IoT
- Facilities Management
- Sustainability
- Anomaly Detection
website: https://wint.ai/
---
