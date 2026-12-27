---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.0
  scored_at: '2026-12-26'
api_count: 4
apis:
- baseURL: https://api.bonsai.io
  baseurl_source: declared
  description: The Clusters API from Bonsai — 2 operation(s) for clusters.
  name: Bonsai Clusters API
  phrasing_intents:
  - id: listClusters
    intent: List clusters on the account
    question: Which Bonsai clusters does my account have?
  - id: createCluster
    intent: Create a new cluster
    question: How do I spin up a new Bonsai cluster?
  - id: getCluster
    intent: View a single cluster
    question: What plan and status is a particular cluster on?
  - id: updateCluster
    intent: Rename or change a cluster's plan
    question: Can I rename a cluster without changing its URL?
  - id: deleteCluster
    intent: Destroy a cluster
    question: How do I delete a cluster?
  phrasing_ops: 5
  slug: bonsai-io-clusters-api
- baseURL: https://api.bonsai.io
  baseurl_source: declared
  description: The Plans API from Bonsai — 2 operation(s) for plans.
  name: Bonsai Plans API
  phrasing_intents:
  - id: listPlans
    intent: List Bonsai plans
    question: Which Bonsai plans are available?
  - id: getPlan
    intent: View a Bonsai plan
    question: What does a specific Bonsai plan include?
  phrasing_ops: 2
  slug: bonsai-io-plans-api
- baseURL: https://api.bonsai.io
  baseurl_source: declared
  description: The Releases API from Bonsai — 2 operation(s) for releases.
  name: Bonsai Releases API
  phrasing_intents:
  - id: listReleases
    intent: List available Bonsai releases
    question: Which Bonsai releases are available to install?
  - id: getRelease
    intent: View one Bonsai release
    question: What does a specific Bonsai release include?
  phrasing_ops: 2
  slug: bonsai-io-releases-api
- baseURL: https://api.bonsai.io
  baseurl_source: declared
  description: The Spaces API from Bonsai — 2 operation(s) for spaces.
  name: Bonsai Spaces API
  phrasing_intents:
  - id: listSpaces
    intent: List available spaces
    question: Which spaces are available to me?
  - id: getSpace
    intent: View a single space
    question: Can I look up one space by its path?
  phrasing_ops: 2
  slug: bonsai-io-spaces-api
artifact_total: 18
common:
- group: operate
  href: https://artifacts.apis.io/bonsai-io/rate-limits/bonsai-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bonsai-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/bonsai-io/plans/bonsai-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bonsai-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/bonsai-io/rules/bonsai-io-rules.yml
  title: ''
  type: Spectral
  url: rules/bonsai-io-rules.yml
- group: design
  href: https://artifacts.apis.io/bonsai-io/json-ld/bonsai-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/bonsai-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/bonsai-io/vocabulary/bonsai-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/bonsai-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/bonsai-io/data-model/bonsai-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bonsai-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/bonsai-io/conventions/bonsai-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bonsai-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/bonsai-io/authentication/bonsai-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bonsai-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/bonsai-io/scopes/bonsai-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/bonsai-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/bonsai-io/lifecycle/bonsai-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/bonsai-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/bonsai-io/errors/bonsai-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bonsai-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/bonsai-io/conformance/bonsai-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bonsai-io-conformance.yml
- group: auth
  href: https://artifacts.apis.io/bonsai-io/well-known/bonsai-io-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bonsai-io-status-security.txt
- group: agent
  href: https://artifacts.apis.io/bonsai-io/well-known/bonsai-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bonsai-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/bonsai-io/hosts/bonsai-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bonsai-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/bonsai-io/vendors/bonsai-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bonsai-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/bonsai-io/packages/bonsai-io-packages.yml
  title: ''
  type: SDKs
  url: packages/bonsai-io-packages.yml
- group: build
  href: https://artifacts.apis.io/bonsai-io/packages/bonsai-io-packages.yml
  title: ''
  type: Packages
  url: packages/bonsai-io-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.bonsai.io/
- group: auth
  title: ''
  type: Security
  url: https://bonsai.io/security
- group: auth
  href: https://artifacts.apis.io/bonsai-io/security/bonsai-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bonsai-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bonsai.io
- group: docs
  title: ''
  type: Documentation
  url: https://bonsai.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://bonsai.io/docs/api/reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://bonsai.io/docs/get-started/
- group: company
  title: ''
  type: Blog
  url: https://bonsai.io/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/omc
- group: start
  title: ''
  type: Login
  url: https://app.bonsai.io/login
- group: start
  title: ''
  type: SignUp
  url: https://app.bonsai.io/signup
- group: commercial
  title: ''
  type: Pricing
  url: https://bonsai.io/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bonsai.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bonsai.io/terms
- group: operate
  title: ''
  type: Support
  url: https://bonsai.io/support
- group: commercial
  href: https://artifacts.apis.io/bonsai-io/terms/bonsai-io-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bonsai-io-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bonsai-io/privacy/bonsai-io-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bonsai-io-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bonsai-io/eligibility/bonsai-io-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bonsai-io-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bonsai-io/ai-preferences/bonsai-io-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bonsai-io-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bonsai-io/data-license/bonsai-io-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bonsai-io-data-license.yml
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 403
    url: https://status.bonsai.io/mcp
  - status: 200
    url: https://bonsai.io
  reason: partner-login
  state: gated
created: '2026-10-13'
description: Bonsai, made by One More Cloud, is a fully managed hosted Elasticsearch and OpenSearch search service (managed or bring-your-own-cloud on AWS and Google Cloud), with vector search, a Heroku add-on and a Terraform provider. Its Bonsai Cloud REST API at https://api.bonsai.io (alpha) manages clusters and lists plans, releases (search engine versions) and spaces (regions), authenticated with Basic or Bearer API tokens.
finops:
- has_sources: true
  method: derived
  name: Bonsai Finops
  primary_unit: subscription
  service_category: ''
  slug: bonsai-io-finops
  template: false
image: https://cdn.prod.website-files.com/63c81e4decde60c281417feb/6807c033856de7919fd4ad83_opengraph-home.jpg
json_schemas:
- name: Cluster
  property_count: 9
  slug: bonsai-io-cluster
- name: Pagination
  property_count: 3
  slug: bonsai-io-pagination
- name: Plan
  property_count: 8
  slug: bonsai-io-plan
- name: Release
  property_count: 4
  slug: bonsai-io-release
- name: Space
  property_count: 3
  slug: bonsai-io-space
jsonld:
- class_count: 6
  name: Bonsai Io Context
  property_count: 24
  slug: bonsai-io-context
layout: provider
modified: '2026-10-14'
name: Bonsai
nav: Providers
network: true
overview: 'Bonsai is listed with 4 APIs on the [APIs.io](https://apis.io/) network, including Clusters API, Plans API, Releases API, and 1 more. Tagged areas include Company, Search, Elasticsearch, OpenSearch, and Managed Service.


  The Bonsai catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Bonsai''s developer surface includes authentication, documentation, API reference, getting-started guide, engineering blog, signup flow, pricing, and 31 more developer resources.'
plans:
- name: Bonsai Plans Pricing
  plan_count: 12
  slug: bonsai-io-plans-pricing
- name: Bonsai Price Estimates
  plan_count: 0
  slug: bonsai-io-price-estimates
random_paper: 17
rate_limits:
- limit_count: 2
  name: Bonsai Rate Limits
  slug: bonsai-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 58
  extends:
  - spectral:oas
  name: Bonsai API Rules
  rule_count: 17
  severity_counts:
    error: 15
    hint: 0
    info: 1
    warn: 1
  slug: bonsai-io-rules
scopes:
- name: Bonsai Scopes
  scope_count: 3
  slug: bonsai-io-scopes
  summary_line: 3 scopes
score:
  band: strong
  composite: 55.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.09
      facet: regulatory
      mean: 15.1
      score: 35.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.32
  coverage:
    artifact_dirs: 36
    catalog_earned: 88.8
    catalog_earned_first_party: 20.0
    catalog_gap: 26.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 22.0
    contract_quality: 34.4
    developer_ergonomics: 53.5
    discoverability: 82.1
    operational_transparency: 47.6
  previous_composite: 55.3
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 5
      marker_coverage: 100.0
      total: 5
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/bonsai-io/bonsai-io-2026-11-03T122214.png
security:
- kind: authentication
  name: Bonsai Authentication
  slug: bonsai-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Bonsai Domain Security
  slug: bonsai-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bonsai-io
tags:
- Company
- Search
- Elasticsearch
- OpenSearch
- Managed Service
- Vector Search
- Cloud Infrastructure
website: https://bonsai.io
---
