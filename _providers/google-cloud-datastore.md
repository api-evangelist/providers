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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Google Cloud Datastore Agentic Access
  operation_count: 9
  slug: google-cloud-datastore-agentic-access
  summary_line: 9 operations · 7 acting
api_count: 3
apis:
- description: Stable REST API for Google Cloud Datastore / Firestore in Datastore mode. Provides entity lookup, commit, rollback, allocateIds, reserveIds, runQuery, and runAggregationQuery operations against a Goog
  name: Cloud Datastore API v1
  slug: rest-api-v1
- description: Beta REST API for Cloud Datastore exposing the same surface as v1 with newer features. Discovery document available for tooling and code generation.
  name: Cloud Datastore API v1beta3
  slug: rest-api-v1beta3
- baseURL: https://datastore.googleapis.com
  baseurl_source: declared
  description: The Projects API from Google Cloud Datastore — 9 operation(s) for projects.
  name: Google Cloud Datastore Projects API
  slug: google-cloud-datastore-projects-api
artifact_total: 17
collections:
- collection_type: open
  name: Cloud Datastore Projects API
  slug: open-google-cloud-datastore-projects-api
- collection_type: open
  name: Cloud Datastore API
  slug: open-google-cloud-datastore
common:
- group: operate
  href: https://artifacts.apis.io/google-cloud-datastore/rate-limits/google-cloud-datastore-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/google-cloud-datastore-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-datastore/plans/google-cloud-datastore-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/google-cloud-datastore-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-datastore/rules/google-cloud-datastore-rules.yml
  title: ''
  type: Spectral
  url: rules/google-cloud-datastore-rules.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-datastore/json-ld/google-cloud-datastore-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/google-cloud-datastore-context.jsonld
- group: design
  href: https://artifacts.apis.io/google-cloud-datastore/vocabulary/google-cloud-datastore-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/google-cloud-datastore-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-datastore/data-model/google-cloud-datastore-data-model.yml
  title: ''
  type: DataModel
  url: data-model/google-cloud-datastore-data-model.yml
- group: operate
  href: https://artifacts.apis.io/google-cloud-datastore/changelog/google-cloud-datastore-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/google-cloud-datastore-changelog.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-datastore/conventions/google-cloud-datastore-conventions.yml
  title: ''
  type: Conventions
  url: conventions/google-cloud-datastore-conventions.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://cloud.google.com/datastore/docs/release-notes
- group: design
  href: https://artifacts.apis.io/google-cloud-datastore/lifecycle/google-cloud-datastore-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/google-cloud-datastore-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-datastore/errors/google-cloud-datastore-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/google-cloud-datastore-error-codes.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-datastore/conformance/google-cloud-datastore-conformance.yml
  title: ''
  type: Conformance
  url: conformance/google-cloud-datastore-conformance.yml
- group: agent
  href: https://artifacts.apis.io/google-cloud-datastore/llms/google-cloud-datastore-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/google-cloud-datastore-llms.txt
- group: agent
  href: https://artifacts.apis.io/google-cloud-datastore/well-known/google-cloud-datastore-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/google-cloud-datastore-well-known.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-datastore/hosts/google-cloud-datastore-hosts.yml
  title: ''
  type: Hosts
  url: hosts/google-cloud-datastore-hosts.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-datastore/packages/google-cloud-datastore-packages.yml
  title: ''
  type: SDKs
  url: packages/google-cloud-datastore-packages.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-datastore/packages/google-cloud-datastore-packages.yml
  title: ''
  type: Packages
  url: packages/google-cloud-datastore-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://firebase.google.com/terms/
- group: operate
  title: ''
  type: Support
  url: https://support.google.com/
- group: auth
  title: ''
  type: Security
  url: https://accounts.google.com/ServiceLogin?hl=en-US&continue=https://myaccount.google.com/intro/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://policies.google.com/privacy
- group: start
  title: ''
  type: Login
  url: https://accounts.google.com/v3/signin/identifier?continue=https://docs.google.com/&emr=1&followup=https://docs.google.com/&osid=1&passive=1209600&flowName=GlifWebSignIn&flowEntry=ServiceLogin&dsh=S-1942239337:1794444114339225
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.cloud.google.com/release-notes
- group: company
  title: ''
  type: Blog
  url: https://cloud.google.com/blog/
- group: docs
  title: ''
  type: APIReference
  url: https://firebase.google.com/docs/reference/apphosting/rest
- group: start
  title: ''
  type: GettingStarted
  url: https://firebase.google.com/docs/unity/setup.md.txt
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.cloud.google.cn/datastore/docs
- group: agent
  href: https://artifacts.apis.io/google-cloud-datastore/agentic-access/google-cloud-datastore-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/google-cloud-datastore-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-datastore/security/google-cloud-datastore-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/google-cloud-datastore-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-datastore/security/google-cloud-datastore-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/google-cloud-datastore-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-datastore/authentication/google-cloud-datastore-authentication.yml
  title: ''
  type: Authentication
  url: authentication/google-cloud-datastore-authentication.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-datastore/scopes/google-cloud-datastore-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/google-cloud-datastore-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/googleapis
- group: company
  title: ''
  type: Website
  url: https://cloud.google.com/datastore
- group: docs
  title: ''
  type: Documentation
  url: https://cloud.google.com/datastore/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://cloud.google.com/datastore/pricing
- group: start
  title: ''
  type: Signup
  url: https://console.cloud.google.com/freetrial
- group: start
  title: ''
  type: Console
  url: https://console.cloud.google.com/datastore
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cloud.google.com
- group: other
  title: ''
  type: Firestore (Successor)
  url: https://cloud.google.com/firestore/docs/firestore-or-datastore
created: '2026-05-11'
description: Google Cloud Datastore is a fully managed, schemaless, highly scalable NoSQL document database for web and mobile applications, originally based on Google's Bigtable / Megastore stack. The service has since been rebranded as Firestore in Datastore mode, which preserves the Datastore API and data model while running on Firestore's storage layer for strong consistency and higher throughput. The Cloud Datastore REST API provides entity lookups, queries (including GQL), transactions, and project operations against datastore.googleapis.com, authenticated with Google OAuth 2.0 / service-account credentials.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/google-cloud-datastore.png
json_schemas:
- name: EntityResult
  property_count: 3
  slug: google-cloud-datastore-entity-result
- name: Key
  property_count: 2
  slug: google-cloud-datastore-key
- name: Mutation
  property_count: 5
  slug: google-cloud-datastore-mutation
jsonld:
- class_count: 4
  name: Google Cloud Datastore Context
  property_count: 12
  slug: google-cloud-datastore-context
layout: provider
modified: '2026-05-11'
name: Google Cloud Datastore
nav: Providers
network: true
overview: 'Google Cloud Datastore is listed with 3 APIs on the [APIs.io](https://apis.io/) network, including Projects API, and 2 more. Tagged areas include NoSQL, Database, Document Database, Google Cloud, and Firestore.


  The Google Cloud Datastore catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Google Cloud Datastore''s developer surface includes changelog, support, engineering blog, API reference, getting-started guide, authentication, documentation, and 33 more developer resources.'
plans:
- name: Google Cloud Datastore Plans Pricing
  plan_count: 2
  slug: google-cloud-datastore-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 5
  name: Google Cloud Datastore Rate Limits
  slug: google-cloud-datastore-rate-limits
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Google Cloud Datastore API Rules
  rule_count: 50
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 1
  slug: google-cloud-datastore-rules
scopes:
- name: Google Cloud Datastore Scopes
  scope_count: 2
  slug: google-cloud-datastore-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: exemplar
  composite: 66.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.93
      facet: regulatory
      mean: 15.1
      score: 41.3
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 62.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.56
  coverage:
    artifact_dirs: 32
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 77.0
    developer_ergonomics: 58.1
    discoverability: 78.6
    operational_transparency: 78.6
  previous_composite: 66.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/google-cloud-datastore/google-cloud-datastore-2026-06-20T182103.png
security:
- kind: authentication
  name: Google Cloud Datastore Authentication
  slug: google-cloud-datastore-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Google Cloud Datastore Domain Security
  slug: google-cloud-datastore-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Google Cloud Datastore Vulnerability Disclosure
  slug: google-cloud-datastore-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: google-cloud-datastore
tags:
- NoSQL
- Database
- Document Database
- Google Cloud
- Firestore
- Managed Service
- Key-Value Store
website: https://cloud.google.com/datastore
---
