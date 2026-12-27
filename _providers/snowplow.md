---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free trial · Self-serve signup
  onboarding: self-serve
  pricing: free-trial
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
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
    oss_agent_tooling: true
    oss_license_coverage: most
    pagination_ratio: false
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
  score: 24.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Snowplow Agentic Access
  operation_count: 13
  slug: snowplow-agentic-access
  summary_line: 13 operations · 5 acting
api_count: 1
apis:
- description: 'Snowplow provides tracker SDKs for all major platforms including JavaScript (web), iOS, Android, Python, Java, Go, Ruby, .NET, PHP, and Rust. Trackers generate self-describing events and send them to '
  name: Snowplow Tracker SDKs
  slug: snowplow-trackers
- baseURL: https://console.snowplowanalytics.com/api/msc/v1
  baseurl_source: spec
  description: Credentials API for obtaining JWT access tokens from API key credentials.
  name: Snowplow Authentication API
  phrasing_intents:
  - id: getAccessToken
    intent: Exchange API key for a JWT access token
    question: How do I get a JWT access token to call the Snowplow Console API?
  phrasing_ops: 1
  slug: snowplow-authentication-api
- baseURL: https://console.snowplowanalytics.com/api/msc/v1
  baseurl_source: spec
  description: Manage data products (tracking plans) which organize event specifications and define the behavioral data strategy for a product or feature.
  name: Snowplow Data Products API
  phrasing_intents:
  - id: listDataProducts
    intent: List tracking plans (data products)
    question: Which tracking plans exist in my organization?
  - id: createDataProduct
    intent: Create a tracking plan
    question: How do I create a new tracking plan for a domain?
  - id: getDataProduct
    intent: Get a tracking plan
    question: What event specifications belong to one tracking plan?
  - id: updateDataProduct
    intent: Update a tracking plan's status
    question: How do I publish or retire a tracking plan?
  - id: getDataProductHistory
    intent: Get a tracking plan's change log
    question: Who changed a tracking plan and when?
  phrasing_ops: 5
  slug: snowplow-data-products-api
- baseURL: https://console.snowplowanalytics.com/api/msc/v1
  baseurl_source: spec
  description: Manage JSON Schema data structures (event schemas) in Snowplow. Data structures define the shape of events tracked in your pipeline. Supports versioning, validation, and deployment to dev/prod registr
  name: Snowplow Data Structures API
  phrasing_intents:
  - id: listDataStructures
    intent: List JSON schemas in an organization
    question: Which JSON schemas are defined in my organization?
  - id: getDataStructure
    intent: Get a data structure by hash
    question: How do I look up a JSON schema by its hash?
  - id: getDataStructureVersion
    intent: Get one version of a data structure
    question: What does a specific version of a schema contain?
  - id: validateDataStructure
    intent: Validate a JSON schema
    question: How do I check a schema is valid before deploying it?
  - id: getDataStructureDeployments
    intent: View a data structure's deployment history
    question: Has a schema been deployed to DEV or PROD?
  - id: deployDataStructure
    intent: Deploy a schema to an environment
    question: How do I promote a schema to DEV or PROD?
  - id: updateDataStructureMeta
    intent: Update a data structure's metadata
    question: Can I change the description or owner of a schema?
  phrasing_ops: 7
  slug: snowplow-data-structures-api
artifact_total: 26
collections:
- collection_type: postman
  name: Snowplow Console Authentication API
  slug: postman-snowplow-authentication-api
- collection_type: postman
  name: Snowplow Console Authentication Data Products API
  slug: postman-snowplow-data-products-api
- collection_type: postman
  name: Snowplow Console Authentication Data Structures API
  slug: postman-snowplow-data-structures-api
- collection_type: open
  name: Snowplow Console Authentication API
  slug: open-snowplow-authentication-api
- collection_type: open
  name: Snowplow Console API
  slug: open-snowplow-console-api
- collection_type: open
  name: Snowplow Console Authentication Data Products API
  slug: open-snowplow-data-products-api
- collection_type: open
  name: Snowplow Console Authentication Data Structures API
  slug: open-snowplow-data-structures-api
common:
- group: commercial
  href: https://artifacts.apis.io/snowplow/plans/snowplow-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/snowplow-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/snowplow/rate-limits/snowplow-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/snowplow-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/snowplow/finops/snowplow-finops.yml
  title: ''
  type: FinOps
  url: finops/snowplow-finops.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/snowplow/overview
- group: agent
  href: https://artifacts.apis.io/snowplow/agentic-access/snowplow-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/snowplow-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/snowplow/security/snowplow-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/snowplow-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/snowplow/security/snowplow-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/snowplow-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/snowplow/authentication/snowplow-authentication.yml
  title: ''
  type: Authentication
  url: authentication/snowplow-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/snowplow
- group: company
  title: ''
  type: Website
  url: https://snowplow.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.snowplow.io
- group: company
  title: ''
  type: Blog
  url: https://snowplow.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://snowplow.io/pricing
- group: build
  title: ''
  type: GitHub
  url: https://github.com/snowplow
- group: start
  title: ''
  type: Login
  url: https://console.snowplowanalytics.com
- group: start
  title: ''
  type: Signup
  url: https://snowplow.io/get-started
- group: operate
  title: ''
  type: Support
  url: https://snowplow.io/support
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.snowplow.io/docs/getting-started-on-snowplow-open-source
- group: operate
  title: ''
  type: Community
  url: https://discourse.snowplow.io
- group: other
  title: ''
  type: DataStructuresAPI
  url: https://docs.snowplow.io/docs/data-product-studio/data-structures/manage/api/
- group: commercial
  title: ''
  type: TrackingPlansAPI
  url: https://docs.snowplow.io/docs/data-product-studio/data-products/api/
- group: other
  title: ''
  type: CredentialsAPI
  url: https://docs.snowplow.io/docs/account-management/
- group: build
  title: ''
  type: Integrations
  url: https://snowplow.io/partners
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.snowplow.io/llms.txt
- group: other
  href: https://artifacts.apis.io/snowplow/compliance/snowplow-compliance.yml
  title: ''
  type: Attestations
  url: compliance/snowplow-compliance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/snowplow/skills
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://snowplow.io/.well-known/agent-skills/index.json
created: '2026-03-26'
description: Snowplow is a behavioral data platform that enables organizations to collect, process, and model granular event-level data from web, mobile, and server-side sources, providing a data pipeline for analytics and AI use cases. The platform uses a schema-first approach with self-describing JSON events validated against the Iglu schema registry. The Snowplow Console API provides programmatic governance of data structures (schemas), data products (tracking plans), and event specifications.
examples:
- key_count: 4
  name: Snowplow Deploy Data Structure Example
  slug: snowplow-deploy-data-structure-example
- key_count: 4
  name: Snowplow List Data Structures Example
  slug: snowplow-list-data-structures-example
finops:
- has_sources: true
  method: derived
  name: Snowplow Finops
  primary_unit: ''
  service_category: ''
  slug: snowplow-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/snowplow.png
json_schemas:
- name: Snowplow Data Structure
  property_count: 9
  slug: snowplow-data-structure
- name: Snowplow Event
  property_count: 30
  slug: snowplow-event
json_structures:
- name: Snowplow Pipeline Structure
  property_count: 0
  slug: snowplow-pipeline-structure
jsonld:
- class_count: 6
  name: Snowplow Context
  property_count: 30
  slug: snowplow-context
layout: provider
modified: '2026-05-19'
name: Snowplow
nav: Providers
network: true
overview: 'Snowplow publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Authentication API, Data Products API, Data Structures API, and 1 more. Tagged areas include Analytics Platform, Behavioral Data, Data Collection, Data Engineering, and Data Pipeline.


  The Snowplow catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Snowplow''s developer surface includes authentication, documentation, engineering blog, pricing, GitHub presence, signup flow, support, and 20 more developer resources.'
plans:
- name: Snowplow Plans Pricing
  plan_count: 3
  slug: snowplow-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 5
  name: Snowplow Rate Limits
  slug: snowplow-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Snowplow — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: snowplow-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: Snowplow API Rules
  rule_count: 8
  severity_counts:
    error: 2
    hint: 0
    info: 2
    warn: 4
  slug: snowplow-rules
score:
  band: developing
  composite: 46.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.63
      facet: regulatory
      mean: 15.1
      score: 19.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.69
  coverage:
    artifact_dirs: 29
    catalog_earned: 62.5
    catalog_earned_first_party: 12.0
    catalog_gap: 52.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 13.6
    contract_quality: 66.8
    developer_ergonomics: 47.0
    discoverability: 64.3
    operational_transparency: 11.9
  previous_composite: 46.7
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
    score: 19.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/snowplow/snowplow-2026-06-20T194113.png
security:
- kind: authentication
  name: Snowplow Authentication
  slug: snowplow-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Snowplow Domain Security
  slug: snowplow-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Snowplow Trust Center
  slug: snowplow-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, GDPR
slug: snowplow
tags:
- Analytics Platform
- Behavioral Data
- Data Collection
- Data Engineering
- Data Pipeline
- Event Tracking
- Open Source
website: https://snowplow.io
---
