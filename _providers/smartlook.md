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
    agent_skills: false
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
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.1
  scored_at: '2026-12-20'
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
artifact_total: 22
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
- group: other
  href: https://artifacts.apis.io/smartlook/capabilities/smartlook-capability-edges.yml
  title: Smartlook Business Capability Map
  type: CapabilityMap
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


  Smartlook''s developer surface includes authentication, documentation, engineering blog, pricing, and 14 more developer resources.'
plans:
- name: Smartlook Plans Pricing
  plan_count: 4
  slug: smartlook-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 0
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
  band: thin
  composite: 31.8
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
    base: 32.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.84
  coverage:
    artifact_dirs: 19
    catalog_earned: 60.0
    catalog_earned_first_party: 0.0
    catalog_gap: 55.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.4
  facets:
    access_clarity: 6.4
    contract_governance: 27.3
    contract_quality: 59.9
    developer_ergonomics: 20.9
    discoverability: 66.1
    operational_transparency: 19.0
  previous_composite: 31.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.5
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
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
