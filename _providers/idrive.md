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
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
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
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://api.idrivee2.com/api
  baseurl_source: declared
  description: The Reseller API from IDrive — 24 operation(s) for reseller.
  name: IDrive Reseller API
  phrasing_intents:
  - id: post_api_reseller_v1_create_access_key
    intent: Create a reseller access key
    question: How do I generate a new access key for a reseller account?
  - id: put_api_reseller_v1_create_user
    intent: Create a reseller user
    question: How do I create a new user under my reseller account?
  - id: post_api_reseller_v1_disable_user
    intent: Disable a reseller user
    question: How do I deactivate a reseller user?
  - id: post_api_reseller_v1_edit_user
    intent: Edit a reseller user
    question: How do I change a reseller user's details?
  - id: post_api_reseller_v1_enable_user
    intent: Enable a reseller user
    question: How do I reactivate a disabled reseller user?
  - id: post_api_reseller_v1_enable_user_region
    intent: Enable a storage region for a reseller user
    question: How do I turn on a storage region for a reseller user?
  - id: put_api_reseller_v1_invite
    intent: Invite a user to a reseller account
    question: How do I invite a new user to my reseller account?
  - id: post_api_reseller_v1_invite_cancel
    intent: Cancel a reseller account invite
    question: How do I cancel an invitation I sent to a reseller user?
  phrasing_ops: 24
  slug: idrive-reseller-api
- baseURL: https://api.idrivee2.com/api
  baseurl_source: declared
  description: The Subusers API from IDrive — 9 operation(s) for subusers.
  name: IDrive Subusers API
  phrasing_intents:
  - id: put_api_subusers_v1_create_account
    intent: Create a subuser account
    question: How do I create a new subuser account for my reseller customers?
  - id: post_api_subusers_v1_disable
    intent: Disable a subuser account
    question: How do I disable a subuser account I no longer need?
  - id: post_api_subusers_v1_enable
    intent: Enable a disabled subuser account
    question: How do I reactivate a subuser account I disabled?
  - id: put_api_subusers_v1_invite
    intent: Invite a subuser to my reseller account
    question: How do I invite a new subuser to my reseller account?
  - id: post_api_subusers_v1_invite_cancel
    intent: Cancel a subuser invitation
    question: How do I cancel a subuser invitation that was sent by mistake?
  - id: post_api_subusers_v1_list
    intent: List my subusers
    question: Which subusers have I invited to my reseller account?
  - id: post_api_subusers_v1_remove
    intent: Remove a subuser
    question: Can I delete a subuser account from the reseller portal?
  - id: post_api_subusers_v1_update
    intent: Update a subuser account
    question: How do I change the details of an existing subuser account?
  phrasing_ops: 9
  slug: idrive-subusers-api
artifact_total: 24
common:
- group: other
  href: https://artifacts.apis.io/idrive/capabilities/idrive-capability-edges.yml
  title: IDrive Business Capability Map
  type: CapabilityMap
  url: capabilities/idrive-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/idrive/plans/idrive-plans.yml
  title: ''
  type: Plans
  url: plans/idrive-plans.yml
- group: design
  href: https://artifacts.apis.io/idrive/rules/idrive-rules.yml
  title: ''
  type: Spectral
  url: rules/idrive-rules.yml
- group: design
  href: https://artifacts.apis.io/idrive/json-ld/idrive-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/idrive-context.jsonld
- group: design
  href: https://artifacts.apis.io/idrive/vocabulary/idrive-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/idrive-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/idrive/data-model/idrive-data-model.yml
  title: ''
  type: DataModel
  url: data-model/idrive-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://security.idrive.com/
- group: auth
  href: https://artifacts.apis.io/idrive/authentication/idrive-authentication.yml
  title: ''
  type: Authentication
  url: authentication/idrive-authentication.yml
- group: auth
  href: https://artifacts.apis.io/idrive/scopes/idrive-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/idrive-scopes.yml
- group: design
  href: https://artifacts.apis.io/idrive/conformance/idrive-conformance.yml
  title: ''
  type: Conformance
  url: conformance/idrive-conformance.yml
- group: agent
  href: https://artifacts.apis.io/idrive/mcp/idrive-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/idrive-mcp.yml
- group: agent
  href: https://artifacts.apis.io/idrive/well-known/idrive-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/idrive-well-known.yml
- group: other
  href: https://artifacts.apis.io/idrive/hosts/idrive-hosts.yml
  title: ''
  type: Hosts
  url: hosts/idrive-hosts.yml
- group: other
  href: https://artifacts.apis.io/idrive/vendors/idrive-vendors.yml
  title: ''
  type: Vendors
  url: vendors/idrive-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.idrive.com/endpoint-backup/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.idrive.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.idrive.com/s3-storage-e2/media
- group: auth
  href: https://artifacts.apis.io/idrive/security/idrive-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/idrive-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/idrive/security/idrive-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/idrive-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.idrive.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.idrive.com/s3-storage-e2/developer-guide
- group: docs
  title: ''
  type: Documentation
  url: https://www.idrive.com/s3-storage-e2/developer-guide
- group: docs
  title: ''
  type: APIReference
  url: https://www.idrive.com/s3-storage-e2/reseller-api
- group: operate
  title: ''
  type: Support
  url: https://www.idrive.com/s3-storage-e2/support
- group: operate
  title: ''
  type: FAQ
  url: https://www.idrive.com/s3-storage-e2/faq
- group: commercial
  title: ''
  type: Pricing
  url: https://www.idrive.com/s3-storage-e2/pricing
- group: start
  title: ''
  type: SignUp
  url: https://console.idrivee2.com/signup
- group: start
  title: ''
  type: Login
  url: https://console.idrivee2.com/signin
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.idrive.com/s3-storage-e2/terms
- group: company
  title: ''
  type: Blog
  url: https://blog.idrive.com/
- group: build
  title: ''
  type: Integrations
  url: https://www.idrive.com/s3-storage-e2/integrations
- group: commercial
  href: https://artifacts.apis.io/idrive/terms/idrive-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/idrive-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/idrive/privacy/idrive-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/idrive-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/idrive/compliance/idrive-compliance.yml
  title: ''
  type: Attestations
  url: compliance/idrive-compliance.yml
- group: other
  href: https://artifacts.apis.io/idrive/eligibility/idrive-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/idrive-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/idrive/ai-preferences/idrive-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/idrive-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/idrive/data-license/idrive-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/idrive-data-license.yml
created: '2026-10-13'
description: IDrive Inc. provides cloud backup and IDrive e2, an S3-compatible object storage service. For developers it publishes the IDrive e2 Reseller API (a REST/JSON API at api.idrivee2.com for managing users, regions, access keys, CNAME whitelabeling and subusers, authenticated with an API key sent in a token header), the S3-compatible storage endpoints themselves, and IDrive e2 MCP, an OAuth-protected hosted Model Context Protocol server at mcp.idrivee2.com/s3 (with a self-hosted option) exposing 65 bucket and object tools to AI clients.
finops:
- has_sources: true
  method: derived
  name: IDrive Finops
  primary_unit: 1 tb
  service_category: ''
  slug: idrive-finops
  template: false
image: https://static.idriveonlinebackup.com/include/images/idrive-image.png
json_schemas:
- name: PostApiResellerV1EditUserResponse
  property_count: 1
  slug: idrive-post-api-reseller-v1-edit-user-response
- name: PostApiResellerV1RemoveAccessKeyResponse
  property_count: 3
  slug: idrive-post-api-reseller-v1-remove-access-key-response
- name: PostApiResellerV1StorageBucketStatsResponse
  property_count: 3
  slug: idrive-post-api-reseller-v1-storage-bucket-stats-response
- name: PostApiResellerV1StorageCnameAddRequest
  property_count: 7
  slug: idrive-post-api-reseller-v1-storage-cname-add-request
- name: PostApiResellerV1StorageCnameResponse
  property_count: 1
  slug: idrive-post-api-reseller-v1-storage-cname-response
- name: PostApiResellerV1StorageCnameUpdateResponse
  property_count: 1
  slug: idrive-post-api-reseller-v1-storage-cname-update-response
- name: PostApiSubusersV1DisableResponse
  property_count: 1
  slug: idrive-post-api-subusers-v1-disable-response
- name: PostApiSubusersV1EnableResponse
  property_count: 1
  slug: idrive-post-api-subusers-v1-enable-response
- name: PostApiSubusersV1InviteCancelResponse
  property_count: 1
  slug: idrive-post-api-subusers-v1-invite-cancel-response
- name: PostApiSubusersV1ListResponse
  property_count: 1
  slug: idrive-post-api-subusers-v1-list-response
- name: PostApiSubusersV1RemoveResponse
  property_count: 1
  slug: idrive-post-api-subusers-v1-remove-response
- name: PutApiSubusersV1CreateAccountResponse
  property_count: 1
  slug: idrive-put-api-subusers-v1-create-account-response
jsonld:
- class_count: 27
  name: Idrive Context
  property_count: 21
  slug: idrive-context
layout: provider
mcp_servers:
- description: IDrive e2 MCP connects IDrive e2 object storage to MCP clients (Claude, Cursor, Codex, ChatGPT, Grok). Hosted endpoint https://mcp.idrivee2.com/s3 is OAuth-protected (RFC 9728 metadata served; anonymo
  name: IDrive MCP Server
  slug: idrive-e2
modified: '2026-10-13'
name: IDrive
nav: Providers
network: true
overview: 'IDrive is listed with 2 APIs on the [APIs.io](https://apis.io/) network: Reseller API and Subusers API. Tagged areas include Company, Object Storage, S3 Compatible, Cloud Storage, and Backup.


  The IDrive catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  IDrive''s developer surface includes authentication, documentation, API reference, support, FAQ, pricing, signup flow, and 30 more developer resources.'
plans:
- name: IDrive Plans
  plan_count: 5
  slug: idrive-plans
- name: IDrive Price Estimates
  plan_count: 0
  slug: idrive-price-estimates
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: IDrive API Rules
  rule_count: 11
  severity_counts:
    error: 9
    hint: 0
    info: 1
    warn: 1
  slug: idrive-rules
scopes:
- name: IDrive Scopes
  scope_count: 3
  slug: idrive-scopes
  summary_line: 3 scopes
score:
  band: developing
  composite: 48.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.79
      facet: regulatory
      mean: 15.1
      score: 40.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.13
  coverage:
    artifact_dirs: 33
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 22.0
    contract_quality: 29.8
    developer_ergonomics: 44.2
    discoverability: 70.0
    operational_transparency: 9.5
  previous_composite: 48.1
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 3
      marker_coverage: 100.0
      total: 3
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/idrive/idrive-2026-11-03T133629.png
security:
- kind: authentication
  name: IDrive Authentication
  slug: idrive-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: IDrive Domain Security
  slug: idrive-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: IDrive Trust Center
  slug: idrive-trust-center
  summary_line: SOC 2, HIPAA, GDPR
slug: idrive
tags:
- Company
- Object Storage
- S3 Compatible
- Cloud Storage
- Backup
- Reseller
- MCP
website: https://www.idrive.com
---
