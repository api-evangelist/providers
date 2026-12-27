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
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
    idempotency: documented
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
    pagination_ratio: na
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
  score: 25.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.filesokay.com
  baseurl_source: declared
  description: FilesOkay API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-10); not the provider's own document.
  name: FilesOkay API
  slug: filesokay-com-api
artifact_total: 14
asyncapis:
- description: ''
  name: Filesokay Com Webhooks
  slug: filesokay-com-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/filesokay-com/plans/filesokay-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/filesokay-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/filesokay-com/rules/filesokay-com-rules.yml
  title: ''
  type: Spectral
  url: rules/filesokay-com-rules.yml
- group: design
  href: https://artifacts.apis.io/filesokay-com/json-ld/filesokay-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/filesokay-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/filesokay-com/vocabulary/filesokay-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/filesokay-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/filesokay-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/filesokay-com/asyncapi/filesokay-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/filesokay-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/filesokay-com/data-model/filesokay-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/filesokay-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/filesokay-com/conventions/filesokay-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/filesokay-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/filesokay-com/conventions/filesokay-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/filesokay-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/filesokay-com/authentication/filesokay-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/filesokay-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/filesokay-com/conformance/filesokay-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/filesokay-com-conformance.yml
- group: auth
  href: https://artifacts.apis.io/filesokay-com/well-known/filesokay-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/filesokay-com-security.txt
- group: agent
  href: https://artifacts.apis.io/filesokay-com/well-known/filesokay-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/filesokay-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/filesokay-com/hosts/filesokay-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/filesokay-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/filesokay-com/vendors/filesokay-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/filesokay-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://filesokay.com/en/terms-of-service
- group: auth
  title: ''
  type: Security
  url: https://filesokay.com/en/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://filesokay.com/en/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://filesokay.com/en/pricing
- group: start
  title: ''
  type: Login
  url: https://filesokay.com/en/log-in
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/filesokay
- group: start
  title: ''
  type: GettingStarted
  url: https://filesokay.com/en/docs/quickstart
- group: auth
  href: https://artifacts.apis.io/filesokay-com/security/filesokay-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/filesokay-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/filesokay-com/security/filesokay-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/filesokay-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://filesokay.com
- group: docs
  title: ''
  type: Documentation
  url: https://filesokay.com/en/docs
coverage:
  checked: '2026-12-10'
  detail: Docs are served as a JavaScript application; the OpenAPI spec is only reachable via a direct JSON endpoint.
  evidence:
  - status: 200
    url: https://filesokay.com/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-09'
description: FilesOkay provides a suite of file conversion and compression tools accessible via a REST API and a remote MCP. The platform offers video, audio, document, and image processing, with features like format conversion, compression, and encryption. Users can integrate these capabilities into their applications or workflows, leveraging scalable cloud resources and GPU acceleration. The service emphasizes privacy, GDPR compliance, and automatic deletion of files after processing.
image: https://filesokay.com/og/default.png
json_schemas:
- name: GetV1FilesIdResponse
  property_count: 11
  slug: filesokay-com-get-v1-files-id-response
- name: GetV1JobsIdResponse
  property_count: 11
  slug: filesokay-com-get-v1-jobs-id-response
- name: GetV1JobsResponse
  property_count: 11
  slug: filesokay-com-get-v1-jobs-response
- name: GetV1UploadsIdResponse
  property_count: 9
  slug: filesokay-com-get-v1-uploads-id-response
- name: PostV1JobsResponse
  property_count: 9
  slug: filesokay-com-post-v1-jobs-response
- name: PostV1UploadsIdCompleteResponse
  property_count: 14
  slug: filesokay-com-post-v1-uploads-id-complete-response
jsonld:
- class_count: 11
  name: Filesokay Com Context
  property_count: 32
  slug: filesokay-com-context
layout: provider
modified: '2026-12-09'
name: FilesOkay
nav: Providers
network: true
overview: 'FilesOkay is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include File Conversion, Compression, Video Processing, and Cloud.


  The FilesOkay catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  FilesOkay''s developer surface includes authentication, pricing, getting-started guide, documentation, and 22 more developer resources.'
plans:
- name: FilesOkay Plans Pricing
  plan_count: 3
  slug: filesokay-com-plans-pricing
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: FilesOkay API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: filesokay-com-rules
score:
  band: developing
  composite: 44.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    base: 42.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.86
  coverage:
    artifact_dirs: 20
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 34.2
    developer_ergonomics: 38.8
    discoverability: 67.9
    operational_transparency: 21.4
  previous_composite: 44.9
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: FilesOkay Authentication
  slug: filesokay-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: FilesOkay Domain Security
  slug: filesokay-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: FilesOkay Vulnerability Disclosure
  slug: filesokay-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: filesokay-com
tags:
- File Conversion
- Compression
- Video Processing
- Cloud
website: https://filesokay.com
---
