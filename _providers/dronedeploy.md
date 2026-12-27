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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: platform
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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 47.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: DroneDeploy Agentic Access
  operation_count: 1
  slug: dronedeploy-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 8
apis:
- baseURL: https://www.dronedeploy.com/graphql
  baseurl_source: declared
  description: Query the projects and plans (MapPlan) in an organization through `viewer.organization.plans`/`projects` and the `node(id)` lookup - reading name, location and geometry (lat/lng), dateCreation, imageC
  name: DroneDeploy Projects and Plans API
  slug: dronedeploy-projects-and-plans-api
- baseURL: https://www.dronedeploy.com/graphql
  baseurl_source: declared
  description: Generate and retrieve map exports from a MapPlan. The confirmed `createExport(input CreateExportInput!)` mutation takes a planId plus parameters (layer required; projection, merge, contourInterval, fi
  name: DroneDeploy Maps and Exports API
  slug: dronedeploy-maps-and-exports-api
- baseURL: https://www.dronedeploy.com/graphql
  baseurl_source: declared
  description: 'Create, read, and update annotations and Issues (field markups tied to a plan''s map - points, lines, polygons, and their notes/attachments) through the schema''s Issue type and its Create/Update input '
  name: DroneDeploy Annotations and Issues API
  slug: dronedeploy-annotations-and-issues-api
- baseURL: https://www.dronedeploy.com/graphql
  baseurl_source: declared
  description: Manage the source imagery behind a map. `MapPlan.imageCount` is confirmed; image listing and upload/ingest mutations that add photos to a plan and trigger map processing are modeled from the schema. L
  name: DroneDeploy Uploads and Images API
  slug: dronedeploy-uploads-and-images-api
- baseURL: https://www.dronedeploy.com/graphql
  baseurl_source: declared
  description: Resolve the authenticated account and its organization. The confirmed `viewer` root returns the current user (e.g. username) and `viewer.organization` exposes the org and its plans/projects collection
  name: DroneDeploy Users and Organizations API
  slug: dronedeploy-users-and-organizations-api
- baseURL: https://www.dronedeploy.com/graphql
  baseurl_source: declared
  description: Retrieve analytic and reporting artifacts derived from a plan - volume/stockpile measurements, cut/fill, and generated report documents. Reports are surfaced as a specialized export/report layer on Ma
  name: DroneDeploy Reports API
  slug: dronedeploy-reports-api
- baseURL: https://www.dronedeploy.com/graphql
  baseurl_source: declared
  description: 'Register outbound webhooks so DroneDeploy notifies your endpoint when long-running work finishes. Confirmed on the export flow, where a `webhook.url` set inside CreateExportInput parameters is called '
  name: DroneDeploy Webhooks API
  slug: dronedeploy-webhooks-api
- baseURL: https://www.dronedeploy.com
  baseurl_source: declared
  description: DroneDeploy API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-08); not the provider's own document.
  name: DroneDeploy API
  slug: dronedeploy-api
artifact_total: 22
collections:
- collection_type: open
  name: DroneDeploy GraphQL API
  slug: open-dronedeploy
common:
- group: design
  href: https://artifacts.apis.io/dronedeploy/conventions/dronedeploy-conventions.yml
  title: ''
  type: Conventions
  url: conventions/dronedeploy-conventions.yml
- group: design
  href: https://artifacts.apis.io/dronedeploy/rules/dronedeploy-rules.yml
  title: ''
  type: Spectral
  url: rules/dronedeploy-rules.yml
- group: design
  href: https://artifacts.apis.io/dronedeploy/json-ld/dronedeploy-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/dronedeploy-context.jsonld
- group: design
  href: https://artifacts.apis.io/dronedeploy/vocabulary/dronedeploy-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/dronedeploy-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/dronedeploy/data-model/dronedeploy-data-model.yml
  title: ''
  type: DataModel
  url: data-model/dronedeploy-data-model.yml
- group: design
  href: https://artifacts.apis.io/dronedeploy/conformance/dronedeploy-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dronedeploy-conformance.yml
- group: agent
  href: https://artifacts.apis.io/dronedeploy/llms/dronedeploy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dronedeploy-llms.txt
- group: agent
  href: https://artifacts.apis.io/dronedeploy/mcp/dronedeploy-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/dronedeploy-mcp.yml
- group: agent
  href: https://artifacts.apis.io/dronedeploy/well-known/dronedeploy-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dronedeploy-well-known.yml
- group: other
  href: https://artifacts.apis.io/dronedeploy/hosts/dronedeploy-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dronedeploy-hosts.yml
- group: build
  href: https://artifacts.apis.io/dronedeploy/integrations/dronedeploy-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/dronedeploy-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/dronedeploy/vendors/dronedeploy-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dronedeploy-vendors.yml
- group: build
  href: https://artifacts.apis.io/dronedeploy/packages/dronedeploy-packages.yml
  title: ''
  type: SDKs
  url: packages/dronedeploy-packages.yml
- group: build
  href: https://artifacts.apis.io/dronedeploy/packages/dronedeploy-packages.yml
  title: ''
  type: Packages
  url: packages/dronedeploy-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://www.dronedeploy.com/product/security
- group: commercial
  title: ''
  type: Pricing
  url: https://www.dronedeploy.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.dronedeploy.com/news
- group: start
  title: ''
  type: GettingStarted
  url: https://www.dronedeploy.com/resources/videos/getting-started
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.dronedeploy.com/resources/collections/releases
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/dronedeploy/overview
- group: agent
  href: https://artifacts.apis.io/dronedeploy/agentic-access/dronedeploy-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dronedeploy-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/dronedeploy/authentication/dronedeploy-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dronedeploy-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://www.dronedeploy.com
- group: start
  title: ''
  type: Sandbox
  url: https://www.dronedeploy.com/graphiql/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.dronedeploy.com
- group: start
  title: ''
  type: Signup
  url: https://www.dronedeploy.com/get-started
- group: start
  title: ''
  type: Login
  url: https://www.dronedeploy.com/app2/auth/signin
- group: operate
  title: ''
  type: Support
  url: https://help.dronedeploy.com/hc/en-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.dronedeploy.com/legal/master-services-agreement
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.dronedeploy.com/legal/privacy
- group: company
  title: ''
  type: Blog
  url: https://www.dronedeploy.com/blog
- group: company
  title: ''
  type: Careers
  url: https://www.dronedeploy.com/about/careers
- group: company
  title: ''
  type: AboutUs
  url: https://www.dronedeploy.com/about
- group: other
  title: ''
  type: AppMarket
  url: https://www.dronedeploy.com/product/market
- group: other
  title: ''
  type: X
  url: https://twitter.com/dronedeploy
- group: start
  title: ''
  type: Trial
  url: https://www.dronedeploy.com/get-started
- group: auth
  href: https://artifacts.apis.io/dronedeploy/security/dronedeploy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dronedeploy-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/dronedeploy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/dronedeploy
- group: company
  title: ''
  type: Website
  url: https://www.dronedeploy.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer-docs.dronedeploy.com/api/introduction
- group: commercial
  href: https://artifacts.apis.io/dronedeploy/plans/dronedeploy-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dronedeploy-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/dronedeploy/rate-limits/dronedeploy-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dronedeploy-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/dronedeploy/finops/dronedeploy-finops.yml
  title: ''
  type: FinOps
  url: finops/dronedeploy-finops.yml
- group: commercial
  href: https://artifacts.apis.io/dronedeploy/terms/dronedeploy-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/dronedeploy-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/dronedeploy/privacy/dronedeploy-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dronedeploy-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/dronedeploy/eligibility/dronedeploy-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/dronedeploy-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/dronedeploy/data-license/dronedeploy-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/dronedeploy-data-license.yml
coverage:
  checked: '2026-12-08'
  detail: GraphQL endpoint https://api.dronedeploy.com/graphql returns 403 Forbidden without authentication, blocking schema retrieval.
  evidence:
  - status: 403
    url: https://api.dronedeploy.com/graphql
  reason: auth-required
  state: gated
created: '2026-07-04'
description: DroneDeploy provides a comprehensive drone mapping, reality capture, and aerial analytics platform serving industries such as construction, energy, agriculture, and inspection. Their developer platform offers a GraphQL API at https://www.dronedeploy.com/graphql, enabling Enterprise and Developer Partner accounts to query and mutate data including organizations, projects, map plans, exports, annotations, issues, images, and webhooks. The API follows a Relay‑style schema with cursor‑based pagination rooted at the `viewer` object, and is complemented by legacy REST endpoints for map processing, plan management, and export handling, though the GraphQL interface is the recommended integration point for most use cases.
finops:
- has_sources: true
  method: generated
  name: DroneDeploy Finops
  primary_unit: ''
  service_category: Geospatial and Reality Capture
  slug: dronedeploy-finops
  template: false
graphqls:
- description: DroneDeploy is a drone mapping, reality capture, and aerial analytics platform. Its
  name: DroneDeploy GraphQL API
  slug: dronedeploy-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/dronedeploy.png
json_schemas:
- name: PostGraphqlRequest
  property_count: 1
  slug: dronedeploy-post-graphql-request
- name: PostGraphqlResponse
  property_count: 1
  slug: dronedeploy-post-graphql-response
- name: PostLearnQueriesTheRequest
  property_count: 1
  slug: dronedeploy-post-learn-queries-the-request
jsonld:
- class_count: 3
  name: Dronedeploy Context
  property_count: 2
  slug: dronedeploy-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.dronedeploy.com over HTTP.
  name: DroneDeploy MCP Server
  slug: dronedeploy
modified: '2026-07-04'
name: DroneDeploy
nav: Providers
network: true
overview: 'DroneDeploy is listed with 8 APIs on the [APIs.io](https://apis.io/) network, including Projects and Plans API, Maps and Exports API, Annotations and Issues API, and 5 more. Tagged areas include Drone Mapping, Reality Capture, Aerial Analytics, Geospatial, and GraphQL.


  The DroneDeploy catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  DroneDeploy''s developer surface includes pricing, getting-started guide, changelog, authentication, developer portal, sandbox, signup flow, and 41 more developer resources.'
plans:
- name: DroneDeploy Plans Pricing
  plan_count: 3
  slug: dronedeploy-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 4
  name: DroneDeploy Rate Limits
  slug: dronedeploy-rate-limits
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: DroneDeploy API Rules
  rule_count: 35
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 1
  slug: dronedeploy-rules
score:
  band: developing
  composite: 51.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.88
      facet: regulatory
      mean: 15.1
      score: 27.6
      weight: 0.15
    base: 49.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.02
  coverage:
    artifact_dirs: 34
    catalog_earned: 65.8
    catalog_earned_first_party: 0.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 22.0
    contract_quality: 23.9
    developer_ergonomics: 74.0
    discoverability: 81.7
    operational_transparency: 50.0
  previous_composite: 51.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/dronedeploy/dronedeploy-2026-07-25T212423.png
security:
- kind: authentication
  name: DroneDeploy Authentication
  slug: dronedeploy-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: DroneDeploy Domain Security
  slug: dronedeploy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: dronedeploy
tags:
- Drone Mapping
- Reality Capture
- Aerial Analytics
- Geospatial
- GraphQL
- Photogrammetry
website: https://www.dronedeploy.com/
---
