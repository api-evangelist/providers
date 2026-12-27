---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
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
    event_surface_described: documented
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 36.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: IcePanel provides a REST API for its platform, documented in the developer docs.
  name: IcePanel REST API
  slug: icepanel-rest-api
- baseURL: https://api.icepanel.io
  baseurl_source: declared
  description: IcePanel API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-17); not the provider's own document.
  name: IcePanel API
  slug: icepanel-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/icepanel/vendors/icepanel-vendors.yml
  title: ''
  type: Vendors
  url: vendors/icepanel-vendors.yml
- group: operate
  href: https://artifacts.apis.io/icepanel/rate-limits/icepanel-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/icepanel-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/icepanel/plans/icepanel-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/icepanel-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/icepanel/rules/icepanel-rules.yml
  title: ''
  type: Spectral
  url: rules/icepanel-rules.yml
- group: design
  href: https://artifacts.apis.io/icepanel/json-ld/icepanel-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/icepanel-context.jsonld
- group: design
  href: https://artifacts.apis.io/icepanel/vocabulary/icepanel-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/icepanel-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/icepanel/data-model/icepanel-data-model.yml
  title: ''
  type: DataModel
  url: data-model/icepanel-data-model.yml
- group: auth
  href: https://artifacts.apis.io/icepanel/authentication/icepanel-authentication.yml
  title: ''
  type: Authentication
  url: authentication/icepanel-authentication.yml
- group: design
  href: https://artifacts.apis.io/icepanel/conformance/icepanel-conformance.yml
  title: ''
  type: Conformance
  url: conformance/icepanel-conformance.yml
- group: agent
  href: https://artifacts.apis.io/icepanel/llms/icepanel-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/icepanel-llms.txt
- group: auth
  href: https://artifacts.apis.io/icepanel/well-known/icepanel-developer-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/icepanel-developer-security.txt
- group: agent
  href: https://artifacts.apis.io/icepanel/well-known/icepanel-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/icepanel-well-known.yml
- group: other
  href: https://artifacts.apis.io/icepanel/hosts/icepanel-hosts.yml
  title: ''
  type: Hosts
  url: hosts/icepanel-hosts.yml
- group: build
  href: https://artifacts.apis.io/icepanel/packages/icepanel-packages.yml
  title: ''
  type: SDKs
  url: packages/icepanel-packages.yml
- group: build
  href: https://artifacts.apis.io/icepanel/packages/icepanel-packages.yml
  title: ''
  type: Packages
  url: packages/icepanel-packages.yml
- group: design
  title: ''
  type: Webhooks
  url: https://icepanel.io/integrations/webhooks
- group: commercial
  title: ''
  type: TermsOfService
  url: https://icepanel.io/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://icepanel.io/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://icepanel.io/pricing
- group: build
  title: ''
  type: Postman
  url: https://learning.postman.com/docs/integrations/available-integrations/working-with-openAPI/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.icepanel.io
- group: operate
  title: ''
  type: ChangeLog
  url: https://feedback.icepanel.io/changelog
- group: company
  title: ''
  type: Blog
  url: https://icepanel.io/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.icepanel.io/developer-guide/getting-started/introduction
- group: docs
  title: ''
  type: Documentation
  url: https://developer.icepanel.io/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.icepanel.io/llms.txt
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/IcePanel
- group: auth
  href: https://artifacts.apis.io/icepanel/security/icepanel-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/icepanel-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://icepanel.io
created: '2026-12-17'
description: IcePanel provides a cloud‑based platform for managing and visualizing data from solar panel installations. It offers real‑time monitoring, performance analytics, and automated alerts to help operators optimize energy production and maintenance schedules. The service integrates with various hardware vendors and supports RESTful APIs for data retrieval, device control, and reporting, targeting renewable energy companies and large‑scale solar farm operators.
image: https://icepanel.io/social-media.png
json_schemas:
- name: GetV1LandscapesLandscapeidVersionsVersionidAdrsResponse
  property_count: 2
  slug: icepanel-get-v1-landscapes-landscapeid-versions-versionid-adrs-response
- name: GetV1LandscapesLandscapeidVersionsVersionidDraftsDraftidResp
  property_count: 1
  slug: icepanel-get-v1-landscapes-landscapeid-versions-versionid-drafts-draftid-resp
- name: GetV1LandscapesLandscapeidVersionsVersionidFlowsResponse
  property_count: 2
  slug: icepanel-get-v1-landscapes-landscapeid-versions-versionid-flows-response
- name: GetV1OrganizationsOrganizationidTeamsResponse
  property_count: 1
  slug: icepanel-get-v1-organizations-organizationid-teams-response
- name: PatchV1LandscapesLandscapeidVersionsVersionidAdrsAdridReques
  property_count: 7
  slug: icepanel-patch-v1-landscapes-landscapeid-versions-versionid-adrs-adrid-reques
- name: PostV1LandscapesLandscapeidVersionsVersionidAdrsRequest
  property_count: 8
  slug: icepanel-post-v1-landscapes-landscapeid-versions-versionid-adrs-request
jsonld:
- class_count: 11
  name: Icepanel Context
  property_count: 16
  slug: icepanel-context
layout: provider
modified: '2026-12-17'
name: IcePanel
nav: Providers
network: true
overview: 'IcePanel is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Solar, Energy, Monitoring, and Analytics.


  The IcePanel catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  IcePanel''s developer surface includes authentication, pricing, changelog, engineering blog, getting-started guide, documentation, API reference, and 22 more developer resources.'
plans:
- name: IcePanel Plans Pricing
  plan_count: 4
  slug: icepanel-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 3
  name: IcePanel Rate Limits
  slug: icepanel-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: IcePanel API Rules
  rule_count: 49
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 1
  slug: icepanel-rules
score:
  band: developing
  composite: 49.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.65
      facet: regulatory
      mean: 13.2
      score: 24.2
      weight: 0.15
    base: 47.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.48
  coverage:
    artifact_dirs: 20
    catalog_earned: 81.8
    catalog_earned_first_party: 24.0
    catalog_gap: 33.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 26.2
    developer_ergonomics: 62.8
    discoverability: 75.0
    operational_transparency: 64.3
  previous_composite: 49.5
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
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 24.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: IcePanel Authentication
  slug: icepanel-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: IcePanel Domain Security
  slug: icepanel-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: icepanel
tags:
- Company
- Solar
- Energy
- Monitoring
- Analytics
website: https://icepanel.io
---
