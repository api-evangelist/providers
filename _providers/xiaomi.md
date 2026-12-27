---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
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
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 2
  name: Xiaomi Agentic Access
  operation_count: 23
  slug: xiaomi-agentic-access
  summary_line: 23 operations · 14 acting · 2 human-in-the-loop
api_count: 3
apis:
- baseURL: https://cnbj0.fds.api.xiaomi.com
  baseurl_source: contract
  description: The Access Control API from Xiaomi — 1 operation(s) for access control.
  name: Xiaomi Access Control API
  phrasing_intents:
  - id: putObjectAcl
    intent: Set an object's access control list
    question: How do I share a private object with a colleague?
  - id: getObjectAcl
    intent: Get an object's access control list
    question: Who currently has access to a specific object in my bucket?
  - id: deleteObjectAcl
    intent: Remove an object's access control list
    question: How do I stop sharing a file by removing its ACL?
  phrasing_ops: 3
  slug: xiaomi-access-control-api
- baseURL: https://open.account.xiaomi.com
  baseurl_source: declared
  description: The Authentication API from Xiaomi — 1 operation(s) for authentication.
  name: Xiaomi Authentication API
  phrasing_intents:
  - id: checkUserPassword
    intent: Verify a Xiaomi user's password
    question: How do I verify a Xiaomi user's password and get an authorization code back?
  phrasing_ops: 1
  slug: xiaomi-authentication-api
- baseURL: https://cnbj0.fds.api.xiaomi.com
  baseurl_source: contract
  description: The CDN API from Xiaomi — 2 operation(s) for cdn.
  name: Xiaomi CDN API
  phrasing_intents:
  - id: prefetchObject
    intent: Pre-cache an object in the CDN
    question: How do I push an object into the CDN edge nodes before users request it?
  - id: refreshObject
    intent: Refresh the CDN cache for an object
    question: How do I force the CDN to re-fetch an object after I updated it?
  phrasing_ops: 2
  slug: xiaomi-cdn-api
- baseURL: https://api.xiaomimimo.com
  baseurl_source: contract
  description: The Models API from Xiaomi — 1 operation(s) for models.
  name: Xiaomi Models API
  phrasing_intents:
  - id: listModels
    intent: List available MiMo AI models
    question: Which MiMo AI models are available for chat and reasoning?
  phrasing_ops: 1
  slug: xiaomi-models-api
- baseURL: https://cnbj0.fds.api.xiaomi.com
  baseurl_source: contract
  description: The Multipart Upload API from Xiaomi — 3 operation(s) for multipart upload.
  name: Xiaomi Multipart Upload API
  phrasing_intents:
  - id: initiateMultipartUpload
    intent: Start a large file upload
    question: How do I upload a large file to FDS in parts?
  - id: uploadPart
    intent: Upload one part of a large file
    question: How do I upload a chunk of a big file to FDS?
  - id: completeMultipartUpload
    intent: Finish a multipart upload
    question: How do I finish a multipart upload and assemble the parts?
  - id: abortMultipartUpload
    intent: Cancel a multipart upload
    question: How do I cancel a large file upload that's still in progress?
  phrasing_ops: 4
  slug: xiaomi-multipart-upload-api
- baseURL: https://cnbj0.fds.api.xiaomi.com
  baseurl_source: contract
  description: The Objects API from Xiaomi — 4 operation(s) for objects.
  name: Xiaomi Objects API
  phrasing_intents:
  - id: putObject
    intent: Upload an object to a bucket
    question: How do I upload a file into an FDS bucket?
  - id: getObject
    intent: Download an object from a bucket
    question: How do I download a file stored in a Xiaomi FDS bucket?
  - id: headObject
    intent: Get an object's metadata without downloading it
    question: How do I check an object's size and type without downloading it?
  - id: deleteObject
    intent: Delete an object from a bucket
    question: How do I delete a single file from a bucket?
  - id: deleteMultipleObjects
    intent: Delete several objects from a bucket at once
    question: How do I bulk delete files from a bucket in one request?
  - id: restoreObject
    intent: Restore an archived object temporarily
    question: How do I temporarily restore an archived file so I can access it?
  - id: renameObject
    intent: Rename an object within a bucket
    question: How do I rename a file inside a bucket?
  phrasing_ops: 7
  slug: xiaomi-objects-api
- baseURL: https://open.account.xiaomi.com
  baseurl_source: declared
  description: The User API from Xiaomi — 4 operation(s) for user.
  name: Xiaomi User API
  phrasing_intents:
  - id: getUserProfile
    intent: Get the signed-in user's profile
    question: What nickname and profile picture does the signed-in user have?
  - id: getUserOpenId
    intent: Get the user's OpenID for my app
    question: How do I get a unique OpenID for the signed-in user in my app?
  - id: getUserPhoneAndEmail
    intent: Get the user's phone and email
    question: What phone number and email does the signed-in user have?
  - id: getUserFriendList
    intent: Get the user's MiChat friend list
    question: Who are the MiChat friends of the signed-in user?
  phrasing_ops: 4
  slug: xiaomi-user-api
- baseURL: https://api.xiaomimimo.com
  baseurl_source: contract
  description: The Chat Completions API from Xiaomi — 1 operation(s) for chat completions.
  name: Xiaomi Chat Completions API
  phrasing_intents:
  - id: createChatCompletion
    intent: Get a chat response from MiMo
    question: How do I send a chat message to the MiMo model?
  phrasing_ops: 1
  slug: xiaomi-chat-completions-api
artifact_total: 35
collections:
- collection_type: open
  name: Xiaomi Galaxy FDS Access Control API
  slug: open-xiaomi-access-control-api
- collection_type: open
  name: Xiaomi Galaxy FDS Access Control Authentication API
  slug: open-xiaomi-authentication-api
- collection_type: open
  name: Xiaomi Galaxy FDS Access Control CDN API
  slug: open-xiaomi-cdn-api
- collection_type: open
  name: Xiaomi Galaxy FDS Access Control Chat API
  slug: open-xiaomi-chat-api
- collection_type: open
  name: Xiaomi Galaxy FDS API
  slug: open-xiaomi-galaxy-fds
- collection_type: open
  name: Xiaomi MiMo AI API
  slug: open-xiaomi-mimo-api
- collection_type: open
  name: Xiaomi Galaxy FDS Access Control Models API
  slug: open-xiaomi-models-api
- collection_type: open
  name: Xiaomi Galaxy FDS Access Control Multipart Upload API
  slug: open-xiaomi-multipart-upload-api
- collection_type: open
  name: Xiaomi Galaxy FDS Access Control Objects API
  slug: open-xiaomi-objects-api
- collection_type: open
  name: Xiaomi Open API
  slug: open-xiaomi-open-api
- collection_type: open
  name: Xiaomi Galaxy FDS Access Control User API
  slug: open-xiaomi-user-api
common:
- group: other
  href: https://artifacts.apis.io/xiaomi/capabilities/xiaomi-capability-edges.yml
  title: Xiaomi Business Capability Map
  type: CapabilityMap
  url: capabilities/xiaomi-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/xiaomi/plans/xiaomi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/xiaomi-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/xiaomi/rate-limits/xiaomi-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/xiaomi-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/xiaomi/finops/xiaomi-finops.yml
  title: ''
  type: FinOps
  url: finops/xiaomi-finops.yml
- group: agent
  href: https://artifacts.apis.io/xiaomi/agentic-access/xiaomi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/xiaomi-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/xiaomi/security/xiaomi-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/xiaomi-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/xiaomi/security/xiaomi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/xiaomi-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/xiaomi/authentication/xiaomi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/xiaomi-authentication.yml
- group: auth
  href: https://artifacts.apis.io/xiaomi/scopes/xiaomi-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/xiaomi-scopes.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/xiaomi-technology
- group: company
  title: ''
  type: Website
  url: https://www.mi.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.mi.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/XiaoMi
- group: build
  title: ''
  type: SDKs
  url: https://github.com/XiaoMi/galaxy-fds-sdk-python
- group: build
  title: ''
  type: SDKs
  url: https://github.com/XiaoMi/cloud-ml-sdk
- group: docs
  title: ''
  type: JSONSchema
  url: https://raw.githubusercontent.com/api-evangelist/xiaomi/refs/heads/main/json-schema/xiaomi-user-profile-schema.json
- group: docs
  title: ''
  type: JSONSchema
  url: https://raw.githubusercontent.com/api-evangelist/xiaomi/refs/heads/main/json-schema/xiaomi-chat-completion-schema.json
- group: design
  title: ''
  type: JSONLDContext
  url: https://raw.githubusercontent.com/api-evangelist/xiaomi/refs/heads/main/json-ld/xiaomi-context.jsonld
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/xiaomi/refs/heads/main/vocabulary/xiaomi-vocabulary.yml
created: '2025-02-25'
description: Xiaomi is a multinational technology company headquartered in Beijing, China, that designs, develops, and sells a wide range of consumer electronics and related software services. The company is known for its smartphones, laptops, smart home devices, and other innovative products. Xiaomi offers developer APIs for IoT device control, cloud storage (Galaxy FDS), account/identity (Open API), machine learning (Cloud-ML), and AI language models (MiMo).
examples:
- key_count: 2
  name: Xiaomi Create Chat Completion Example
  slug: xiaomi-create-chat-completion-example
- key_count: 2
  name: Xiaomi Get User Profile Example
  slug: xiaomi-get-user-profile-example
finops:
- has_sources: true
  method: generated
  name: Xiaomi Finops
  primary_unit: ''
  service_category: Consumer Electronics / IoT
  slug: xiaomi-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/xiaomi.png
json_schemas:
- name: Xiaomi MiMo Chat Completion
  property_count: 6
  slug: xiaomi-chat-completion
- name: Xiaomi User Profile
  property_count: 3
  slug: xiaomi-user-profile
json_structures:
- name: Xiaomi User Profile Structure
  property_count: 0
  slug: xiaomi-user-profile-structure
jsonld:
- class_count: 20
  name: Xiaomi Context
  property_count: 2
  slug: xiaomi-context
layout: provider
modified: '2026-05-19'
name: Xiaomi
nav: Providers
network: true
overview: 'Xiaomi publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Access Control API, Authentication API, CDN API, and 5 more. Tagged areas include Consumer Electronics, IoT, Smart Home, Mobile, and Artificial Intelligence.


  The Xiaomi catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Xiaomi''s developer surface includes authentication and 18 more developer resources.'
plans:
- name: Xiaomi Plans Pricing
  plan_count: 1
  slug: xiaomi-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 1
  name: Xiaomi Rate Limits
  slug: xiaomi-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Xiaomi — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: xiaomi-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: Xiaomi API Rules
  rule_count: 8
  severity_counts:
    error: 0
    hint: 0
    info: 3
    warn: 5
  slug: xiaomi-rules
scopes:
- name: Xiaomi Scopes
  scope_count: 5
  slug: xiaomi-scopes
  summary_line: 5 scopes · authorizationCode
score:
  band: thin
  composite: 35.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.24
      facet: regulatory
      mean: 15.1
      score: 23.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.18
  coverage:
    artifact_dirs: 22
    catalog_earned: 56.5
    catalog_earned_first_party: 0.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 13.6
    contract_quality: 60.3
    developer_ergonomics: 37.2
    discoverability: 71.4
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/xiaomi/xiaomi-2026-06-20T201705.png
security:
- kind: authentication
  name: Xiaomi Authentication
  slug: xiaomi-authentication
  summary_line: apiKey/http/oauth2 · 3 schemes
- kind: domain-security
  name: Xiaomi Domain Security
  slug: xiaomi-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: trust-center
  name: Xiaomi Trust Center
  slug: xiaomi-trust-center
  summary_line: GDPR
slug: xiaomi
tags:
- Consumer Electronics
- IoT
- Smart Home
- Mobile
- Artificial Intelligence
- Cloud Storage
- Machine Learning
website: https://www.mi.com
---
