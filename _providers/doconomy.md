---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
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
    operation_distinctiveness: distinct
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
  score: 16.9
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: JSON REST API for Doconomy Impact Finance.
  name: Impact Finance API
  slug: impact-finance-api-2
- description: Doconomy impact finance API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-30); not the provider's own document.
  name: Doconomy impact finance API
  slug: impact-finance-api
- description: Doconomy impact transactions API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-30); not the provider's own document.
  name: Doconomy impact transactions API
  slug: impact-transactions-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/doconomy/capabilities/doconomy-capability-edges.yml
  title: Doconomy Business Capability Map
  type: CapabilityMap
  url: capabilities/doconomy-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/doconomy/rules/doconomy-rules.yml
  title: ''
  type: Spectral
  url: rules/doconomy-rules.yml
- group: design
  href: https://artifacts.apis.io/doconomy/json-ld/doconomy-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/doconomy-context.jsonld
- group: design
  href: https://artifacts.apis.io/doconomy/vocabulary/doconomy-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/doconomy-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/doconomy/data-model/doconomy-data-model.yml
  title: ''
  type: DataModel
  url: data-model/doconomy-data-model.yml
- group: operate
  href: https://artifacts.apis.io/doconomy/changelog/doconomy-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/doconomy-changelog.yml
- group: auth
  href: https://artifacts.apis.io/doconomy/authentication/doconomy-authentication.yml
  title: ''
  type: Authentication
  url: authentication/doconomy-authentication.yml
- group: design
  href: https://artifacts.apis.io/doconomy/conformance/doconomy-conformance.yml
  title: ''
  type: Conformance
  url: conformance/doconomy-conformance.yml
- group: other
  href: https://artifacts.apis.io/doconomy/hosts/doconomy-hosts.yml
  title: ''
  type: Hosts
  url: hosts/doconomy-hosts.yml
- group: other
  href: https://artifacts.apis.io/doconomy/vendors/doconomy-vendors.yml
  title: ''
  type: Vendors
  url: vendors/doconomy-vendors.yml
- group: build
  href: https://artifacts.apis.io/doconomy/packages/doconomy-packages.yml
  title: ''
  type: SDKs
  url: packages/doconomy-packages.yml
- group: build
  href: https://artifacts.apis.io/doconomy/packages/doconomy-packages.yml
  title: ''
  type: Packages
  url: packages/doconomy-packages.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.doconomy.com/legal/privacy-notice
- group: other
  title: ''
  type: Leadership
  url: https://www.doconomy.com/about/team/juho-karhu
- group: docs
  title: ''
  type: Documentation
  url: https://customer.doconomy.com/docs/contact
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/doconomy
- group: auth
  href: https://artifacts.apis.io/doconomy/security/doconomy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/doconomy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.doconomy.com
created: '2026-11-30'
description: Doconomy AB is a Swedish fintech company focused on promoting sustainable consumption and climate‑positive finance. It offers digital solutions that help individuals and businesses track, understand, and reduce their environmental impact through data‑driven insights, climate‑literacy tools, and impact‑transaction services. By integrating climate data into everyday financial decisions, Doconomy enables users to align spending with planetary limits and supports organizations in reporting and improving their sustainability performance.
image: https://a.storyblok.com/f/257470/7800x4387/b4c1badbf5/doconomy-summit.jpg/m/1200x630
json_schemas:
- name: PatchAccountsIdResponse
  property_count: 2
  slug: doconomy-patch-accounts-id-response
- name: PatchTransactionsIdResponse
  property_count: 2
  slug: doconomy-patch-transactions-id-response
- name: PostAccountsResponse
  property_count: 3
  slug: doconomy-post-accounts-response
- name: PostDreamsResponse
  property_count: 2
  slug: doconomy-post-dreams-response
- name: PostPaymentsBatchResponse
  property_count: 2
  slug: doconomy-post-payments-batch-response
- name: PostUsersResponse
  property_count: 2
  slug: doconomy-post-users-response
- name: PutTransactionsResponse
  property_count: 5
  slug: doconomy-put-transactions-response
jsonld:
- class_count: 8
  name: Doconomy Context
  property_count: 0
  slug: doconomy-context
layout: provider
modified: '2026-11-30'
name: Doconomy
nav: Providers
network: true
overview: 'Doconomy is listed with 3 APIs on the [APIs.io](https://apis.io/) network, including impact finance API, impact transactions API, and 1 more. Tagged areas include Fintech, Sustainability, Climate, Finance, and Sweden.


  The Doconomy catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Doconomy''s developer surface includes changelog, authentication, documentation, and 15 more developer resources.'
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 75
  extends:
  - spectral:oas
  name: Doconomy API Rules
  rule_count: 34
  severity_counts:
    error: 32
    hint: 0
    info: 1
    warn: 1
  slug: doconomy-rules
score:
  band: emerging
  composite: 24.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 15.1
      score: 16.1
      weight: 0.15
    base: 24.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.87
  coverage:
    artifact_dirs: 19
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 23.6
    developer_ergonomics: 27.9
    discoverability: 64.3
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - sweden
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.9
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 3
      marker_coverage: 100.0
      total: 3
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Doconomy Authentication
  slug: doconomy-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Doconomy Domain Security
  slug: doconomy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: doconomy
tags:
- Fintech
- Sustainability
- Climate
- Finance
- Sweden
- Company
website: https://www.doconomy.com
---
