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
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.github.com
  baseurl_source: declared
  description: KeHE API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-05); not the provider's own document.
  name: KeHE API
  slug: kehefooddistributors-api
artifact_total: 7
common:
- group: design
  href: https://artifacts.apis.io/kehefooddistributors/rules/kehefooddistributors-rules.yml
  title: ''
  type: Spectral
  url: rules/kehefooddistributors-rules.yml
- group: design
  href: https://artifacts.apis.io/kehefooddistributors/json-ld/kehefooddistributors-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/kehefooddistributors-context.jsonld
- group: design
  href: https://artifacts.apis.io/kehefooddistributors/vocabulary/kehefooddistributors-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/kehefooddistributors-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/kehefooddistributors/data-model/kehefooddistributors-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kehefooddistributors-data-model.yml
- group: auth
  href: https://artifacts.apis.io/kehefooddistributors/authentication/kehefooddistributors-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kehefooddistributors-authentication.yml
- group: design
  href: https://artifacts.apis.io/kehefooddistributors/conformance/kehefooddistributors-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kehefooddistributors-conformance.yml
- group: other
  href: https://artifacts.apis.io/kehefooddistributors/hosts/kehefooddistributors-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kehefooddistributors-hosts.yml
- group: other
  href: https://artifacts.apis.io/kehefooddistributors/vendors/kehefooddistributors-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kehefooddistributors-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.github.com/en/github-cli/github-cli/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://developer.kehe.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/kehe
- group: auth
  href: https://artifacts.apis.io/kehefooddistributors/security/kehefooddistributors-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kehefooddistributors-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.kehe.com
coverage:
  checked: '2026-12-05'
  detail: KeHE does not publish a public developer program or API documentation.
  evidence:
  - status: 404
    url: https://developer.kehe.com
  reason: no-developer-program
  state: none
created: '2026-12-04'
description: KeHE is a leading food distributor in the United States, providing natural, organic, fresh, and specialty products to retailers across the country. The company connects suppliers with retail partners, offering a broad portfolio of grocery items, private‑label brands, and value‑added services such as logistics, technology platforms, and marketing support. KeHE focuses on sustainable sourcing, innovative product discovery, and helping retailers meet evolving consumer demand for healthier and more diverse food options.
json_schemas:
- name: GetUserMarketplacePurchasesResponse
  property_count: 4
  slug: kehefooddistributors-get-user-marketplace-purchases-response
- name: PostApplicationsClientidTokenRequest
  property_count: 1
  slug: kehefooddistributors-post-applications-clientid-token-request
jsonld:
- class_count: 2
  name: Kehefooddistributors Context
  property_count: 5
  slug: kehefooddistributors-context
layout: provider
modified: '2026-12-04'
name: KeHE
nav: Providers
network: true
overview: 'KeHE is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Food, Distribution, Retail, Organic, and Natural.


  The KeHE catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  KeHE''s developer surface includes authentication, getting-started guide, documentation, and 10 more developer resources.'
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: KeHE API Rules
  rule_count: 44
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 3
  slug: kehefooddistributors-rules
score:
  band: emerging
  composite: 21.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    base: 22.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.7
  coverage:
    artifact_dirs: 17
    catalog_earned: 54.8
    catalog_earned_first_party: 0.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 24.3
    developer_ergonomics: 32.6
    discoverability: 62.5
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.7
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kehefooddistributors/kehefooddistributors-2026-12-08T222613.png
security:
- kind: authentication
  name: KeHE Authentication
  slug: kehefooddistributors-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: KeHE Domain Security
  slug: kehefooddistributors-domain-security
  summary_line: TLSv1.3 · DMARC
slug: kehefooddistributors
tags:
- Food
- Distribution
- Retail
- Organic
- Natural
website: https://www.kehe.com
---
