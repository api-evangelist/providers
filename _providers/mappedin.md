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
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
  score: 13.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Provides indoor mapping and wayfinding REST endpoints as documented on the developer portal.
  name: Mappedin REST API
  slug: mappedin-rest-api
- baseURL: https://app.mappedin.com
  baseurl_source: declared
  description: Mappedin API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-15); not the provider's own document.
  name: Mappedin API
  slug: mappedin-api
artifact_total: 12
common:
- group: design
  href: https://artifacts.apis.io/mappedin/rules/mappedin-rules.yml
  title: ''
  type: Spectral
  url: rules/mappedin-rules.yml
- group: design
  href: https://artifacts.apis.io/mappedin/json-ld/mappedin-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mappedin-context.jsonld
- group: design
  href: https://artifacts.apis.io/mappedin/vocabulary/mappedin-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mappedin-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/mappedin/data-model/mappedin-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mappedin-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.mappedin.com/
- group: design
  href: https://artifacts.apis.io/mappedin/conformance/mappedin-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mappedin-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mappedin/llms/mappedin-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mappedin-llms.txt
- group: auth
  href: https://artifacts.apis.io/mappedin/well-known/mappedin-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mappedin-support-security.txt
- group: auth
  href: https://artifacts.apis.io/mappedin/well-known/mappedin-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mappedin-help-security.txt
- group: agent
  href: https://artifacts.apis.io/mappedin/well-known/mappedin-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mappedin-well-known.yml
- group: other
  href: https://artifacts.apis.io/mappedin/hosts/mappedin-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mappedin-hosts.yml
- group: other
  href: https://artifacts.apis.io/mappedin/vendors/mappedin-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mappedin-vendors.yml
- group: build
  href: https://artifacts.apis.io/mappedin/packages/mappedin-packages.yml
  title: ''
  type: Packages
  url: packages/mappedin-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://info.mappedin.com/terms
- group: operate
  title: ''
  type: Support
  url: https://help.mappedin.com/en/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.mappedin.com/
- group: auth
  title: ''
  type: Security
  url: https://www.mappedin.com/security/
- group: build
  title: ''
  type: SDKs
  url: https://www.mappedin.com/sdk/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://info.mappedin.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.mappedin.com/pricing/
- group: company
  title: ''
  type: Newsroom
  url: https://www.mappedin.com/resources/news/southwest-general-introduces-interactive-digital-wayfinding/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/MappedIn/
- group: company
  title: ''
  type: Blog
  url: https://www.mappedin.com/resources/blog/retail-leasing/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.mappedin.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.mappedin.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/mappedin/security/mappedin-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/mappedin-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/mappedin/security/mappedin-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mappedin-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.mappedin.com
coverage:
  checked: '2026-12-15'
  detail: Docs page https://docs.mappedin.com/mappedin-rest-api returns no machine-readable OpenAPI spec despite being a REST API reference.
  evidence:
  - status: 200
    url: https://docs.mappedin.com/mappedin-rest-api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-15'
description: Mappedin provides indoor mapping and wayfinding software for enterprise venues. Founded in Waterloo, Ontario in 2011, it creates digital infrastructure for physical spaces, helping owners, operators and visitors understand, navigate and protect complex indoor environments across airports, malls, stadiums, hospitals and more.
image: https://www.mappedin.com/static/b9deabc1aef1aed25976c3a2898f402c/mappedin-open-graph.jpg
json_schemas:
- name: GetV1SvgVenueidDownloadResponse
  property_count: 2
  slug: mappedin-get-v1-svg-venueid-download-response
- name: GetV1VenueResponse
  property_count: 2
  slug: mappedin-get-v1-venue-response
- name: GetV1VenueVenueidMvfResponse
  property_count: 2
  slug: mappedin-get-v1-venue-venueid-mvf-response
- name: GetV1WorkspaceResponse
  property_count: 2
  slug: mappedin-get-v1-workspace-response
- name: GetV1WorkspaceWorkspaceidInviteResponse
  property_count: 2
  slug: mappedin-get-v1-workspace-workspaceid-invite-response
- name: GetVenueVenueidMvfResponse
  property_count: 3
  slug: mappedin-get-venue-venueid-mvf-response
jsonld:
- class_count: 37
  name: Mappedin Context
  property_count: 23
  slug: mappedin-context
layout: provider
modified: '2026-12-15'
name: Mappedin
nav: Providers
network: true
overview: 'Mappedin is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Indoor Mapping, Wayfinding, Venue Management, Security, and Analytics.


  The Mappedin catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Mappedin''s developer surface includes support, pricing, engineering blog, documentation, API reference, and 23 more developer resources.'
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Mappedin API Rules
  rule_count: 41
  severity_counts:
    error: 34
    hint: 0
    info: 2
    warn: 5
  slug: mappedin-rules
score:
  band: thin
  composite: 37.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.69
      facet: regulatory
      mean: 15.1
      score: 26.4
      weight: 0.15
    base: 35.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.96
  coverage:
    artifact_dirs: 17
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 22.0
    contract_quality: 30.1
    developer_ergonomics: 30.2
    discoverability: 76.8
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 37.0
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
    score: 26.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Mappedin Domain Security
  slug: mappedin-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Mappedin Trust Center
  slug: mappedin-trust-center
  summary_line: SOC 2, GDPR
slug: mappedin
tags:
- Indoor Mapping
- Wayfinding
- Venue Management
- Security
- Analytics
- Leasing
- Parking
- SDK
website: https://www.mappedin.com
---
