---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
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
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: GraphQL API and Developer Tools wrapper for non-personal data tasks such as creating data silos, account management, and other configuration operations on the Transcend platform.
  name: Transcend GraphQL API
  slug: transcend-graphql-api
- description: Official command line interface for Transcend, distributed on npm as @transcend-io/cli. Supports schema sync, transcend.yml-based data map definitions, and a wide range of platform operations. Default
  name: Transcend CLI
  slug: transcend-cli
- description: Model Context Protocol servers published under @transcend-io/* so AI agents can manage Transcend privacy operations. Includes per-domain servers for admin, assessments, consent, data discovery, DSR, i
  name: Transcend MCP Servers
  slug: transcend-mcp
- baseURL: https://api.transcend.io
  baseurl_source: declared
  description: Client-side consent sync used by the Consent Manager.
  name: Transcend Consent API
  slug: transcend-io-consent-api
- baseURL: https://api.transcend.io
  baseurl_source: declared
  description: Stream files, push datapoints, and respond to access, erasure, opt-in, and opt-out requests.
  name: Transcend Custom Integration API
  slug: transcend-io-custom-integration-api
- baseURL: https://api.transcend.io
  baseurl_source: declared
  description: Submit, poll, and download data subject requests.
  name: Transcend Data Subject Request API
  slug: transcend-io-data-subject-request-api
- baseURL: https://api.transcend.io
  baseurl_source: declared
  description: Text classification and Named Entity Recognition for unstructured data discovery.
  name: Transcend LLM Classifier API
  slug: transcend-io-llm-classifier-api
- baseURL: https://api.transcend.io
  baseurl_source: declared
  description: Server-side preference store CRUD and query operations.
  name: Transcend Preferences API
  slug: transcend-io-preferences-api
- baseURL: https://api.transcend.io
  baseurl_source: declared
  description: Enrich identifiers before downstream DSR processing.
  name: Transcend Preflight API
  slug: transcend-io-preflight-api
- baseURL: https://api.transcend.io
  baseurl_source: declared
  description: Public JWT signing keys exposed by the Sombra gateway.
  name: Transcend Public Keys API
  slug: transcend-io-public-keys-api
- baseURL: https://api.transcend.io
  baseurl_source: declared
  description: The Transcend API API from Transcend — 0 operation(s) for transcend api.
  name: Transcend API
  slug: transcend-io-transcend-api-api
artifact_total: 43
collections:
- collection_type: open
  name: Transcend Consent API
  slug: open-transcend-io-consent-api
- collection_type: open
  name: Transcend Custom Integration API
  slug: open-transcend-io-custom-integration-api
- collection_type: open
  name: Transcend Data Subject Request API
  slug: open-transcend-io-data-subject-request-api
- collection_type: open
  name: Transcend LLM Classifier API
  slug: open-transcend-io-llm-classifier-api
- collection_type: open
  name: Transcend Preferences API
  slug: open-transcend-io-preferences-api
- collection_type: open
  name: Transcend Preflight API
  slug: open-transcend-io-preflight-api
- collection_type: open
  name: Transcend Public Keys API
  slug: open-transcend-io-public-keys-api
- collection_type: open
  name: Transcend Transcend API API
  slug: open-transcend-io-transcend-api-api
common:
- group: commercial
  href: https://artifacts.apis.io/transcend-io/plans/transcend-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/transcend-io-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/transcend-io/rate-limits/transcend-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/transcend-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/transcend-io/finops/transcend-io-finops.yml
  title: ''
  type: FinOps
  url: finops/transcend-io-finops.yml
- group: other
  href: https://artifacts.apis.io/transcend-io/capabilities/transcend-io-capability-edges.yml
  title: Transcend Business Capability Map
  type: CapabilityMap
  url: capabilities/transcend-io-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/transcend-io/cli/issues
- group: auth
  href: https://artifacts.apis.io/transcend-io/security/transcend-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/transcend-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/transcend-io/security/transcend-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/transcend-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/transcend-io/security/transcend-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/transcend-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://transcend.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.transcend.io/docs
- group: docs
  title: ''
  type: OpenAPI
  url: https://docs.transcend.io/api/oas.json
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/transcend-io
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/transcend-io
- group: operate
  title: ''
  type: Status
  url: https://status.transcend.io
- group: start
  title: ''
  type: Signup
  url: https://app.transcend.io/login
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.transcend.io/llms.txt
- group: build
  title: Transcend CLI
  type: CLI
  url: https://github.com/transcend-io/tools/tree/main/packages/cli
- group: build
  title: Transcend Node.js SDK
  type: SDKs
  url: https://github.com/transcend-io/tools/tree/main/packages/sdk
- group: build
  title: Developer Tools Monorepo
  type: Tools
  url: https://github.com/transcend-io/tools
- group: build
  title: Transcend MCP (meta package)
  type: Tools
  url: https://github.com/transcend-io/tools/tree/main/packages/mcp/mcp
- group: build
  title: Terraform Provider for Transcend
  type: Tools
  url: https://github.com/transcend-io/terraform-provider-transcend
- group: build
  title: Terraform Module - AWS Sombra
  type: Tools
  url: https://github.com/transcend-io/terraform-aws-sombra
- group: build
  title: Helm Charts
  type: Tools
  url: https://github.com/transcend-io/helm-charts
- group: build
  title: Consent Manager UI
  type: Tools
  url: https://github.com/transcend-io/consent-manager-ui
- group: build
  title: Consent Manager iOS SDK
  type: Tools
  url: https://github.com/transcend-io/Transcend-spm-sdk
- group: build
  title: Integration Examples
  type: CodeExamples
  url: https://github.com/transcend-io/examples
- group: commercial
  title: ''
  type: PrivacyTypes
  url: https://github.com/transcend-io/tools/tree/main/packages/privacy-types
- group: operate
  title: ''
  type: PressReleases
  url: https://transcend.io/press
- group: company
  title: ''
  type: Blog
  url: https://transcend.io/blog
- group: auth
  title: ''
  type: Security
  url: https://transcend.io/security
- group: commercial
  title: ''
  type: Pricing
  url: https://transcend.io/pricing
- group: other
  title: ''
  type: Customers
  url: https://transcend.io/customers
- group: other
  href: https://artifacts.apis.io/transcend-io/compliance/transcend-io-compliance.yml
  title: ''
  type: Attestations
  url: compliance/transcend-io-compliance.yml
created: '2026-05-23'
description: Transcend is a privacy and data permissioning platform that helps enterprises decide in real time whether customer data can be used for a given purpose. The platform spans data discovery and inventory, data subject request automation, consent and preference management, privacy assessments, and an AI governance layer that enforces policies at the source. Transcend's Sombra security gateway runs inside customer environments so Transcend itself never accesses customer data or API keys. Developers integrate via a REST API documented with OpenAPI, a GraphQL API for non-personal data and configuration tasks, an official CLI distributed on npm, and a transcend.yml configuration file that lets teams manage their data map as code. The platform serves AI, consumer, healthcare, fintech, media, and B2B enterprises.
examples:
- key_count: 3
  name: Transcend Classify Text Example
  slug: transcend-classify-text-example
- key_count: 3
  name: Transcend Consent Sync Example
  slug: transcend-consent-sync-example
- key_count: 3
  name: Transcend Data Silo Example
  slug: transcend-data-silo-example
- key_count: 3
  name: Transcend Enrich Identifiers Example
  slug: transcend-enrich-identifiers-example
- key_count: 3
  name: Transcend Get Dsr Example
  slug: transcend-get-dsr-example
- key_count: 3
  name: Transcend Submit Dsr Example
  slug: transcend-submit-dsr-example
- key_count: 3
  name: Transcend Upsert Preferences Example
  slug: transcend-upsert-preferences-example
- key_count: 2
  name: Transcend Webhook Dsr Job Example
  slug: transcend-webhook-dsr-job-example
finops:
- has_sources: true
  method: derived
  name: Transcend Finops
  primary_unit: ''
  service_category: ''
  slug: transcend-io-finops
  template: true
graphqls:
- description: GraphQL API and Developer Tools wrapper for non-personal data tasks such as creating data silos, account management, and other configuration operations on the Transcend platform.
  name: Transcend GraphQL API
  slug: transcend-io-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/transcend-io.png
json_schemas:
- name: Classification
  property_count: 2
  slug: transcend-classification
- name: DataSilo
  property_count: 7
  slug: transcend-data-silo
- name: DataSubjectRequest
  property_count: 8
  slug: transcend-data-subject-request
- name: PreferenceRecord
  property_count: 5
  slug: transcend-preference-record
json_structures:
- name: Transcend Data Subject Request Structure
  property_count: 0
  slug: transcend-data-subject-request-structure
- name: Transcend Preference Record Structure
  property_count: 0
  slug: transcend-preference-record-structure
jsonld:
- class_count: 27
  name: Transcend Io Context
  property_count: 0
  slug: transcend-io-context
layout: provider
modified: '2026-09-16'
name: Transcend
nav: Providers
network: true
overview: 'Transcend publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Consent API, Custom Integration API, Data Subject Request API, and 8 more. Tagged areas include Transcend, Privacy, Data Governance, Consent, and Preference Management.


  The Transcend catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Transcend''s developer surface includes documentation, status page, signup flow, CLI, tooling, code examples, engineering blog, and 26 more developer resources.'
plans:
- name: Transcend Plans Pricing
  plan_count: 0
  slug: transcend-io-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 3
  name: Transcend Rate Limits
  slug: transcend-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Transcend — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: transcend-io-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: Transcend — transcend rules
  rule_count: 10
  severity_counts:
    error: 4
    hint: 0
    info: 0
    warn: 6
  slug: transcend-rules
score:
  band: developing
  composite: 41.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.13
      facet: regulatory
      mean: 15.1
      score: 22.6
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 39.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.69
  coverage:
    artifact_dirs: 27
    catalog_earned: 56.5
    catalog_earned_first_party: 0.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 13.6
    contract_quality: 62.2
    developer_ergonomics: 27.9
    discoverability: 66.1
    operational_transparency: 28.6
  previous_composite: 41.7
  provenance:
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
    score: 22.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/transcend-io/transcend-io-2026-06-20T195548.png
security:
- kind: domain-security
  name: Transcend Domain Security
  slug: transcend-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Transcend Vulnerability Disclosure
  slug: transcend-io-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Transcend Trust Center
  slug: transcend-io-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: transcend-io
tags:
- Transcend
- Privacy
- Data Governance
- Consent
- Preference Management
- DSR
- Data Inventory
- AI Governance
- GDPR
- CCPA
- Compliance
- Webhook
- GraphQL
- MCP
- SDK
- Terraform
- Helm
website: https://transcend.io/
---
