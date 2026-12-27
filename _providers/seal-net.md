---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    auth_clarity: false
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 36
  human_in_the_loop: 6
  name: SEAL Agentic Access
  operation_count: 53
  slug: seal-net-agentic-access
  summary_line: 53 operations · 36 acting · 6 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.seal.net
  baseurl_source: declared
  description: The abuse API from SEAL — 4 operation(s) for abuse.
  name: SEAL Abuse API
  slug: seal-net-abuse-api
- baseURL: https://api.seal.net
  baseurl_source: declared
  description: The billing API from SEAL — 1 operation(s) for billing.
  name: SEAL Billing API
  slug: seal-net-billing-api
- baseURL: https://api.seal.net
  baseurl_source: declared
  description: The clients API from SEAL — 1 operation(s) for clients.
  name: SEAL Clients API
  slug: seal-net-clients-api
- baseURL: https://api.seal.net
  baseurl_source: declared
  description: The intake API from SEAL — 9 operation(s) for intake.
  name: SEAL Intake API
  slug: seal-net-intake-api
- baseURL: https://api.seal.net
  baseurl_source: declared
  description: The lease API from SEAL — 3 operation(s) for lease.
  name: SEAL Lease API
  slug: seal-net-lease-api
- baseURL: https://api.seal.net
  baseurl_source: declared
  description: The letters API from SEAL — 1 operation(s) for letters.
  name: SEAL Letters API
  slug: seal-net-letters-api
- baseURL: https://api.seal.net
  baseurl_source: declared
  description: The seal API from SEAL — 18 operation(s) for seal.
  name: SEAL Seal API
  slug: seal-net-seal-api
- baseURL: https://api.seal.net
  baseurl_source: declared
  description: The upload API from SEAL — 8 operation(s) for upload.
  name: SEAL Upload API
  slug: seal-net-upload-api
artifact_total: 32
common:
- group: agent
  href: https://artifacts.apis.io/seal-net/agentic-access/seal-net-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/seal-net-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/seal-net/plans/seal-net-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/seal-net-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/seal-net/rules/seal-net-rules.yml
  title: ''
  type: Spectral
  url: rules/seal-net-rules.yml
- group: design
  href: https://artifacts.apis.io/seal-net/json-ld/seal-net-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/seal-net-context.jsonld
- group: design
  href: https://artifacts.apis.io/seal-net/vocabulary/seal-net-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/seal-net-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/seal-net/data-model/seal-net-data-model.yml
  title: ''
  type: DataModel
  url: data-model/seal-net-data-model.yml
- group: build
  href: https://artifacts.apis.io/seal-net/cli/seal-net-cli.yml
  title: ''
  type: CLI
  url: cli/seal-net-cli.yml
- group: design
  href: https://artifacts.apis.io/seal-net/errors/seal-net-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/seal-net-problem-types.yml
- group: design
  href: https://artifacts.apis.io/seal-net/conformance/seal-net-conformance.yml
  title: ''
  type: Conformance
  url: conformance/seal-net-conformance.yml
- group: agent
  href: https://artifacts.apis.io/seal-net/llms/seal-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/seal-net-llms.txt
- group: other
  href: https://artifacts.apis.io/seal-net/hosts/seal-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/seal-net-hosts.yml
- group: other
  href: https://artifacts.apis.io/seal-net/vendors/seal-net-vendors.yml
  title: ''
  type: Vendors
  url: vendors/seal-net-vendors.yml
- group: build
  href: https://artifacts.apis.io/seal-net/packages/seal-net-packages.yml
  title: ''
  type: Packages
  url: packages/seal-net-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://seal.net/legal/terms
- group: auth
  title: ''
  type: Security
  url: https://seal.net/legal/security
- group: build
  title: ''
  type: SDKs
  url: https://seal.net/sdk
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://seal.net/legal/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://seal.net/pricing
- group: build
  title: ''
  type: Postman
  url: https://god.gw.postman.com/run-collection/6ae44e8a01607bf8465e4bbe?action=collection%2Ffork&source=rip_markdown&collection-url=entityId%3D6ae44e8a01607bf8465e4bbe%26entityType%3Dcollection%26workspaceId%3D177729f7-ec2f-49fb-814a-b8f419024539
- group: operate
  title: ''
  type: ChangeLog
  url: https://seal.net/changelog
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.seal.net
- group: auth
  href: https://artifacts.apis.io/seal-net/security/seal-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/seal-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://seal.net
- group: docs
  title: ''
  type: Documentation
  url: https://seal.net/docs/api
created: '2026-12-06'
description: SEAL provides a web-based service for secure, client‑side encrypted file and secret transfer. Users upload files that are encrypted in the browser with AES‑256‑GCM, receive a shareable link that can expire, require a password, or be bound to a signed NDA. Every download is logged in a tamper‑evident access log. The platform operates without accounts, using a capability token for one‑time operations. It targets individuals, teams, and AI agents needing verifiable, privacy‑preserving data handoff.
image: https://seal.net/_next/static/media/home.3_6tq3gsa8hho.jpg
json_schemas:
- name: CheckoutRequest
  property_count: 2
  slug: seal-net-checkout-request
- name: CheckoutResponse
  property_count: 1
  slug: seal-net-checkout-response
- name: ClientsContract
  property_count: 4
  slug: seal-net-clients-contract
- name: ConfirmUploadResponse
  property_count: 7
  slug: seal-net-confirm-upload-response
- name: IntakeCreate
  property_count: 9
  slug: seal-net-intake-create
- name: IntakeView
  property_count: 13
  slug: seal-net-intake-view
- name: LeaseCreate
  property_count: 2
  slug: seal-net-lease-create
- name: LeaseStatusQuery
  property_count: 1
  slug: seal-net-lease-status-query
- name: LeaseStatuses
  property_count: 2
  slug: seal-net-lease-statuses
- name: LeaseView
  property_count: 3
  slug: seal-net-lease-view
- name: MultipartCompleteRequest
  property_count: 3
  slug: seal-net-multipart-complete-request
- name: MultipartInitRequest
  property_count: 5
  slug: seal-net-multipart-init-request
- name: MultipartStatusResponse
  property_count: 10
  slug: seal-net-multipart-status-response
- name: ReviewView
  property_count: 16
  slug: seal-net-review-view
- name: SealCreate
  property_count: 11
  slug: seal-net-seal-create
- name: SealPublicMeta
  property_count: 14
  slug: seal-net-seal-public-meta
- name: SealResponse
  property_count: 12
  slug: seal-net-seal-response
- name: UploadInitiateRequest
  property_count: 4
  slug: seal-net-upload-initiate-request
- name: UploadStatusResponse
  property_count: 6
  slug: seal-net-upload-status-response
jsonld:
- class_count: 63
  name: Seal Net Context
  property_count: 150
  slug: seal-net-context
layout: provider
modified: '2026-12-06'
name: SEAL
nav: Providers
network: true
overview: 'SEAL publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Abuse API, Billing API, Clients API, and 5 more. Tagged areas include File Transfer, Encrypted Sharing, AI Agents, Secure Document Sharing, and CLI.


  The SEAL catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SEAL''s developer surface includes CLI, pricing, changelog, documentation, and 20 more developer resources.'
plans:
- name: SEAL Plans Pricing
  plan_count: 4
  slug: seal-net-plans-pricing
random_paper: 33
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: SEAL API Rules
  rule_count: 45
  severity_counts:
    error: 34
    hint: 0
    info: 2
    warn: 9
  slug: seal-net-rules
score:
  band: developing
  composite: 49.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 45.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.61
  coverage:
    artifact_dirs: 21
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 58.2
    developer_ergonomics: 39.5
    discoverability: 73.2
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 49.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
security:
- kind: domain-security
  name: SEAL Domain Security
  slug: seal-net-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: seal-net
tags:
- File Transfer
- Encrypted Sharing
- AI Agents
- Secure Document Sharing
- CLI
- SDK
website: https://seal.net
---
