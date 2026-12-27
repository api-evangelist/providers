---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - sandbox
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 15.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://mosip.io
  baseurl_source: declared
  description: 'MOSIP API as documented publicly: 62 operations. Contract generated from the documentation by API Evangelist (2026-11-09); not the provider''s own document.'
  name: MOSIP API
  slug: mosip-io-api
artifact_total: 10
common:
- group: design
  href: https://artifacts.apis.io/mosip-io/rules/mosip-io-rules.yml
  title: ''
  type: Spectral
  url: rules/mosip-io-rules.yml
- group: design
  href: https://artifacts.apis.io/mosip-io/json-ld/mosip-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mosip-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/mosip-io/vocabulary/mosip-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mosip-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/mosip-io/data-model/mosip-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mosip-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/mosip-io/changelog/mosip-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/mosip-io-changelog.yml
- group: start
  href: https://artifacts.apis.io/mosip-io/sandbox/mosip-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/mosip-io-sandbox.yml
- group: design
  href: https://artifacts.apis.io/mosip-io/conformance/mosip-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mosip-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mosip-io/llms/mosip-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mosip-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/mosip-io/well-known/mosip-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mosip-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/mosip-io/hosts/mosip-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mosip-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/mosip-io/vendors/mosip-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mosip-io-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mosip.io/privacy_policy
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.mosip.io/1.2.0/roadmap-and-releases/releases
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.mosip.io/1.2.0/readme/collab-getting-started-guide
- group: auth
  href: https://artifacts.apis.io/mosip-io/security/mosip-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mosip-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.mosip.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.mosip.io/1.2.0/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://community.mosip.io/
- group: other
  title: ''
  type: Marketplace
  url: https://marketplace.mosip.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mosip
coverage:
  checked: '2026-11-09'
  detail: Documentation pages are rendered via GitBook JavaScript, preventing machine‑readable spec extraction.
  evidence:
  - status: 200
    url: https://docs.mosip.io/1.2.0/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-09'
description: MOSIP (Modular Open Source Identity Platform) is a digital public good providing open‑source, modular software for national identity systems. Established in 2018, MOSIP enables governments to build secure, inclusive ID infrastructures, offering customizable modules for registration, authentication, and credential issuance. It emphasizes security, privacy, and vendor‑neutrality, supporting deployments across dozens of countries and serving millions of citizens worldwide.
image: https://mosip.io/images/mosipn-logo.png
json_schemas:
- name: PostBlacklistedwordsSearchRequest
  property_count: 9
  slug: mosip-io-post-blacklistedwords-search-request
- name: PostGendersSearchRequest
  property_count: 13
  slug: mosip-io-post-genders-search-request
- name: PostHolidaysRequest
  property_count: 8
  slug: mosip-io-post-holidays-request
- name: PostLocationsRequest
  property_count: 7
  slug: mosip-io-post-locations-request
- name: PutHolidaysRequest
  property_count: 8
  slug: mosip-io-put-holidays-request
- name: PutLocationsRequest
  property_count: 7
  slug: mosip-io-put-locations-request
jsonld:
- class_count: 79
  name: Mosip Io Context
  property_count: 70
  slug: mosip-io-context
layout: provider
modified: '2026-11-09'
name: MOSIP
nav: Providers
network: true
overview: 'MOSIP is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Identity, Open Source, Digital Public Good, Government, and Modular.


  The MOSIP catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  MOSIP''s developer surface includes changelog, sandbox, getting-started guide, documentation, and 16 more developer resources.'
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: MOSIP API Rules
  rule_count: 42
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 5
  slug: mosip-io-rules
score:
  band: thin
  composite: 30.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.41
      facet: regulatory
      mean: 13.3
      score: 10.6
      weight: 0.15
    base: 30.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.32
  coverage:
    artifact_dirs: 20
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 35.6
    contract_quality: 30.1
    developer_ergonomics: 37.2
    discoverability: 73.2
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.3
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 10.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: MOSIP Domain Security
  slug: mosip-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mosip-io
tags:
- Identity
- Open Source
- Digital Public Good
- Government
- Modular
website: https://www.mosip.io/
---
