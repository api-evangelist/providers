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
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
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
  score: 31.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 37
  human_in_the_loop: 2
  name: Cloudflare R2 Agentic Access
  operation_count: 67
  slug: cloudflare-r2-agentic-access
  summary_line: 67 operations · 37 acting · 2 human-in-the-loop
api_count: 2
apis:
- baseURL: https://<ACCOUNT_ID>.r2.cloudflarestorage.com
  baseurl_source: declared
  description: The Buckets API from Cloudflare R2 — 2 operation(s) for buckets.
  name: Cloudflare R2 Buckets API
  phrasing_intents:
  - id: list-buckets
    intent: List my R2 buckets
    question: Which R2 buckets do I own?
  - id: head-bucket
    intent: Check if an R2 bucket exists
    question: How can I check whether a bucket exists before uploading to it?
  - id: create-bucket
    intent: Create an R2 bucket
    question: How do I create a new R2 bucket?
  - id: delete-bucket
    intent: Delete an empty R2 bucket
    question: How do I delete a bucket I no longer use?
  phrasing_ops: 4
  slug: cloudflare-r2-buckets-api
- baseURL: https://<ACCOUNT_ID>.r2.cloudflarestorage.com
  baseurl_source: declared
  description: The CORS API from Cloudflare R2 — 1 operation(s) for cors.
  name: Cloudflare R2 CORS API
  phrasing_intents:
  - id: get-bucket-cors
    intent: Get a bucket's CORS configuration
    question: Which origins are allowed to access my R2 bucket?
  - id: put-bucket-cors
    intent: Set a bucket's CORS configuration
    question: How do I allow cross-origin requests to my R2 bucket?
  - id: delete-bucket-cors
    intent: Remove a bucket's CORS configuration
    question: How do I remove CORS rules from a bucket?
  phrasing_ops: 3
  slug: cloudflare-r2-cors-api
- baseURL: https://<ACCOUNT_ID>.r2.cloudflarestorage.com
  baseurl_source: declared
  description: The Credential Management API from Cloudflare R2 — 1 operation(s) for credential management.
  name: Cloudflare R2 Credential Management API
  phrasing_intents:
  - id: store-credentials
    intent: Store credentials for a data catalog
    question: How do I store R2 credentials so the data catalog can access my bucket?
  phrasing_ops: 1
  slug: cloudflare-r2-credential-management-api
- baseURL: https://<ACCOUNT_ID>.r2.cloudflarestorage.com
  baseurl_source: declared
  description: The Lifecycle API from Cloudflare R2 — 1 operation(s) for lifecycle.
  name: Cloudflare R2 Lifecycle API
  phrasing_intents:
  - id: get-bucket-lifecycle
    intent: Get a bucket's lifecycle rules
    question: What lifecycle rules are set on my R2 bucket?
  - id: put-bucket-lifecycle
    intent: Set a bucket's lifecycle rules
    question: How do I expire old objects in my R2 bucket automatically?
  phrasing_ops: 2
  slug: cloudflare-r2-lifecycle-api
- baseURL: https://<ACCOUNT_ID>.r2.cloudflarestorage.com
  baseurl_source: declared
  description: The Maintenance Configuration API from Cloudflare R2 — 1 operation(s) for maintenance configuration.
  name: Cloudflare R2 Maintenance Configuration API
  phrasing_intents:
  - id: get-maintenance-config
    intent: Get a catalog's compaction maintenance config
    question: Is compaction enabled on my R2 catalog?
  - id: update-maintenance-config
    intent: Update a catalog's compaction maintenance config
    question: Can I turn compaction on or off for a catalog?
  phrasing_ops: 2
  slug: cloudflare-r2-maintenance-configuration-api
- baseURL: https://<ACCOUNT_ID>.r2.cloudflarestorage.com
  baseurl_source: declared
  description: The Multipart Upload API from Cloudflare R2 — 4 operation(s) for multipart upload.
  name: Cloudflare R2 Multipart Upload API
  phrasing_intents:
  - id: create-multipart-upload
    intent: Start a multipart upload
    question: How do I upload a large file to R2 in parts?
  - id: upload-part
    intent: Upload a part of a multipart upload
    question: How do I upload one part of a large file I started uploading multipart?
  - id: complete-multipart-upload
    intent: Complete a multipart upload
    question: How do I finish a multipart upload and assemble its parts into an object?
  - id: abort-multipart-upload
    intent: Abort a multipart upload
    question: How do I cancel a multipart upload I no longer need?
  - id: list-parts
    intent: List the parts of a multipart upload
    question: Which parts have already been uploaded for a multipart upload?
  - id: list-multipart-uploads
    intent: List in-progress multipart uploads
    question: Which large file uploads are still in progress in my bucket?
  phrasing_ops: 6
  slug: cloudflare-r2-multipart-upload-api
- baseURL: https://<ACCOUNT_ID>.r2.cloudflarestorage.com
  baseurl_source: declared
  description: The Namespace Management API from Cloudflare R2 — 1 operation(s) for namespace management.
  name: Cloudflare R2 Namespace Management API
  phrasing_intents:
  - id: list-namespaces
    intent: List namespaces in an R2 catalog
    question: Which namespaces are stored in my R2 catalog?
  phrasing_ops: 1
  slug: cloudflare-r2-namespace-management-api
- baseURL: https://<ACCOUNT_ID>.r2.cloudflarestorage.com
  baseurl_source: declared
  description: The Objects API from Cloudflare R2 — 3 operation(s) for objects.
  name: Cloudflare R2 Objects API
  phrasing_intents:
  - id: list-objects-v2
    intent: List objects in a bucket
    question: How do I see every file in an R2 bucket?
  - id: head-object
    intent: Get an object's metadata
    question: How do I check an object's size and last-modified date without downloading it?
  - id: get-object
    intent: Download an object
    question: How do I download a file from an R2 bucket?
  - id: put-object
    intent: Upload an object
    question: How do I upload a file to an R2 bucket?
  - id: delete-object
    intent: Delete one object
    question: How do I delete a single file from an R2 bucket?
  - id: delete-objects
    intent: Delete many objects at once
    question: How do I delete up to 1000 objects from a bucket in one request?
  phrasing_ops: 6
  slug: cloudflare-r2-objects-api
- baseURL: https://<ACCOUNT_ID>.r2.cloudflarestorage.com
  baseurl_source: declared
  description: The R2 Account API from Cloudflare R2 — 1 operation(s) for r2 account.
  name: Cloudflare R2 R2 Account API
  phrasing_intents:
  - id: r2-get-account-level-metrics
    intent: Get account-wide R2 storage metrics
    question: How much storage and how many objects does my R2 account hold across all buckets?
  phrasing_ops: 1
  slug: cloudflare-r2-r2-account-api
- baseURL: https://<ACCOUNT_ID>.r2.cloudflarestorage.com
  baseurl_source: declared
  description: The R2 Bucket API from Cloudflare R2 — 13 operation(s) for r2 bucket.
  name: Cloudflare R2 R2 Bucket API
  phrasing_intents:
  - id: r2-get-event-notification-configs
    intent: List R2 event notification rules
    question: Which SQS queues are set up to receive R2 event notifications for my bucket?
  - id: r2-event-notification-delete-config
    intent: Delete R2 event notification rules
    question: How do I stop R2 from sending events to a queue?
  - id: r2-get-event-notification-config
    intent: Get one R2 event notification rule
    question: How do I read a single notification rule for an R2 bucket?
  - id: r2-put-event-notification-config
    intent: Create an R2 event notification rule
    question: How do I send R2 bucket events to an SQS queue?
  - id: r2-list-buckets
    intent: List R2 buckets
    question: Which R2 buckets exist on my account?
  - id: r2-create-bucket
    intent: Create an R2 bucket
    question: How do I create a new R2 bucket for storing files?
  - id: r2-delete-bucket
    intent: Delete an R2 bucket
    question: How do I delete an R2 bucket?
  - id: r2-get-bucket
    intent: Get an R2 bucket's properties
    question: What are the properties of an existing R2 bucket?
  phrasing_ops: 29
  slug: cloudflare-r2-r2-bucket-api
- baseURL: https://<ACCOUNT_ID>.r2.cloudflarestorage.com
  baseurl_source: declared
  description: The R2 Catalog Management API from Cloudflare R2 — 4 operation(s) for r2 catalog management.
  name: Cloudflare R2 R2 Catalog Management API
  phrasing_intents:
  - id: list-catalogs
    intent: List R2 buckets enabled as Iceberg catalogs
    question: Which R2 buckets in my account are set up as Apache Iceberg catalogs?
  - id: get-catalog-details
    intent: Get details of an R2 Iceberg catalog
    question: What is the status of an R2 bucket I use as an Iceberg catalog?
  - id: disable-catalog
    intent: Disable an R2 bucket as an Iceberg catalog
    question: Can I turn off Iceberg catalog functionality on an R2 bucket without deleting its data?
  - id: enable-catalog
    intent: Enable an R2 bucket as an Iceberg catalog
    question: How do I turn an R2 bucket into an Apache Iceberg catalog?
  phrasing_ops: 4
  slug: cloudflare-r2-r2-catalog-management-api
- baseURL: https://<ACCOUNT_ID>.r2.cloudflarestorage.com
  baseurl_source: declared
  description: The R2 Object API from Cloudflare R2 — 2 operation(s) for r2 object.
  name: Cloudflare R2 R2 Object API
  phrasing_intents:
  - id: r2-delete-objects
    intent: Bulk delete R2 objects by key list or prefix
    question: How do I delete many objects from an R2 bucket in one request?
  - id: r2-list-objects
    intent: List objects in an R2 bucket
    question: Which files are stored in my R2 bucket?
  - id: r2-delete-object
    intent: Delete one object from an R2 bucket
    question: How do I delete a single file from an R2 bucket?
  - id: r2-get-object
    intent: Download an object from an R2 bucket
    question: How do I download a file from my R2 bucket?
  - id: r2-put-object
    intent: Upload an object to an R2 bucket
    question: How do I upload a file to an R2 bucket?
  phrasing_ops: 5
  slug: cloudflare-r2-r2-object-api
- baseURL: https://<ACCOUNT_ID>.r2.cloudflarestorage.com
  baseurl_source: declared
  description: The Table Maintenance Configuration API from Cloudflare R2 — 1 operation(s) for table maintenance configuration.
  name: Cloudflare R2 Table Maintenance Configuration API
  phrasing_intents:
  - id: get-table-maintenance-config
    intent: Get a table's compaction settings
    question: Is compaction enabled on my R2 table?
  - id: update-table-maintenance-config
    intent: Update a table's maintenance settings
    question: How do I turn on compaction for a table?
  phrasing_ops: 2
  slug: cloudflare-r2-table-maintenance-configuration-api
- baseURL: https://<ACCOUNT_ID>.r2.cloudflarestorage.com
  baseurl_source: declared
  description: The Table Management API from Cloudflare R2 — 1 operation(s) for table management.
  name: Cloudflare R2 Table Management API
  phrasing_intents:
  - id: list-tables
    intent: List tables in an R2 data catalog namespace
    question: Which tables exist in a namespace of my R2 data catalog?
  phrasing_ops: 1
  slug: cloudflare-r2-table-management-api
artifact_total: 47
collections:
- collection_type: open
  name: Cloudflare R2 Cloudflare Buckets API
  slug: open-cloudflare-r2-buckets-api
- collection_type: open
  name: Cloudflare R2 Cloudflare Buckets CORS API
  slug: open-cloudflare-r2-cors-api
- collection_type: open
  name: Cloudflare R2 Cloudflare Buckets Credential Management API
  slug: open-cloudflare-r2-credential-management-api
- collection_type: open
  name: Cloudflare R2 Cloudflare Buckets Lifecycle API
  slug: open-cloudflare-r2-lifecycle-api
- collection_type: open
  name: Cloudflare R2 Cloudflare Buckets Maintenance Configuration API
  slug: open-cloudflare-r2-maintenance-configuration-api
- collection_type: open
  name: Cloudflare R2 Cloudflare Buckets Multipart Upload API
  slug: open-cloudflare-r2-multipart-upload-api
- collection_type: open
  name: Cloudflare R2 Cloudflare Buckets Namespace Management API
  slug: open-cloudflare-r2-namespace-management-api
- collection_type: open
  name: Cloudflare R2 Cloudflare Buckets Objects API
  slug: open-cloudflare-r2-objects-api
- collection_type: open
  name: Cloudflare R2 Cloudflare Buckets R2 Account API
  slug: open-cloudflare-r2-r2-account-api
- collection_type: open
  name: Cloudflare R2 Cloudflare Buckets R2 Bucket API
  slug: open-cloudflare-r2-r2-bucket-api
- collection_type: open
  name: Cloudflare R2 Cloudflare Buckets R2 Catalog Management API
  slug: open-cloudflare-r2-r2-catalog-management-api
- collection_type: open
  name: Cloudflare R2 Cloudflare Buckets R2 Object API
  slug: open-cloudflare-r2-r2-object-api
- collection_type: open
  name: Cloudflare R2 Cloudflare Buckets Table Maintenance Configuration API
  slug: open-cloudflare-r2-table-maintenance-configuration-api
- collection_type: open
  name: Cloudflare R2 Cloudflare Buckets Table Management API
  slug: open-cloudflare-r2-table-management-api
common:
- group: other
  title: Cloudflare (cloudflare)
  type: ParentCompany
  url: https://www.cloudflare.com/
- group: other
  href: https://artifacts.apis.io/cloudflare-r2/capabilities/cloudflare-r2-capability-edges.yml
  title: Cloudflare R2 Business Capability Map
  type: CapabilityMap
  url: capabilities/cloudflare-r2-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/cloudflare/api-schemas/issues
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/cloudflare/.github/blob/master/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/cloudflare/.github/blob/master/CONTRIBUTING.md
- group: commercial
  title: BSD-3-Clause
  type: License
  url: https://github.com/cloudflare/api-schemas/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/cloudflare-r2/agentic-access/cloudflare-r2-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cloudflare-r2-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/cloudflare-r2/security/cloudflare-r2-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cloudflare-r2-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cloudflare-r2/security/cloudflare-r2-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cloudflare-r2-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/cloudflare-r2/authentication/cloudflare-r2-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cloudflare-r2-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.cloudflare.com/developer-platform/products/r2/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.cloudflare.com/r2/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/cloudflare
- group: build
  title: ''
  type: GitHubRepo
  url: https://github.com/cloudflare/api-schemas
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cloudflare
- group: company
  title: ''
  type: Blog
  url: https://blog.cloudflare.com/tag/cloudflare-r2/
- group: commercial
  title: ''
  type: Pricing
  url: https://developers.cloudflare.com/r2/pricing/
- group: operate
  title: ''
  type: StatusPage
  url: https://www.cloudflarestatus.com/
- group: other
  title: ''
  type: X
  url: https://x.com/cloudflare
- group: commercial
  href: https://artifacts.apis.io/cloudflare-r2/plans/cloudflare-r2-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cloudflare-r2-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cloudflare-r2/rate-limits/cloudflare-r2-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cloudflare-r2-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cloudflare-r2/finops/cloudflare-r2-finops.yml
  title: ''
  type: FinOps
  url: finops/cloudflare-r2-finops.yml
created: 2026-06-13
description: Cloudflare R2 is S3-compatible object storage with zero egress fees. It provides both an S3-compatible REST API and a Cloudflare API for managing buckets, objects, and storage policies at global scale. R2 offers a generous free tier including 10 GB storage, 1 million Class A operations, and 10 million Class B operations per month with no data transfer fees.
examples:
- key_count: 1
  name: Cloudflare R2 Lifecycle Config Example
  slug: cloudflare-r2-lifecycle-config-example
- key_count: 5
  name: Cloudflare R2 List Buckets Example
  slug: cloudflare-r2-list-buckets-example
- key_count: 4
  name: Cloudflare R2 List Objects Example
  slug: cloudflare-r2-list-objects-example
- key_count: 2
  name: Cloudflare R2 Temp Credentials Example
  slug: cloudflare-r2-temp-credentials-example
finops:
- has_sources: false
  method: generated
  name: Cloudflare R2 Finops
  primary_unit: ''
  service_category: ''
  slug: cloudflare-r2-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cloudflare-r2.png
json_schemas:
- name: R2 Bucket
  property_count: 5
  slug: cloudflare-r2-bucket
- name: R2 Cors Rule
  property_count: 4
  slug: cloudflare-r2-cors-rule
- name: R2 Lifecycle Config
  property_count: 1
  slug: cloudflare-r2-lifecycle-config
- name: R2 R2 Object
  property_count: 8
  slug: cloudflare-r2-object
- name: R2 Temp_Access_Creds_Request
  property_count: 6
  slug: cloudflare-r2-temp-access-creds-request
- name: R2 Temp_Access_Creds_Response
  property_count: 3
  slug: cloudflare-r2-temp-access-creds-response
jsonld:
- class_count: 0
  name: Cloudflare R2 Context
  property_count: 43
  slug: cloudflare-r2-context
layout: provider
modified: '2026-06-13'
name: Cloudflare R2
nav: Providers
network: true
overview: 'Cloudflare R2 publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Buckets API, CORS API, Credential Management API, and 11 more. Tagged areas include Object Storage, Cloud Storage, S3 Compatible, Egress-Free, and Buckets.


  The Cloudflare R2 catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Cloudflare R2''s developer surface includes authentication, documentation, engineering blog, pricing, and 18 more developer resources.'
plans:
- name: Cloudflare R2 Plans Pricing
  plan_count: 3
  slug: cloudflare-r2-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 5
  name: Cloudflare R2 Rate Limits
  slug: cloudflare-r2-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Cloudflare R2 — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: cloudflare-r2-jsonschema-spectral-rules
score:
  band: thin
  composite: 37.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.77
      facet: regulatory
      mean: 15.1
      score: 26.9
      weight: 0.15
    - against: base
      contribution: 0.38
      facet: open_source
      score: 40.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.66
  coverage:
    artifact_dirs: 21
    catalog_earned: 54.3
    catalog_earned_first_party: 0.0
    catalog_gap: 60.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 9.8
    contract_quality: 63.7
    developer_ergonomics: 20.9
    discoverability: 73.2
    operational_transparency: 35.7
  open_source:
    applies: true
    score: 40.0
  previous_composite: 37.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 14
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/cloudflare-r2/cloudflare-r2-2026-06-20T174556.png
security:
- kind: authentication
  name: Cloudflare R2 Authentication
  slug: cloudflare-r2-authentication
  summary_line: apiKey/http · 5 schemes
- kind: domain-security
  name: Cloudflare R2 Domain Security
  slug: cloudflare-r2-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Cloudflare R2 Vulnerability Disclosure
  slug: cloudflare-r2-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: cloudflare-r2
tags:
- Object Storage
- Cloud Storage
- S3 Compatible
- Egress-Free
- Buckets
- Developer Platform
- Cloudflare
- Storage
website: https://www.cloudflare.com/developer-platform/products/r2/
---
