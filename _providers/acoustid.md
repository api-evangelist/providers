---
access_model:
  confidence: low
  label: Freemium (free trial)
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: true
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: documented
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 1.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST API for audio fingerprint lookup and submission. Accepts Chromaprint-generated fingerprints and returns AcoustID track identifiers along with linked MusicBrainz metadata including recordings, art
  name: AcoustID Web Service API
  slug: acoustid-api
artifact_total: 7
common:
- group: agent
  href: https://artifacts.apis.io/acoustid/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/acoustid/rules/acoustid-rules.yml
  title: ''
  type: Spectral
  url: rules/acoustid-rules.yml
- group: design
  href: https://artifacts.apis.io/acoustid/json-ld/acoustid-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/acoustid-context.jsonld
- group: design
  href: https://artifacts.apis.io/acoustid/vocabulary/acoustid-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/acoustid-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/acoustid/data-model/acoustid-data-model.yml
  title: ''
  type: DataModel
  url: data-model/acoustid-data-model.yml
- group: design
  href: https://artifacts.apis.io/acoustid/conformance/acoustid-conformance.yml
  title: ''
  type: Conformance
  url: conformance/acoustid-conformance.yml
- group: other
  href: https://artifacts.apis.io/acoustid/hosts/acoustid-hosts.yml
  title: ''
  type: Hosts
  url: hosts/acoustid-hosts.yml
- group: other
  href: https://artifacts.apis.io/acoustid/vendors/acoustid-vendors.yml
  title: ''
  type: Vendors
  url: vendors/acoustid-vendors.yml
- group: build
  href: https://artifacts.apis.io/acoustid/packages/acoustid-packages.yml
  title: ''
  type: SDKs
  url: packages/acoustid-packages.yml
- group: build
  href: https://artifacts.apis.io/acoustid/packages/acoustid-packages.yml
  title: ''
  type: Packages
  url: packages/acoustid-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.acoustid.org/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://acoustid.org/privacy
- group: start
  title: ''
  type: Login
  url: https://acoustid.org/login
- group: auth
  href: https://artifacts.apis.io/acoustid/security/acoustid-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/acoustid-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://acoustid.org/
- group: docs
  title: ''
  type: Documentation
  url: https://acoustid.org/webservice
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/acoustid
- group: company
  title: ''
  type: Blog
  url: https://blog.acoustid.org/
- group: commercial
  title: ''
  type: Pricing
  url: https://acoustid.biz/
- group: other
  title: ''
  type: X
  url: https://twitter.com/acoustid
- group: commercial
  href: https://artifacts.apis.io/acoustid/plans/acoustid-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/acoustid-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/acoustid/rate-limits/acoustid-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/acoustid-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/acoustid/finops/acoustid-finops.yml
  title: ''
  type: FinOps
  url: finops/acoustid-finops.yml
coverage:
  checked: '2026-12-07'
  detail: AcoustID documentation pages do not expose a machine‑readable OpenAPI/GraphQL/AsyncAPI contract.
  evidence:
  - status: 200
    url: https://acoustid.org/webservice
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-06-13'
description: AcoustID is an open-source audio fingerprinting service providing a REST API for identifying music tracks by audio fingerprint and linking results to MusicBrainz metadata records. Built on the Chromaprint library, it offers a crowdsourced fingerprint database free for non-commercial use, with commercial plans available through AcoustID OÜ.
finops:
- has_sources: false
  method: generated
  name: AcoustID Finops
  primary_unit: ''
  service_category: ''
  slug: acoustid-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/acoustid.png
jsonld:
- class_count: 1
  name: Acoustid Context
  property_count: 2
  slug: acoustid-context
layout: provider
modified: '2026-06-13'
name: AcoustID
nav: Providers
network: true
overview: 'AcoustID is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Audio, Fingerprinting, Music, MusicBrainz, and Open Source.


  The AcoustID catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  AcoustID''s developer surface includes documentation, engineering blog, pricing, and 20 more developer resources.'
plans:
- name: AcoustID Plans Pricing
  plan_count: 5
  slug: acoustid-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 2
  name: AcoustID Rate Limits
  slug: acoustid-rate-limits
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: AcoustID API Rules
  rule_count: 35
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 1
  slug: acoustid-rules
score:
  band: emerging
  composite: 25.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.85
      facet: regulatory
      mean: 15.1
      score: 9.4
      weight: 0.15
    base: 26.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.74
  coverage:
    artifact_dirs: 23
    catalog_earned: 52.8
    catalog_earned_first_party: 0.0
    catalog_gap: 62.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 9.9
    developer_ergonomics: 24.9
    discoverability: 66.1
    operational_transparency: 23.8
  previous_composite: 25.7
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/acoustid/acoustid-2026-06-20T163933.png
security:
- kind: domain-security
  name: AcoustID Domain Security
  slug: acoustid-domain-security
  summary_line: TLSv1.3 · DMARC
slug: acoustid
tags:
- Audio
- Fingerprinting
- Music
- MusicBrainz
- Open Source
- Identification
website: https://acoustid.org/
---
