---
access_model:
  confidence: high
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.spcsft.com
  baseurl_source: declared
  description: SateAIs REST API from Space Shift, which exposes five asynchronous detection endpoints (ship, oil slick, new building, disappeared building and time-series change, plus a new-building preview) and thr
  name: SateAIs API
  slug: spaceshiftinc-api
artifact_total: 16
common:
- group: operate
  href: https://artifacts.apis.io/spaceshiftinc/rate-limits/spaceshiftinc-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/spaceshiftinc-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/spaceshiftinc/plans/spaceshiftinc-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/spaceshiftinc-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/spaceshiftinc/rules/spaceshiftinc-rules.yml
  title: ''
  type: Spectral
  url: rules/spaceshiftinc-rules.yml
- group: design
  href: https://artifacts.apis.io/spaceshiftinc/json-ld/spaceshiftinc-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/spaceshiftinc-context.jsonld
- group: design
  href: https://artifacts.apis.io/spaceshiftinc/vocabulary/spaceshiftinc-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/spaceshiftinc-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/spaceshiftinc/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/spaceshiftinc/data-model/spaceshiftinc-data-model.yml
  title: ''
  type: DataModel
  url: data-model/spaceshiftinc-data-model.yml
- group: build
  href: https://artifacts.apis.io/spaceshiftinc/cli/spaceshiftinc-cli.yml
  title: ''
  type: CLI
  url: cli/spaceshiftinc-cli.yml
- group: design
  href: https://artifacts.apis.io/spaceshiftinc/conventions/spaceshiftinc-conventions.yml
  title: ''
  type: Conventions
  url: conventions/spaceshiftinc-conventions.yml
- group: auth
  href: https://artifacts.apis.io/spaceshiftinc/authentication/spaceshiftinc-authentication.yml
  title: ''
  type: Authentication
  url: authentication/spaceshiftinc-authentication.yml
- group: design
  href: https://artifacts.apis.io/spaceshiftinc/lifecycle/spaceshiftinc-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/spaceshiftinc-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/spaceshiftinc/errors/spaceshiftinc-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/spaceshiftinc-problem-types.yml
- group: design
  href: https://artifacts.apis.io/spaceshiftinc/conformance/spaceshiftinc-conformance.yml
  title: ''
  type: Conformance
  url: conformance/spaceshiftinc-conformance.yml
- group: other
  href: https://artifacts.apis.io/spaceshiftinc/overlays/spaceshiftinc-spaceshiftinc-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/spaceshiftinc-spaceshiftinc-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/spaceshiftinc/llms/spaceshiftinc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/spaceshiftinc-llms.txt
- group: build
  href: https://artifacts.apis.io/spaceshiftinc/mcp/spaceshiftinc-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/spaceshiftinc-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/spaceshiftinc/well-known/spaceshiftinc-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/spaceshiftinc-well-known.yml
- group: other
  href: https://artifacts.apis.io/spaceshiftinc/hosts/spaceshiftinc-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/spaceshiftinc-hosts.yml
- group: build
  href: https://artifacts.apis.io/spaceshiftinc/integrations/spaceshiftinc-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/spaceshiftinc-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/spaceshiftinc/vendors/spaceshiftinc-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/spaceshiftinc-vendors.yml
- group: build
  href: https://artifacts.apis.io/spaceshiftinc/packages/spaceshiftinc-packages.yml
  title: ''
  type: SDKs
  url: packages/spaceshiftinc-packages.yml
- group: build
  href: https://artifacts.apis.io/spaceshiftinc/packages/spaceshiftinc-packages.yml
  title: ''
  type: Packages
  url: packages/spaceshiftinc-packages.yml
- group: auth
  href: https://artifacts.apis.io/spaceshiftinc/security/spaceshiftinc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spaceshiftinc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.spcsft.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.spcsft.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.spcsft.com/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.spcsft.com/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.spcsft.com/pricing/plans
- group: start
  title: ''
  type: DeveloperPortal
  url: https://console.spcsft.com/
- group: start
  title: ''
  type: Login
  url: https://console.spcsft.com/login
- group: start
  title: ''
  type: SignUp
  url: https://console.spcsft.com/register
- group: company
  title: ''
  type: Newsroom
  url: https://www.spcsft.com/news/
- group: company
  title: ''
  type: About
  url: https://www.spcsft.com/company/
- group: company
  title: ''
  type: Careers
  url: https://www.spcsft.com/recruit/
- group: operate
  title: ''
  type: Contact
  url: https://share.hsforms.com/1-fFRnQR2QwW3c-zOTCAanQ5m0z8
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.spcsft.com/privacypolicy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.spcsft.com/website-terms/
- group: agent
  title: ''
  type: LLMsTxt
  url: https://docs.spcsft.com/llms.txt
- group: other
  title: ''
  type: Product
  url: https://sateais.com/
created: '2026-12-22'
description: Space Shift Inc. (株式会社スペースシフト, styled SPACE SHIFT) is a Tokyo-based company founded in 2009 that develops AI technology for analyzing Earth observation satellite data, including SAR and optical imagery, to detect changes on Earth unseen by humans. Its capabilities include InSAR, object detection and change detection, applied to sea/water, industry, city, farm and land use cases. Through its SateAIs product it offers a REST API at api.spcsft.com, with Python and JavaScript SDKs, that turns satellite imagery into GeoJSON detections such as ships, oil slicks and new or disappeared buildings.
image: https://www.spcsft.com/cms/wp-content/themes/spaceshift/ogp.jpg
json_schemas:
- name: GetApiV1JobsResponse
  property_count: 1
  slug: spaceshiftinc-get-api-v1-jobs-response
- name: GetApiV1Jobs351E635D7C254Ae8A2A560C01A6F434CResultGeojsonRes
  property_count: 3
  slug: spaceshiftinc-get-api-v1-jobs351-e635-d7-c254-ae8-a2-a560-c01-a6-f434-cresult-geojson-res
- name: PostApiV1AnalyzeNewbuildingPreviewResponse
  property_count: 5
  slug: spaceshiftinc-post-api-v1-analyze-newbuilding-preview-response
- name: PostApiV1AnalyzeOilslickResponse
  property_count: 2
  slug: spaceshiftinc-post-api-v1-analyze-oilslick-response
- name: PostApiV1AnalyzeShipResponse
  property_count: 6
  slug: spaceshiftinc-post-api-v1-analyze-ship-response
- name: PostApiV1AnalyzeTimeseriesRequest
  property_count: 5
  slug: spaceshiftinc-post-api-v1-analyze-timeseries-request
jsonld:
- class_count: 11
  name: Spaceshiftinc Context
  property_count: 21
  slug: spaceshiftinc-context
layout: provider
mcp_servers:
- description: ''
  name: Space Shift MCP Server
  slug: mcp
modified: '2026-12-24'
name: Space Shift
nav: Providers
network: true
overview: 'Space Shift is listed with 1 API on the [APIs.io](https://apis.io/) network: SateAIs API. Tagged areas include Company, Satellite Data, Earth Observation, SAR, and Geospatial.


  The Space Shift catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Space Shift''s developer surface includes CLI, authentication, documentation, API reference, getting-started guide, pricing, signup flow, and 32 more developer resources.'
plans:
- name: Space Shift Plans Pricing
  plan_count: 1
  slug: spaceshiftinc-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 2
  name: Space Shift Rate Limits
  slug: spaceshiftinc-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Space Shift API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: spaceshiftinc-rules
score:
  band: developing
  composite: 44.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 44.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.37
  coverage:
    artifact_dirs: 26
    catalog_earned: 78.8
    catalog_earned_first_party: 16.0
    catalog_gap: 36.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 66.9
    discoverability: 76.7
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Space Shift Authentication
  slug: spaceshiftinc-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Space Shift Domain Security
  slug: spaceshiftinc-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: spaceshiftinc-detect-and-retrieve
  slug: spaceshiftinc-detect-and-retrieve
  url: https://artifacts.apis.io/spaceshiftinc/skills/spaceshiftinc-detect-and-retrieve.md
- name: spaceshiftinc-review-jobs
  slug: spaceshiftinc-review-jobs
  url: https://artifacts.apis.io/spaceshiftinc/skills/spaceshiftinc-review-jobs.md
slug: spaceshiftinc
tags:
- Company
- Satellite Data
- Earth Observation
- SAR
- Geospatial
- Artificial Intelligence
- Change Detection
- Remote Sensing
website: https://www.spcsft.com/
---
