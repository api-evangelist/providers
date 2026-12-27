---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 44.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 44
  human_in_the_loop: 4
  name: SightRadar Face Recognition API Agentic Access
  operation_count: 88
  slug: sightradar-com-agentic-access
  summary_line: 88 operations · 44 acting · 4 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.sightradar.com
  baseurl_source: declared
  description: Mint, list, and revoke API keys.
  name: SightRadar Face Recognition API API Keys API
  slug: sightradar-com-api-keys-api
- baseURL: https://api.sightradar.com
  baseurl_source: declared
  description: Asynchronous bulk processing with webhook callbacks.
  name: SightRadar Face Recognition API Batch API
  slug: sightradar-com-batch-api
- baseURL: https://api.sightradar.com
  baseurl_source: declared
  description: Create and manage face collections (the registry of your indexed photos).
  name: SightRadar Face Recognition API Collections API
  slug: sightradar-com-collections-api
- baseURL: https://api.sightradar.com
  baseurl_source: declared
  description: Index, search, detect, and compare faces (billable operations).
  name: SightRadar Face Recognition API Faces API
  slug: sightradar-com-faces-api
- baseURL: https://api.sightradar.com
  baseurl_source: declared
  description: Liveness and readiness probes (unauthenticated).
  name: SightRadar Face Recognition API Health API
  slug: sightradar-com-health-api
- baseURL: https://api.sightradar.com
  baseurl_source: declared
  description: View and edit your account profile (name, organization).
  name: SightRadar Face Recognition API Profile API
  slug: sightradar-com-profile-api
- baseURL: https://api.sightradar.com
  baseurl_source: declared
  description: Register a single-face selfie for later search-by-id.
  name: SightRadar Face Recognition API Selfies API
  slug: sightradar-com-selfies-api
- baseURL: https://api.sightradar.com
  baseurl_source: declared
  description: Check your credit balance, usage, and auto-recharge config.
  name: SightRadar Face Recognition API Wallet & Usage API
  slug: sightradar-com-wallet-usage-api
- baseURL: https://api.sightradar.com
  baseurl_source: declared
  description: Register endpoints for per-photo batch results and verified deletion completion events.
  name: SightRadar Face Recognition API Webhooks API
  slug: sightradar-com-webhooks-api
artifact_total: 22
asyncapis:
- description: ''
  name: Sightradar Com Webhooks
  slug: sightradar-com-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/sightradar-com/agentic-access/sightradar-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sightradar-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/sightradar-com/rate-limits/sightradar-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sightradar-com-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/sightradar-com/rules/sightradar-com-rules.yml
  title: ''
  type: Spectral
  url: rules/sightradar-com-rules.yml
- group: design
  href: https://artifacts.apis.io/sightradar-com/json-ld/sightradar-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sightradar-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/sightradar-com/vocabulary/sightradar-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sightradar-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/sightradar-com/asyncapi/sightradar-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/sightradar-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/sightradar-com/data-model/sightradar-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sightradar-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/sightradar-com/cli/sightradar-com-cli.yml
  title: ''
  type: CLI
  url: cli/sightradar-com-cli.yml
- group: operate
  href: https://artifacts.apis.io/sightradar-com/changelog/sightradar-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/sightradar-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/sightradar-com/conventions/sightradar-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/sightradar-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/sightradar-com/conventions/sightradar-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sightradar-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/sightradar-com/authentication/sightradar-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sightradar-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/sightradar-com/errors/sightradar-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sightradar-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sightradar-com/conformance/sightradar-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sightradar-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sightradar-com/llms/sightradar-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sightradar-com-llms.txt
- group: other
  href: https://artifacts.apis.io/sightradar-com/hosts/sightradar-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sightradar-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/sightradar-com/vendors/sightradar-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sightradar-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/sightradar-com/packages/sightradar-com-packages.yml
  title: ''
  type: SDKs
  url: packages/sightradar-com-packages.yml
- group: build
  href: https://artifacts.apis.io/sightradar-com/packages/sightradar-com-packages.yml
  title: ''
  type: Packages
  url: packages/sightradar-com-packages.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://sightradar.com/trust
- group: operate
  title: ''
  type: StatusPage
  url: https://sightradar.com/status
- group: operate
  title: ''
  type: ChangeLog
  url: https://sightradar.com/changelog
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.example.com/sightradar/webhook&quot;}&
- group: auth
  href: https://artifacts.apis.io/sightradar-com/security/sightradar-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sightradar-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sightradar.com
- group: docs
  title: ''
  type: Documentation
  url: https://sightradar.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://sightradar.com/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://sightradar.com/docs/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://sightradar.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://sightradar.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sightradar.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sightradar.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://sightradar.com/contact
- group: start
  title: ''
  type: SignUp
  url: https://sightradar.com/login?view=signup
created: '2026-12-06'
description: SightRadar provides a Rekognition‑compatible face recognition service that lets developers index collections of photos and then find every image of a person from a single selfie. It supports face comparison, detection, and quality‑gating, returning confidence scores that can be thresholded. Pricing is per‑photo processed with no subscription or minimums, making it suitable for batch photo‑search, event photography, and verification use‑cases. The API is documented with OpenAPI 3.1 and uses a Bearer token for authentication.
image: https://assets.sightradar.com/og/og-home.png
json_schemas:
- name: Collection
  property_count: 8
  slug: sightradar-com-collection
- name: FailedBatchRetryPreview
  property_count: 11
  slug: sightradar-com-failed-batch-retry-preview
- name: FailedBatchRetryResult
  property_count: 6
  slug: sightradar-com-failed-batch-retry-result
- name: FailedBatchRetryScope
  property_count: 6
  slug: sightradar-com-failed-batch-retry-scope
- name: SelfieReplayResult
  property_count: 6
  slug: sightradar-com-selfie-replay-result
- name: SubjectDeleteResponse
  property_count: 12
  slug: sightradar-com-subject-delete-response
jsonld:
- class_count: 25
  name: Sightradar Com Context
  property_count: 100
  slug: sightradar-com-context
layout: provider
modified: '2026-12-06'
name: SightRadar Face Recognition API
nav: Providers
network: true
overview: 'SightRadar Face Recognition API publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including API Keys API, Batch API, Collections API, and 6 more. Tagged areas include Face Recognition, Artificial Intelligence, Computer Vision, Photo Search, and Verification.


  The SightRadar Face Recognition API catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  SightRadar Face Recognition API''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, pricing, and 27 more developer resources.'
random_paper: 29
rate_limits:
- limit_count: 3
  name: SightRadar Face Recognition API Rate Limits
  slug: sightradar-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: SightRadar Face Recognition API API Rules
  rule_count: 57
  severity_counts:
    error: 46
    hint: 0
    info: 2
    warn: 9
  slug: sightradar-com-rules
score:
  band: strong
  composite: 59.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.47
      facet: regulatory
      mean: 17.9
      score: 21.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.52
  coverage:
    artifact_dirs: 25
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 74.0
    developer_ergonomics: 72.1
    discoverability: 73.2
    operational_transparency: 64.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 59.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 21.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: SightRadar Face Recognition API Authentication
  slug: sightradar-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: SightRadar Face Recognition API Domain Security
  slug: sightradar-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sightradar-com
tags:
- Face Recognition
- Artificial Intelligence
- Computer Vision
- Photo Search
- Verification
- Pricing
website: https://sightradar.com
---
