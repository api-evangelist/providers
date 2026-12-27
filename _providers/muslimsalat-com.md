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
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 13.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Free worldwide prayer‑times API delivering daily schedules for any city or coordinates, supporting 67 calculation methods, Qibla, Ramadan and iCal feeds.
  name: Prayer Times API
  slug: prayer-times-api
- description: MuslimSalat API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-12); not the provider's own document.
  name: MuslimSalat API
  slug: muslimsalat-com-api
- baseURL: https://muslimsalat.com
  baseurl_source: declared
  description: Islamic prayer times (Fajr, sunrise, Dhuhr, Asr, Maghrib, Isha), Hijri dates, Ramadan suhoor and iftar, and Qibla direction for any place, as JSON, JSONP or iCalendar. Free and in use since 2012.
  name: MuslimSalat Openapi API
  slug: muslimsalat-openapi-api
artifact_total: 9
common:
- group: design
  href: https://artifacts.apis.io/muslimsalat-com/data-model/muslimsalat-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/muslimsalat-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/muslimsalat-com/errors/muslimsalat-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/muslimsalat-com-problem-types.yml
- group: build
  href: https://artifacts.apis.io/muslimsalat-com/packages/muslimsalat-com-packages.yml
  title: ''
  type: SDKs
  url: packages/muslimsalat-com-packages.yml
- group: build
  href: https://artifacts.apis.io/muslimsalat-com/packages/muslimsalat-com-packages.yml
  title: ''
  type: Packages
  url: packages/muslimsalat-com-packages.yml
- group: design
  href: https://artifacts.apis.io/muslimsalat-com/rules/muslimsalat-com-rules.yml
  title: ''
  type: Spectral
  url: rules/muslimsalat-com-rules.yml
- group: design
  href: https://artifacts.apis.io/muslimsalat-com/json-ld/muslimsalat-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/muslimsalat-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/muslimsalat-com/vocabulary/muslimsalat-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/muslimsalat-com-vocabulary.yml
- group: auth
  href: https://artifacts.apis.io/muslimsalat-com/security/muslimsalat-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/muslimsalat-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/muslimsalat-com/conformance/muslimsalat-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/muslimsalat-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/muslimsalat-com/hosts/muslimsalat-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/muslimsalat-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/muslimsalat-com/vendors/muslimsalat-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/muslimsalat-com-vendors.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://muslimsalat.com/developers
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/MuslimSalat
- group: auth
  href: https://artifacts.apis.io/muslimsalat-com/security/muslimsalat-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/muslimsalat-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/muslimsalat-com/security/muslimsalat-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/muslimsalat-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://muslimsalat.com
- group: docs
  title: ''
  type: Documentation
  url: https://muslimsalat.com/api/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://muslimsalat.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://muslimsalat.com/terms
coverage:
  checked: '2026-12-12'
  detail: Documentation is served as HTML pages without a machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://muslimsalat.com/api/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-12'
description: MuslimSalat provides a free, worldwide prayer‑times API delivering accurate daily prayer schedules for any city or geographic coordinates. It supports 67 calculation methods, Qibla direction, Ramadan timings, and iCal feeds, with data dating back to 2012. The service is openly accessible via a documented OpenAPI 3.1 specification.
image: https://muslimsalat.com/static/og-home.jpg
json_schemas:
- name: Method
  property_count: 4
  slug: muslimsalat-com-method
- name: PrayerTimesReply
  property_count: 0
  slug: muslimsalat-com-prayer-times-reply
jsonld:
- class_count: 6
  name: Muslimsalat Com Context
  property_count: 51
  slug: muslimsalat-com-context
layout: provider
modified: '2026-12-12'
name: MuslimSalat
nav: Providers
network: true
overview: 'MuslimSalat publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Openapi API, and 2 more. Tagged areas include Prayer Times, OpenAPI, and Islamic.


  The MuslimSalat catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  MuslimSalat''s developer surface includes documentation and 18 more developer resources.'
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: MuslimSalat API Rules
  rule_count: 60
  severity_counts:
    error: 53
    hint: 0
    info: 5
    warn: 2
  slug: muslimsalat-com-rules
score:
  band: emerging
  composite: 25.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.41
      facet: regulatory
      mean: 15.1
      score: 24.5
      weight: 0.15
    base: 24.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.8
  coverage:
    artifact_dirs: 17
    catalog_earned: 52.8
    catalog_earned_first_party: 0.0
    catalog_gap: 62.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 26.2
    developer_ergonomics: 25.6
    discoverability: 48.2
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.8
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: MuslimSalat Domain Security
  slug: muslimsalat-com-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: MuslimSalat Vulnerability Disclosure
  slug: muslimsalat-com-vulnerability-disclosure
  summary_line: no policy recorded
slug: muslimsalat-com
tags:
- Prayer Times
- OpenAPI
- Islamic
website: https://muslimsalat.com
---
