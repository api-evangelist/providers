---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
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
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: true
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Dagster Agentic Access
  operation_count: 3
  slug: dagster-agentic-access
  summary_line: 3 operations · 3 acting
api_count: 1
apis:
- description: The Dagster GraphQL API allows clients to interact with Dagster programmatically. It can be used to query information about Dagster runs, retrieve metadata about repositories, jobs, and ops, and launc
  name: Dagster GraphQL API
  slug: graphql-api
- baseURL: http://localhost:3000
  baseurl_source: spec
  description: Report asset check evaluations.
  name: Dagster Checks API
  phrasing_intents:
  - id: reportAssetCheck
    intent: Report an asset check evaluation
    question: Did my external job pass its asset check?
  phrasing_ops: 1
  slug: dagster-checks-api
- baseURL: http://localhost:3000
  baseurl_source: spec
  description: Report asset materialization events.
  name: Dagster Materializations API
  phrasing_intents:
  - id: reportAssetMaterialization
    intent: Report an external asset was materialized
    question: How do I tell Dagster an external asset was materialized?
  phrasing_ops: 1
  slug: dagster-materializations-api
- baseURL: http://localhost:3000
  baseurl_source: spec
  description: Report asset observation events.
  name: Dagster Observations API
  phrasing_intents:
  - id: reportAssetObservation
    intent: Record an external asset observation
    question: How do I tell Dagster an external asset was updated?
  phrasing_ops: 1
  slug: dagster-observations-api
arazzos:
- description: Observe, materialize, and check an external asset in a single correlated event pipeline.
  name: Dagster External Asset Event Pipeline
  slug: dagster-external-asset-event-pipeline-workflow
- description: Report an external asset materialization, then record an asset check evaluation against the same asset.
  name: Dagster Materialize and Check External Asset
  slug: dagster-materialize-and-check-asset-workflow
- description: Report an observation for an external asset, then report its materialization.
  name: Dagster Observe and Materialize External Asset
  slug: dagster-observe-then-materialize-asset-workflow
artifact_total: 26
collections:
- collection_type: postman
  name: Dagster External Assets REST API
  slug: postman-dagster-external-assets-rest-api
- collection_type: open
  name: Dagster External Assets REST Checks API
  slug: open-dagster-checks-api
- collection_type: open
  name: Dagster External Assets REST API
  slug: open-dagster-external-assets-rest-api
- collection_type: open
  name: Dagster External Assets REST Checks Materializations API
  slug: open-dagster-materializations-api
- collection_type: open
  name: Dagster External Assets REST Checks Observations API
  slug: open-dagster-observations-api
common:
- group: commercial
  href: https://artifacts.apis.io/dagster/plans/dagster-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dagster-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/dagster/rate-limits/dagster-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dagster-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/dagster/finops/dagster-finops.yml
  title: ''
  type: FinOps
  url: finops/dagster-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.dagster.io/
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/dagster-io/dagster/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/dagster-io/dagster/releases
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/dagster-io/dagster/blob/master/.github/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/dagster-io/dagster/blob/master/.github/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/dagster-io/dagster/blob/master/LICENSE
- group: agent
  href: https://artifacts.apis.io/dagster/agentic-access/dagster-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dagster-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/dagster/security/dagster-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dagster-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/dagster/authentication/dagster-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dagster-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/dagster/overview
- group: design
  href: https://artifacts.apis.io/dagster/arazzo/dagster-external-asset-event-pipeline-workflow.yml
  title: Dagster External Asset Event Pipeline
  type: Arazzo
  url: arazzo/dagster-external-asset-event-pipeline-workflow.yml
- group: design
  href: https://artifacts.apis.io/dagster/arazzo/dagster-materialize-and-check-asset-workflow.yml
  title: Dagster Materialize and Check External Asset
  type: Arazzo
  url: arazzo/dagster-materialize-and-check-asset-workflow.yml
- group: design
  href: https://artifacts.apis.io/dagster/arazzo/dagster-observe-then-materialize-asset-workflow.yml
  title: Dagster Observe and Materialize External Asset
  type: Arazzo
  url: arazzo/dagster-observe-then-materialize-asset-workflow.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/dagsterlabs
- group: start
  title: ''
  type: Portal
  url: https://dagster.cloud/
- group: start
  title: ''
  type: Signup
  url: https://dagster.cloud/signup
- group: docs
  title: ''
  type: Documentation
  url: https://docs.dagster.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.dagster.io/api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.dagster.io/getting-started/quickstart
- group: company
  title: ''
  type: Blog
  url: https://dagster.io/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.dagster.io/about/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://dagster.io/pricing
- group: operate
  title: ''
  type: Support
  url: https://dagster.io/support
- group: operate
  title: ''
  type: Community
  url: https://dagster.io/community
- group: operate
  title: ''
  type: Slack
  url: https://dagster.io/slack
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/dagster-io
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/dagster-io/dagster
- group: build
  title: ''
  type: Integrations
  url: https://docs.dagster.io/integrations/libraries
- group: build
  title: ''
  type: Python SDK
  url: https://pypi.org/project/dagster/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dagster.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dagster.io/terms
- group: auth
  title: ''
  type: Security
  url: https://dagster.io/security
- group: company
  title: ''
  type: About
  url: https://dagster.io/company/about-us
- group: operate
  title: ''
  type: Contact
  url: https://dagster.io/contact
- group: design
  href: https://artifacts.apis.io/dagster/json-ld/dagster-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/dagster-context.jsonld
- group: design
  href: https://artifacts.apis.io/dagster/vocabulary/dagster-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/dagster-vocabulary.yml
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.dagster.io/llms.txt
- group: commercial
  href: https://artifacts.apis.io/dagster/terms/dagster-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/dagster-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/dagster/privacy/dagster-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dagster-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/dagster/eligibility/dagster-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/dagster-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/dagster/data-license/dagster-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/dagster-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/dagster-io/skills
created: '2026-03-03'
description: Dagster is a data orchestration platform centered on software-defined assets with strong observability and testing support. It exposes a GraphQL API for programmatic interaction with Dagster instances and a REST API for reporting external asset materializations, checks, and observations from outside pipelines.
finops:
- has_sources: true
  method: derived
  name: Dagster Finops
  primary_unit: subscription
  service_category: ''
  slug: dagster-finops
  template: false
graphqls:
- description: The Dagster GraphQL API allows clients to interact with Dagster programmatically. It can be used to query information about Dagster runs, retrieve metadata about repositories, jobs, and ops, and launc
  name: Dagster GraphQL API
  slug: dagster-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/dagster.png
json_schemas:
- name: AssetCheck
  property_count: 5
  slug: asset-check
- name: AssetMaterialization
  property_count: 5
  slug: asset-materialization
- name: AssetObservation
  property_count: 5
  slug: asset-observation
jsonld:
- class_count: 3
  name: Dagster Context
  property_count: 8
  slug: dagster-context
layout: provider
modified: '2026-05-19'
name: Dagster
nav: Providers
network: true
overview: 'Dagster publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Checks API, Materializations API, Observations API, and 1 more. Tagged areas include Data Engineering, Data Orchestration, Data Pipeline, ETL, and Workflows.


  The Dagster catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Dagster''s developer surface includes authentication, developer portal, signup flow, documentation, API reference, getting-started guide, engineering blog, and 38 more developer resources.'
plans:
- name: Dagster Plans Pricing
  plan_count: 3
  slug: dagster-plans-pricing
- name: Dagster Price Estimates
  plan_count: 0
  slug: dagster-price-estimates
random_paper: 26
rate_limits:
- limit_count: 5
  name: Dagster Rate Limits
  slug: dagster-rate-limits
rules:
- authorship: unmarked
  effective_rule_count: 46
  extends:
  - spectral:oas
  name: Dagster — external assets rest api rules
  rule_count: 5
  severity_counts:
    error: 2
    hint: 0
    info: 0
    warn: 3
  slug: dagster-external-assets-rest-api-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Dagster — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: dagster-jsonschema-spectral-rules
score:
  band: strong
  composite: 62.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    - against: base
      contribution: 1.22
      facet: open_source
      score: 72.2
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.22
  coverage:
    artifact_dirs: 32
    catalog_earned: 69.4
    catalog_earned_first_party: 12.0
    catalog_gap: 45.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.3
  facets:
    access_clarity: 80.9
    contract_governance: 27.3
    contract_quality: 61.7
    developer_ergonomics: 70.2
    discoverability: 64.3
    operational_transparency: 35.7
  open_source:
    applies: true
    score: 72.2
  previous_composite: 61.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/dagster/dagster-2026-06-20T175440.png
security:
- kind: authentication
  name: Dagster Authentication
  slug: dagster-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Dagster Domain Security
  slug: dagster-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: dagster
tags:
- Data Engineering
- Data Orchestration
- Data Pipeline
- ETL
- Workflows
- Assets
- GraphQL
website: https://www.dagster.io/
---
