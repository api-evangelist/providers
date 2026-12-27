---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 22.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Smartlook Agentic Access
  operation_count: 24
  slug: smartlook-agentic-access
  summary_line: 24 operations · 8 acting
api_count: 1
apis:
- baseURL: https://api.eu.smartlook.cloud
  baseurl_source: declared
  description: Manage and query analytics events
  name: Smartlook Events API
  slug: smartlook-events-api
- baseURL: https://api.eu.smartlook.cloud
  baseurl_source: declared
  description: Manage and query funnel analysis data
  name: Smartlook Funnels API
  slug: smartlook-funnels-api
- baseURL: https://api.eu.smartlook.cloud
  baseurl_source: declared
  description: Upload mapping files for crash reports
  name: Smartlook Mapping Files API
  slug: smartlook-mappingfiles-api
- baseURL: https://api.eu.smartlook.cloud
  baseurl_source: declared
  description: Search and retrieve session recordings
  name: Smartlook Sessions API
  slug: smartlook-sessions-api
- baseURL: https://api.eu.smartlook.cloud
  baseurl_source: declared
  description: API stats and project information
  name: Smartlook System API
  slug: smartlook-system-api
- baseURL: https://api.eu.smartlook.cloud
  baseurl_source: declared
  description: Manage and query visitor data
  name: Smartlook Visitors API
  slug: smartlook-visitors-api
- baseURL: https://api.eu.smartlook.cloud
  baseurl_source: declared
  description: Create and manage webhooks
  name: Smartlook Webhooks API
  slug: smartlook-webhooks-api
artifact_total: 25
collections:
- collection_type: open
  name: Smartlook REST Events API
  slug: open-smartlook-events-api
- collection_type: open
  name: Smartlook REST Events Funnels API
  slug: open-smartlook-funnels-api
- collection_type: open
  name: Smartlook REST Events mappingFiles API
  slug: open-smartlook-mappingfiles-api
- collection_type: open
  name: Smartlook REST Events Sessions API
  slug: open-smartlook-sessions-api
- collection_type: open
  name: Smartlook REST Events System API
  slug: open-smartlook-system-api
- collection_type: open
  name: Smartlook REST Events Visitors API
  slug: open-smartlook-visitors-api
- collection_type: open
  name: Smartlook REST Events Webhooks API
  slug: open-smartlook-webhooks-api
common:
- group: design
  href: https://artifacts.apis.io/smartlook/rules/smartlook-rules.yml
  title: ''
  type: Spectral
  url: rules/smartlook-rules.yml
- group: design
  href: https://artifacts.apis.io/smartlook/json-ld/smartlook-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/smartlook-context.jsonld
- group: agent
  href: https://artifacts.apis.io/smartlook/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/smartlook/data-model/smartlook-data-model.yml
  title: ''
  type: DataModel
  url: data-model/smartlook-data-model.yml
- group: design
  href: https://artifacts.apis.io/smartlook/conformance/smartlook-conformance.yml
  title: ''
  type: Conformance
  url: conformance/smartlook-conformance.yml
- group: agent
  href: https://artifacts.apis.io/smartlook/llms/smartlook-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/smartlook-llms.txt
- group: agent
  href: https://artifacts.apis.io/smartlook/well-known/smartlook-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/smartlook-well-known.yml
- group: other
  href: https://artifacts.apis.io/smartlook/hosts/smartlook-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/smartlook-hosts.yml
- group: build
  href: https://artifacts.apis.io/smartlook/integrations/smartlook-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/smartlook-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/smartlook/vendors/smartlook-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/smartlook-vendors.yml
- group: build
  href: https://artifacts.apis.io/smartlook/packages/smartlook-packages.yml
  title: ''
  type: SDKs
  url: packages/smartlook-packages.yml
- group: build
  href: https://artifacts.apis.io/smartlook/packages/smartlook-packages.yml
  title: ''
  type: Packages
  url: packages/smartlook-packages.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://help.smartlook.com/docs/getting-started
- group: other
  href: https://artifacts.apis.io/smartlook/capabilities/smartlook-capability-edges.yml
  title: Smartlook Business Capability Map
  type: X-CapabilityMap
  url: capabilities/smartlook-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/smartlook/agentic-access/smartlook-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/smartlook-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/smartlook/security/smartlook-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/smartlook-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/smartlook/authentication/smartlook-authentication.yml
  title: ''
  type: Authentication
  url: authentication/smartlook-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.smartlook.com/
- group: docs
  title: ''
  type: Documentation
  url: https://help.smartlook.com/docs/rest-api
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/smartlook
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/smartlook
- group: company
  title: ''
  type: Blog
  url: https://www.smartlook.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.smartlook.com/pricing/
- group: operate
  title: ''
  type: StatusPage
  url: https://smartlook.statuspage.io/
- group: other
  title: ''
  type: X
  url: https://twitter.com/getsmartlook
- group: commercial
  href: https://artifacts.apis.io/smartlook/plans/smartlook-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/smartlook-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/smartlook/rate-limits/smartlook-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/smartlook-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/smartlook/finops/smartlook-finops.yml
  title: ''
  type: FinOps
  url: finops/smartlook-finops.yml
- group: design
  href: https://artifacts.apis.io/smartlook/vocabulary/smartlook-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/smartlook-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/smartlook/json-ld/smartlook-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/smartlook-context.jsonld
- group: company
  href: https://artifacts.apis.io/smartlook/blogs/blogs.json
  title: ''
  type: BlogPosts
  url: blogs/blogs.json
coverage:
  checked: '2026-12-23'
  detail: Provider documentation is publicly available but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL spec could be retrieved from any discovered host.
  evidence:
  - status: 404
    url: https://api.eu.smartlook.cloud/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-06-13'
description: Smartlook is a product analytics and session recording platform that helps businesses understand how users interact with their web and mobile applications. The platform offers a REST API for programmatically accessing session replays, heatmaps, funnel analysis, event analytics, and visitor behavior insights. Developers can retrieve data across four primary resources—Visitors, Events, Funnels, and Sessions—using bearer token authentication against regional API endpoints. Smartlook supports multiple data regions and provides SDK integrations for web, iOS, Android, and cross-platform frameworks including Cordova and React Native.
finops:
- has_sources: false
  method: generated
  name: Smartlook Finops
  primary_unit: ''
  service_category: ''
  slug: smartlook-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/smartlook.png
json_schemas:
- name: AnyValue
  property_count: 0
  slug: smartlook-any-value
- name: Session
  property_count: 15
  slug: smartlook-session
jsonld:
- class_count: 14
  name: Smartlook Context
  property_count: 100
  slug: smartlook-context
layout: provider
modified: '2026-06-13'
name: Smartlook
nav: Providers
network: true
overview: 'Smartlook publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Events API, Funnels API, Mapping Files API, and 4 more. Tagged areas include Product Analytics, Session Recording, Heatmaps, Funnels, and User Behavior.


  The Smartlook catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Smartlook''s developer surface includes getting-started guide, authentication, documentation, engineering blog, pricing, and 26 more developer resources.'
plans:
- name: Smartlook Plans Pricing
  plan_count: 4
  slug: smartlook-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 3
  name: Smartlook Rate Limits
  slug: smartlook-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Smartlook API Rules
  rule_count: 54
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 2
  slug: smartlook-rules
score:
  band: developing
  composite: 42.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.24
      facet: regulatory
      mean: 15.1
      score: 13.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.48
  coverage:
    artifact_dirs: 31
    catalog_earned: 72.0
    catalog_earned_first_party: 0.0
    catalog_gap: 43.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 10.7
  facets:
    access_clarity: 6.4
    contract_governance: 45.5
    contract_quality: 66.5
    developer_ergonomics: 41.3
    discoverability: 83.9
    operational_transparency: 26.2
  previous_composite: 31.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/smartlook/smartlook-2026-06-20T194043.png
security:
- kind: authentication
  name: Smartlook Authentication
  slug: smartlook-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Smartlook Domain Security
  slug: smartlook-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: smartlook-search-visitor-info
  slug: smartlook-search-visitor-info
  url: https://artifacts.apis.io/smartlook/skills/smartlook-search-visitor-info.md
slug: smartlook
tags:
- Product Analytics
- Session Recording
- Heatmaps
- Funnels
- User Behavior
- Event Tracking
- Visitor Analytics
- Digital Experience
website: https://www.smartlook.com/
---
