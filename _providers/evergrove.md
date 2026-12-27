---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 44.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 39
  human_in_the_loop: 1
  name: Evergrove Agentic Access
  operation_count: 56
  slug: evergrove-agentic-access
  summary_line: 56 operations · 39 acting · 1 human-in-the-loop
api_count: 2
apis:
- baseURL: https://agent-api.evergrovelabs.com
  baseurl_source: declared
  description: The Analysis API from Evergrove, for analysis.
  name: Evergrove Analysis API
  slug: evergrove-analysis-api
- baseURL: https://agent-api.evergrovelabs.com
  baseurl_source: declared
  description: The Analysis Result API from Evergrove, for analysis result.
  name: Evergrove Analysis Result API
  slug: evergrove-analysis-result-api
- baseURL: https://agent-api.evergrovelabs.com
  baseurl_source: declared
  description: The Annotations API from Evergrove, for annotations.
  name: Evergrove Annotations API
  slug: evergrove-annotations-api
- baseURL: https://agent-api.evergrovelabs.com
  baseurl_source: declared
  description: The Annotations By Analysis Result Id API from Evergrove, for annotations by analysis result id.
  name: Evergrove Annotations By Analysis Result Id API
  slug: evergrove-annotations-by-analysis-result-id-api
- baseURL: https://agent-api.evergrovelabs.com
  baseurl_source: declared
  description: The Callback API from Evergrove, for callback.
  name: Evergrove Callback API
  slug: evergrove-callback-api
- baseURL: https://agent-api.evergrovelabs.com
  baseurl_source: declared
  description: The Error Categories API from Evergrove, for error categories.
  name: Evergrove Error Categories API
  slug: evergrove-error-categories-api
- baseURL: https://agent-api.evergrovelabs.com
  baseurl_source: declared
  description: The Health API from Evergrove, for health.
  name: Evergrove Health API
  slug: evergrove-health-api
- baseURL: https://agent-api.evergrovelabs.com
  baseurl_source: declared
  description: The Manual Call Batches API from Evergrove, for manual call batches.
  name: Evergrove Manual Call Batches API
  slug: evergrove-manual-call-batches-api
- baseURL: https://agent-api.evergrovelabs.com
  baseurl_source: declared
  description: The Metrics API from Evergrove, for metrics.
  name: Evergrove Metrics API
  slug: evergrove-metrics-api
- baseURL: https://agent-api.evergrovelabs.com
  baseurl_source: declared
  description: The Presigned Download Url API from Evergrove, for presigned download url.
  name: Evergrove Presigned Download Url API
  slug: evergrove-presigned-download-url-api
- baseURL: https://agent-api.evergrovelabs.com
  baseurl_source: declared
  description: The Presigned Upload Url API from Evergrove, for presigned upload url.
  name: Evergrove Presigned Upload Url API
  slug: evergrove-presigned-upload-url-api
- baseURL: https://agent-api.evergrovelabs.com
  baseurl_source: declared
  description: The Process API from Evergrove, for process.
  name: Evergrove Process API
  slug: evergrove-process-api
- baseURL: https://agent-api.evergrovelabs.com
  baseurl_source: declared
  description: The Recordings API from Evergrove, for recordings.
  name: Evergrove Recordings API
  slug: evergrove-recordings-api
- baseURL: https://agent-api.evergrovelabs.com
  baseurl_source: declared
  description: The Retry API from Evergrove, for retry.
  name: Evergrove Retry API
  slug: evergrove-retry-api
- baseURL: https://agent-api.evergrovelabs.com
  baseurl_source: declared
  description: The scheduler API from Evergrove, for scheduler.
  name: Evergrove Scheduler API
  slug: evergrove-scheduler-api
- baseURL: https://agent-api.evergrovelabs.com
  baseurl_source: declared
  description: The Tasks API from Evergrove, for tasks.
  name: Evergrove Tasks API
  slug: evergrove-tasks-api
- baseURL: https://agent-api.evergrovelabs.com
  baseurl_source: declared
  description: The Transcripts API from Evergrove, for transcripts.
  name: Evergrove Transcripts API
  slug: evergrove-transcripts-api
- baseURL: https://agent-api.evergrovelabs.com
  baseurl_source: declared
  description: The Webhooks API from Evergrove, for webhooks.
  name: Evergrove Webhooks API
  slug: evergrove-webhooks-api
artifact_total: 34
common:
- group: agent
  href: https://artifacts.apis.io/evergrove/agentic-access/evergrove-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/evergrove-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/evergrove/rules/evergrove-rules.yml
  title: ''
  type: Spectral
  url: rules/evergrove-rules.yml
- group: design
  href: https://artifacts.apis.io/evergrove/json-ld/evergrove-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/evergrove-context.jsonld
- group: design
  href: https://artifacts.apis.io/evergrove/vocabulary/evergrove-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/evergrove-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/evergrove/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/evergrove/data-model/evergrove-data-model.yml
  title: ''
  type: DataModel
  url: data-model/evergrove-data-model.yml
- group: design
  href: https://artifacts.apis.io/evergrove/conventions/evergrove-conventions.yml
  title: ''
  type: Conventions
  url: conventions/evergrove-conventions.yml
- group: start
  href: https://artifacts.apis.io/evergrove/sandbox/evergrove-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/evergrove-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/evergrove/lifecycle/evergrove-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/evergrove-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/evergrove/lifecycle/evergrove-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/evergrove-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/evergrove/errors/evergrove-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/evergrove-error-codes.yml
- group: design
  href: https://artifacts.apis.io/evergrove/errors/evergrove-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/evergrove-problem-types.yml
- group: design
  href: https://artifacts.apis.io/evergrove/conformance/evergrove-conformance.yml
  title: ''
  type: Conformance
  url: conformance/evergrove-conformance.yml
- group: other
  href: https://artifacts.apis.io/evergrove/overlays/evergrove-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/evergrove-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/evergrove/llms/evergrove-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/evergrove-llms.txt
- group: agent
  href: https://artifacts.apis.io/evergrove/well-known/evergrove-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/evergrove-well-known.yml
- group: other
  href: https://artifacts.apis.io/evergrove/hosts/evergrove-hosts.yml
  title: ''
  type: Hosts
  url: hosts/evergrove-hosts.yml
- group: build
  href: https://artifacts.apis.io/evergrove/integrations/evergrove-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/evergrove-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/evergrove/vendors/evergrove-vendors.yml
  title: ''
  type: Vendors
  url: vendors/evergrove-vendors.yml
- group: auth
  href: https://artifacts.apis.io/evergrove/authentication/evergrove-authentication.yml
  title: ''
  type: Authentication
  url: authentication/evergrove-authentication.yml
- group: auth
  href: https://artifacts.apis.io/evergrove/security/evergrove-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/evergrove-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.evergrovelabs.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.evergrovelabs.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.evergrovelabs.com/api-reference-o5bl0
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.evergrovelabs.com/getting-started-jptev
- group: agent
  title: ''
  type: LLMsTxt
  url: https://docs.evergrovelabs.com/llms.txt
- group: operate
  title: ''
  type: StatusPage
  url: https://status.evergrovelabs.com/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.evergrovelabs.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.evergrovelabs.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.evergrovelabs.com/sms-terms
- group: operate
  title: ''
  type: Support
  url: mailto:founders@evergrovelabs.com
created: '2026-12-15'
description: Evergrove (legal entity Nony AI Inc. dba Evergrove, also styled Evergrove Labs; Y Combinator-backed) builds an AI contact center for workers' compensation, with purpose-built AI agents for managed care organizations, TPAs, specialist provider networks, ancillary care managers, provider facilities and investigation firms. Its agents handle intake, scheduling, provider follow-up, records and billing workflows across phone, SMS, fax and email. Developers integrate through the Evergrove Labs API, which lets customers submit batches of outbound confirmation calls as call jobs, track each scheduled request, cancel scheduled requests and interpret call outcomes, authenticated with a bearer API key.
image: https://www.evergrovelabs.com/favicon.png
json_schemas:
- name: AnalysisResultsSearchRequest
  property_count: 11
  slug: evergrove-analysis-results-search-request
- name: CallEntity
  property_count: 13
  slug: evergrove-call-entity
- name: CallJobStatusResponse
  property_count: 10
  slug: evergrove-call-job-status-response
- name: EntityBatchManualReleaseResponse
  property_count: 9
  slug: evergrove-entity-batch-manual-release-response
- name: ScheduledRequest
  property_count: 10
  slug: evergrove-scheduled-request
- name: TranscriptTimeoutRecoveryResponse
  property_count: 10
  slug: evergrove-transcript-timeout-recovery-response
jsonld:
- class_count: 86
  name: Evergrove Context
  property_count: 191
  slug: evergrove-context
layout: provider
modified: '2026-12-16'
name: Evergrove
nav: Providers
network: true
overview: 'Evergrove publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Analysis API, Analysis Result API, Annotations API, and 15 more. Tagged areas include Company, Artificial Intelligence, AI Agents, Contact Center, and Workers Compensation.


  The Evergrove catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Evergrove''s developer surface includes sandbox, authentication, documentation, API reference, getting-started guide, support, and 25 more developer resources.'
plans:
- name: Evergrove Plans Pricing
  plan_count: 0
  slug: evergrove-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 0
  name: Evergrove Rate Limits
  slug: evergrove-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Evergrove API Rules
  rule_count: 45
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 8
  slug: evergrove-rules
score:
  band: developing
  composite: 48.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.85
      facet: regulatory
      mean: 16.6
      score: 22.3
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 45.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.91
  coverage:
    artifact_dirs: 27
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -2.5
  facets:
    access_clarity: 23.4
    contract_governance: 22.0
    contract_quality: 69.7
    developer_ergonomics: 52.9
    discoverability: 73.2
    operational_transparency: 21.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 51.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 18
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 22.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
security:
- kind: authentication
  name: Evergrove Authentication
  slug: evergrove-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: Evergrove Domain Security
  slug: evergrove-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: evergrove-cancel-scheduled-request
  slug: evergrove-cancel-scheduled-request
  url: https://artifacts.apis.io/evergrove/skills/evergrove-cancel-scheduled-request.md
- name: evergrove-submit-and-track-call-job
  slug: evergrove-submit-and-track-call-job
  url: https://artifacts.apis.io/evergrove/skills/evergrove-submit-and-track-call-job.md
- name: evergrove-track-specific-calls
  slug: evergrove-track-specific-calls
  url: https://artifacts.apis.io/evergrove/skills/evergrove-track-specific-calls.md
slug: evergrove
tags:
- Company
- Artificial Intelligence
- AI Agents
- Contact Center
- Workers Compensation
- Insurance
- Healthcare
- Voice
- Outbound Calling
- Y Combinator
website: https://www.evergrovelabs.com/
---
