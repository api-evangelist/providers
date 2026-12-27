---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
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
  score: 34.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for Uptiq's platform, documented at the developer portal.
  name: Uptiq Platform API
  slug: uptiq-platform-api
- baseURL: https://api-docai-uat.uptiq.ai
  baseurl_source: declared
  description: Uptiq API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-25); not the provider's own document.
  name: Uptiq API
  slug: uptiq-api
artifact_total: 13
asyncapis:
- description: ''
  name: Uptiq Webhooks
  slug: uptiq-webhooks
common:
- group: design
  href: https://artifacts.apis.io/uptiq/rules/uptiq-rules.yml
  title: ''
  type: Spectral
  url: rules/uptiq-rules.yml
- group: design
  href: https://artifacts.apis.io/uptiq/json-ld/uptiq-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/uptiq-context.jsonld
- group: design
  href: https://artifacts.apis.io/uptiq/vocabulary/uptiq-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/uptiq-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/uptiq/asyncapi/uptiq-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/uptiq-webhooks.yml
- group: design
  href: https://artifacts.apis.io/uptiq/data-model/uptiq-data-model.yml
  title: ''
  type: DataModel
  url: data-model/uptiq-data-model.yml
- group: operate
  href: https://artifacts.apis.io/uptiq/changelog/uptiq-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/uptiq-changelog.yml
- group: auth
  href: https://artifacts.apis.io/uptiq/authentication/uptiq-authentication.yml
  title: ''
  type: Authentication
  url: authentication/uptiq-authentication.yml
- group: design
  href: https://artifacts.apis.io/uptiq/conformance/uptiq-conformance.yml
  title: ''
  type: Conformance
  url: conformance/uptiq-conformance.yml
- group: agent
  href: https://artifacts.apis.io/uptiq/llms/uptiq-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/uptiq-llms.txt
- group: agent
  href: https://artifacts.apis.io/uptiq/well-known/uptiq-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/uptiq-well-known.yml
- group: other
  href: https://artifacts.apis.io/uptiq/hosts/uptiq-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/uptiq-hosts.yml
- group: other
  href: https://artifacts.apis.io/uptiq/vendors/uptiq-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/uptiq-vendors.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.uptiq.ai/platform/release-notes/2026
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.uptiq.ai/academy/tier-1-foundation/m02-sandbox-setup-console-control-center
- group: auth
  href: https://artifacts.apis.io/uptiq/security/uptiq-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/uptiq-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://uptiq.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://uptiq.ai/products/platform/developers
- group: docs
  title: ''
  type: Documentation
  url: https://docs.uptiq.ai/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.uptiq.ai/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://uptiq.ai/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://uptiq.ai/terms-conditions
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.uptiq.ai/
- group: company
  title: ''
  type: Blog
  url: https://uptiq.ai/blogs
coverage:
  detail: Documentation is publicly available but no machine‑readable API spec was found after exhaustive probing.
  evidence:
  - status: 200
    url: https://docs.uptiq.ai/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-24'
description: Uptiq provides an AI‑native originations platform that helps financial institutions accelerate onboarding, credit, and risk decisions. Leveraging modular, governed AI agents, the platform offers solutions for loan origination, compliance, and customer engagement across banks, credit unions, and fintech SaaS providers. With a focus on transparency and governance, Uptiq enables secure, scalable AI integration for lending, risk assessment, and operational automation.
json_schemas:
- name: GetDocumentSupportedFileTypesResponse
  property_count: 3
  slug: uptiq-get-document-supported-file-types-response
- name: PostClassifyBulkRequest
  property_count: 8
  slug: uptiq-post-classify-bulk-request
- name: PostExtractBulkResponse
  property_count: 3
  slug: uptiq-post-extract-bulk-response
- name: PostGenerateRequest
  property_count: 5
  slug: uptiq-post-generate-request
- name: PostGenerateSyncRequest
  property_count: 5
  slug: uptiq-post-generate-sync-request
- name: PostGenerateSyncResponse
  property_count: 3
  slug: uptiq-post-generate-sync-response
jsonld:
- class_count: 14
  name: Uptiq Context
  property_count: 16
  slug: uptiq-context
layout: provider
modified: '2026-12-24'
name: Uptiq
nav: Providers
network: true
overview: 'Uptiq is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Fintech, Lending, and Platform.


  The Uptiq catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Uptiq''s developer surface includes changelog, authentication, getting-started guide, documentation, engineering blog, and 18 more developer resources.'
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Uptiq API Rules
  rule_count: 46
  severity_counts:
    error: 43
    hint: 0
    info: 2
    warn: 1
  slug: uptiq-rules
score:
  band: thin
  composite: 36.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.46
      facet: regulatory
      mean: 15.1
      score: 24.8
      weight: 0.15
    base: 35.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.88
  coverage:
    artifact_dirs: 19
    catalog_earned: 55.8
    catalog_earned_first_party: 0.0
    catalog_gap: 59.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 23.4
    contract_governance: 22.0
    contract_quality: 34.2
    developer_ergonomics: 44.2
    discoverability: 60.7
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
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
    score: 24.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Uptiq Authentication
  slug: uptiq-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Uptiq Domain Security
  slug: uptiq-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: uptiq
tags:
- Company
- Artificial Intelligence
- Fintech
- Lending
- Platform
website: https://uptiq.ai
---
