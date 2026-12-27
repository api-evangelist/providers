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
- description: API documentation hosted on the provider's help site.
  name: Bathhouse API
  slug: bathhouse-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/bathhouse/hosts/bathhouse-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bathhouse-hosts.yml
- group: other
  href: https://artifacts.apis.io/bathhouse/vendors/bathhouse-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bathhouse-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.abathhouse.com/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://help.abathhouse.com/hc/en-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.abathhouse.com/privacy-policy
- group: docs
  title: ''
  type: Documentation
  url: https://help.abathhouse.com/
- group: auth
  href: https://artifacts.apis.io/bathhouse/security/bathhouse-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bathhouse-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.abathhouse.com
- group: commercial
  href: https://artifacts.apis.io/bathhouse/terms/bathhouse-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bathhouse-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bathhouse/privacy/bathhouse-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bathhouse-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bathhouse/eligibility/bathhouse-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bathhouse-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bathhouse/ai-preferences/bathhouse-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bathhouse-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bathhouse/data-license/bathhouse-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bathhouse-data-license.yml
coverage:
  checked: '2026-09-27'
  detail: Help site renders documentation via JavaScript, no machine‑readable spec was found.
  evidence:
  - status: 403
    url: https://help.abathhouse.com/hc/en-us
  reason: js-rendered-docs
  state: unreadable
created: '2026-09-27'
description: Bathhouse is a wellness brand operating boutique bathhouse locations offering sauna, steam, cold plunge, massage, and body treatments across major US cities. The company focuses on health, relaxation, and community experiences, providing membership and day‑pass options, as well as retail products. While primarily a physical‑service business, it maintains a digital presence for bookings, information, and community engagement.
image: http://static1.squarespace.com/static/5f627ccbb290eb31d9234aee/t/69d54e1eee588532aa09eb93/1668716808324/BATHHOUSE_Pools+02_Adrian+Gaut.jpg?format=1500w
layout: provider
modified: '2026-09-27'
name: Bathhouse
nav: Providers
network: true
overview: 'Bathhouse is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Wellness, Spa, Sauna, Membership, and Health.


  Bathhouse''s developer surface includes support, documentation, and 11 more developer resources.'
random_paper: 3
score:
  band: emerging
  composite: 14.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 14.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.38
  coverage:
    artifact_dirs: 10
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
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 14.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bathhouse/bathhouse-2026-10-11T101620.png
security:
- kind: domain-security
  name: Bathhouse Domain Security
  slug: bathhouse-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bathhouse
tags:
- Wellness
- Spa
- Sauna
- Membership
- Health
website: https://www.abathhouse.com
---
