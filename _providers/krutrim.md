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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Krutrim Cloud provides AI‑first cloud services; documentation is hosted at docs.cloud.olakrutrim.com
  name: Krutrim Cloud API
  slug: krutrim-cloud-api
- baseURL: https://cloud.olakrutrim.com
  baseurl_source: declared
  description: Krutrim Cloud API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-05); not the provider's own document.
  name: Krutrim Cloud API
  slug: krutrim-api
artifact_total: 13
common:
- group: commercial
  href: https://artifacts.apis.io/krutrim/plans/krutrim-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/krutrim-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/krutrim/rules/krutrim-rules.yml
  title: ''
  type: Spectral
  url: rules/krutrim-rules.yml
- group: design
  href: https://artifacts.apis.io/krutrim/json-ld/krutrim-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/krutrim-context.jsonld
- group: design
  href: https://artifacts.apis.io/krutrim/vocabulary/krutrim-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/krutrim-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/krutrim/data-model/krutrim-data-model.yml
  title: ''
  type: DataModel
  url: data-model/krutrim-data-model.yml
- group: build
  href: https://artifacts.apis.io/krutrim/cli/krutrim-cli.yml
  title: ''
  type: CLI
  url: cli/krutrim-cli.yml
- group: auth
  href: https://artifacts.apis.io/krutrim/authentication/krutrim-authentication.yml
  title: ''
  type: Authentication
  url: authentication/krutrim-authentication.yml
- group: design
  href: https://artifacts.apis.io/krutrim/conformance/krutrim-conformance.yml
  title: ''
  type: Conformance
  url: conformance/krutrim-conformance.yml
- group: agent
  href: https://artifacts.apis.io/krutrim/llms/krutrim-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/krutrim-llms.txt
- group: agent
  href: https://artifacts.apis.io/krutrim/well-known/krutrim-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/krutrim-well-known.yml
- group: other
  href: https://artifacts.apis.io/krutrim/hosts/krutrim-hosts.yml
  title: ''
  type: Hosts
  url: hosts/krutrim-hosts.yml
- group: other
  href: https://artifacts.apis.io/krutrim/vendors/krutrim-vendors.yml
  title: ''
  type: Vendors
  url: vendors/krutrim-vendors.yml
- group: build
  href: https://artifacts.apis.io/krutrim/packages/krutrim-packages.yml
  title: ''
  type: SDKs
  url: packages/krutrim-packages.yml
- group: build
  href: https://artifacts.apis.io/krutrim/packages/krutrim-packages.yml
  title: ''
  type: Packages
  url: packages/krutrim-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.olakrutrim.com/terms-and-conditions
- group: operate
  title: ''
  type: Support
  url: https://www.olakrutrim.com/support
- group: start
  title: ''
  type: Sandbox
  url: https://cloud.olakrutrim.com/console/sandbox
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.olakrutrim.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.olakrutrim.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://blog.olakrutrim.com/
- group: start
  title: ''
  type: SignUp
  url: https://cloud.olakrutrim.com/signUp
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.cloud.olakrutrim.com/getting-started/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.cloud.olakrutrim.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.cloud.olakrutrim.com\
- group: auth
  href: https://artifacts.apis.io/krutrim/security/krutrim-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/krutrim-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.olakrutrim.com/
coverage:
  checked: '2026-12-05'
  detail: Documentation is public but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found despite probing common spec endpoints.
  evidence:
  - status: 404
    url: https://docs.cloud.olakrutrim.com/openapi.json
  - status: 0
    url: https://api.olakrutrim.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-05'
description: Krutrim Cloud is an India‑based AI‑first cloud platform offering scalable compute, storage, networking, and AI workloads. It provides sandboxed environments for developers, supports GPU‑accelerated instances, and emphasizes security with SOC 2, ISO certifications. The service targets enterprise and developer audiences, offering pay‑as‑you‑go pricing, extensive documentation, and integration with popular AI tools.
json_schemas:
- name: GetKosV1BucketsBucketidResponse
  property_count: 16
  slug: krutrim-get-kos-v1-buckets-bucketid-response
- name: PostInternalKosV1PolicyRequest
  property_count: 6
  slug: krutrim-post-internal-kos-v1-policy-request
- name: PostKosV1BucketsBucketidObjectsMetadataResponse
  property_count: 6
  slug: krutrim-post-kos-v1-buckets-bucketid-objects-metadata-response
- name: PostV1InferenceTasksRequest
  property_count: 6
  slug: krutrim-post-v1-inference-tasks-request
- name: PutKosV1BucketsBucketidLifecycleRulesRuleidRequest
  property_count: 8
  slug: krutrim-put-kos-v1-buckets-bucketid-lifecycle-rules-ruleid-request
- name: PutKosV1BucketsBucketidResponse
  property_count: 16
  slug: krutrim-put-kos-v1-buckets-bucketid-response
jsonld:
- class_count: 48
  name: Krutrim Context
  property_count: 73
  slug: krutrim-context
layout: provider
modified: '2026-12-05'
name: Krutrim Cloud
nav: Providers
network: true
overview: 'Krutrim Cloud is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cloud, Artificial Intelligence, Platform, and India.


  The Krutrim Cloud catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Krutrim Cloud''s developer surface includes CLI, authentication, support, sandbox, pricing, engineering blog, signup flow, and 19 more developer resources.'
plans:
- name: Krutrim Cloud Plans Pricing
  plan_count: 25
  slug: krutrim-plans-pricing
random_paper: 22
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Krutrim Cloud API Rules
  rule_count: 49
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 2
  slug: krutrim-rules
score:
  band: developing
  composite: 43.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 43.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.49
  coverage:
    artifact_dirs: 23
    catalog_earned: 67.8
    catalog_earned_first_party: 12.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 30.1
    developer_ergonomics: 72.1
    discoverability: 60.7
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 43.5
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
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/krutrim/krutrim-2026-12-08T223509.png
security:
- kind: authentication
  name: Krutrim Cloud Authentication
  slug: krutrim-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Krutrim Cloud Domain Security
  slug: krutrim-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: krutrim
tags:
- Company
- Cloud
- Artificial Intelligence
- Platform
- India
website: https://www.olakrutrim.com/
---
