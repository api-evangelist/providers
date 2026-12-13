---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: documented
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.7
  scored_at: '2026-12-12'
api_count: 2
apis:
- description: REST API for LOTS applications as documented in the developer portal.
  name: Lots Directory API
  slug: lots-directory-api-2
- baseURL: https://api.lots.directory
  baseurl_source: declared
  description: The Lotsdirectory API from LotsDirectory — 27 operation(s) for lotsdirectory.
  name: LotsDirectory Lotsdirectory API
  slug: lots-directory-lotsdirectory-api
artifact_total: 15
common:
- group: operate
  href: https://artifacts.apis.io/lots-directory/changelog/lots-directory-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/lots-directory-changelog.yml
- group: agent
  href: https://artifacts.apis.io/lots-directory/mcp/lots-directory-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/lots-directory-mcp.yml
- group: auth
  href: https://artifacts.apis.io/lots-directory/authentication/lots-directory-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lots-directory-authentication.yml
- group: auth
  href: https://artifacts.apis.io/lots-directory/well-known/lots-directory-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lots-directory-www-security.txt
- group: commercial
  href: https://artifacts.apis.io/lots-directory/plans/lots-directory-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lots-directory-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/lots-directory/rules/lots-directory-rules.yml
  title: ''
  type: Spectral
  url: rules/lots-directory-rules.yml
- group: design
  href: https://artifacts.apis.io/lots-directory/json-ld/lots-directory-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/lots-directory-context.jsonld
- group: design
  href: https://artifacts.apis.io/lots-directory/vocabulary/lots-directory-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lots-directory-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/lots-directory/data-model/lots-directory-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lots-directory-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://www.lotstech.com/security
- group: design
  href: https://artifacts.apis.io/lots-directory/conformance/lots-directory-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lots-directory-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lots-directory/llms/lots-directory-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lots-directory-llms.txt
- group: auth
  href: https://artifacts.apis.io/lots-directory/well-known/lots-directory-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lots-directory-support-security.txt
- group: auth
  href: https://artifacts.apis.io/lots-directory/well-known/lots-directory-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lots-directory-security.txt
- group: agent
  href: https://artifacts.apis.io/lots-directory/well-known/lots-directory-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lots-directory-well-known.yml
- group: other
  href: https://artifacts.apis.io/lots-directory/hosts/lots-directory-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lots-directory-hosts.yml
- group: other
  href: https://artifacts.apis.io/lots-directory/vendors/lots-directory-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lots-directory-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://support.lots.directory/
- group: commercial
  title: ''
  type: Pricing
  url: https://lots.directory/pricing
- group: start
  title: ''
  type: Login
  url: https://api.lots.directory/login
- group: docs
  title: ''
  type: Documentation
  url: https://api.lots.directory/docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://support.lots.directory/changelog
- group: auth
  href: https://artifacts.apis.io/lots-directory/security/lots-directory-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/lots-directory-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/lots-directory/security/lots-directory-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lots-directory-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lots.directory/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://api.lots.directory/mcp
  - status: 401
    url: https://api.lotstech.com/mcp
  - status: 200
    url: https://lots.directory/
  reason: partner-login
  state: gated
created: '2026-11-17'
description: LotsDirectory is a platform that aggregates weekly product launches and new products, providing a searchable launch board powered by AI. It helps creators submit their launches, get discovered across 186 verified directories, and offers tools for SEO and visibility. The service aims to centralize product announcements, making it easier for audiences to find emerging tools and services in one place.
image: https://lots.directory/og-image.png
json_schemas:
- name: GetApiV1LotsdirectoryListingsIdAnalyticsResponse
  property_count: 3
  slug: lots-directory-get-api-v1-lotsdirectory-listings-id-analytics-response
- name: GetApiV1LotsdirectoryListingsIdResponse
  property_count: 4
  slug: lots-directory-get-api-v1-lotsdirectory-listings-id-response
- name: PatchApiV1LotsdirectoryMeProfileRequest
  property_count: 1
  slug: lots-directory-patch-api-v1-lotsdirectory-me-profile-request
- name: PostApiV1LotsdirectoryImagesRequest
  property_count: 4
  slug: lots-directory-post-api-v1-lotsdirectory-images-request
- name: PostApiV1LotsdirectoryImagesUploadsCompleteRequest
  property_count: 1
  slug: lots-directory-post-api-v1-lotsdirectory-images-uploads-complete-request
- name: PostApiV1LotsdirectoryImagesUploadsRequest
  property_count: 1
  slug: lots-directory-post-api-v1-lotsdirectory-images-uploads-request
jsonld:
- class_count: 25
  name: Lots Directory Context
  property_count: 33
  slug: lots-directory-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.lots.directory.
  name: LotsDirectory MCP Server
  slug: lots-directory-mcp-yml
modified: '2026-11-17'
name: LotsDirectory
nav: Providers
network: true
overview: 'LotsDirectory is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including Lotsdirectory API, and 1 more. Tagged areas include Directories, Product Launch, SEO, Software-as-a-Service, and Launches.


  The LotsDirectory catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  LotsDirectory''s developer surface includes changelog, authentication, support, pricing, documentation, and 20 more developer resources.'
plans:
- name: LotsDirectory Plans Pricing
  plan_count: 1
  slug: lots-directory-plans-pricing
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: LotsDirectory API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: lots-directory-rules
score:
  band: thin
  composite: 34.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.11
      facet: regulatory
      mean: 15.1
      score: 22.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.07
  coverage:
    artifact_dirs: 20
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.1
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 28.3
    developer_ergonomics: 25.6
    discoverability: 85.0
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.2
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 2
      marker_coverage: 100.0
      total: 2
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.5
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/lots-directory/lots-directory-2026-12-08T225347.png
security:
- kind: authentication
  name: LotsDirectory Authentication
  slug: lots-directory-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: LotsDirectory Domain Security
  slug: lots-directory-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: LotsDirectory Vulnerability Disclosure
  slug: lots-directory-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: lots-directory
tags:
- Directories
- Product Launch
- SEO
- Software-as-a-Service
- Launches
website: https://lots.directory/
---
