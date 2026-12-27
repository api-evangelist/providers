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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Fleet management API (no public documentation found)
  name: Zonar API
  slug: zonar-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/zonar-systems/well-known/zonar-systems-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zonar-systems-well-known.yml
- group: other
  href: https://artifacts.apis.io/zonar-systems/hosts/zonar-systems-hosts.yml
  title: ''
  type: Hosts
  url: hosts/zonar-systems-hosts.yml
- group: other
  href: https://artifacts.apis.io/zonar-systems/vendors/zonar-systems-vendors.yml
  title: ''
  type: Vendors
  url: vendors/zonar-systems-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.zonar.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.zonar.com/privacy/
- group: start
  title: ''
  type: Login
  url: https://partnernetwork.zonar.com/User/Login
- group: other
  title: ''
  type: Leadership
  url: https://www.zonar.com/leadership
- group: company
  title: ''
  type: Blog
  url: https://www.zonar.com/blog
- group: auth
  href: https://artifacts.apis.io/zonar-systems/security/zonar-systems-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zonar-systems-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.zonar.com
- group: commercial
  href: https://artifacts.apis.io/zonar-systems/terms/zonar-systems-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/zonar-systems-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/zonar-systems/privacy/zonar-systems-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/zonar-systems-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/zonar-systems/data-license/zonar-systems-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/zonar-systems-data-license.yml
coverage:
  checked: '2026-10-14'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on the API host (https://api.zonar.com/openapi.json returned 0 bytes).
  evidence:
  - status: 0
    url: https://api.zonar.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-13'
description: Zonar provides fleet management technology that improves safety, efficiency, and compliance for transportation companies. Their platform includes telematics, driver tools, predictive maintenance, fuel analytics, and a marketplace of third‑party apps. Zonar serves industries such as construction, utilities, and vocational fleets, offering solutions like asset tracking, dash‑cam video, and electronic logging devices. The company emphasizes safety, regulatory compliance, and operational insight for fleets of all sizes.
layout: provider
modified: '2026-10-13'
name: Zonar Systems
nav: Providers
network: true
overview: 'Zonar Systems is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fleet Management, Telematics, Safety, and Compliance.


  Zonar Systems'' developer surface includes engineering blog and 12 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 11.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 11.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.72
  coverage:
    artifact_dirs: 11
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 11.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/zonar-systems/zonar-systems-2026-11-03T150540.png
security:
- kind: domain-security
  name: Zonar Systems Domain Security
  slug: zonar-systems-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: zonar-systems
tags:
- Company
- Fleet Management
- Telematics
- Safety
- Compliance
website: https://www.zonar.com
---
