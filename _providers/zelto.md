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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 23
  human_in_the_loop: 0
  name: Zelto Agentic Access
  operation_count: 49
  slug: zelto-agentic-access
  summary_line: 49 operations · 23 acting
api_count: 1
apis:
- baseURL: https://api.zelto.ai
  baseurl_source: declared
  description: The Action checks API from Zelto — 1 operation(s) for action checks.
  name: Zelto Action checks API
  slug: zelto-action-checks-api
- baseURL: https://api.zelto.ai
  baseurl_source: declared
  description: Voice and chat bots normalised through Zelto's ingestion pipeline.
  name: Zelto Agents API
  slug: zelto-agents-api
- baseURL: https://api.zelto.ai
  baseurl_source: declared
  description: Reviewer routing — group conversations for batched review.
  name: Zelto Buckets API
  slug: zelto-buckets-api
- baseURL: https://api.zelto.ai
  baseurl_source: declared
  description: Clients or brands your agents work for, and their logos.
  name: Zelto Companies API
  slug: zelto-companies-api
- baseURL: https://api.zelto.ai
  baseurl_source: declared
  description: Calls, chats, and voicemails — plus their transcripts and recordings.
  name: Zelto Conversations API
  slug: zelto-conversations-api
- baseURL: https://api.zelto.ai
  baseurl_source: declared
  description: Customer-provided evaluations attached to a call (requires metrics enabled).
  name: Zelto Customer Metrics API
  slug: zelto-customer-metrics-api
- baseURL: https://api.zelto.ai
  baseurl_source: declared
  description: Prospective measurement of two externally routed prompt versions across independent monitor outcomes.
  name: Zelto Experiments API
  slug: zelto-experiments-api
- baseURL: https://api.zelto.ai
  baseurl_source: declared
  description: Structured issues discovered during analysis, with optional conversation attachments and comments.
  name: Zelto Findings API
  slug: zelto-findings-api
- baseURL: https://api.zelto.ai
  baseurl_source: declared
  description: Headless org provisioning. Requires an admin/service API key (not a read-only org-scoped customer key).
  name: Zelto Organizations API
  slug: zelto-organizations-api
- baseURL: https://api.zelto.ai
  baseurl_source: declared
  description: The Reports API from Zelto — 3 operation(s) for reports.
  name: Zelto Reports API
  slug: zelto-reports-api
- baseURL: https://api.zelto.ai
  baseurl_source: declared
  description: Human review state for conversations.
  name: Zelto Reviews API
  slug: zelto-reviews-api
artifact_total: 35
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.zelto.ai/docs/plans
- group: other
  href: https://artifacts.apis.io/zelto/capabilities/zelto-capability-edges.yml
  title: Zelto Business Capability Map
  type: CapabilityMap
  url: capabilities/zelto-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/zelto/agentic-access/zelto-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/zelto-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/zelto/rules/zelto-rules.yml
  title: ''
  type: Spectral
  url: rules/zelto-rules.yml
- group: design
  href: https://artifacts.apis.io/zelto/json-ld/zelto-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/zelto-context.jsonld
- group: design
  href: https://artifacts.apis.io/zelto/vocabulary/zelto-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/zelto-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/zelto/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/zelto/data-model/zelto-data-model.yml
  title: ''
  type: DataModel
  url: data-model/zelto-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.inc/zelto
- group: design
  href: https://artifacts.apis.io/zelto/errors/zelto-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/zelto-problem-types.yml
- group: design
  href: https://artifacts.apis.io/zelto/conformance/zelto-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zelto-conformance.yml
- group: agent
  href: https://artifacts.apis.io/zelto/llms/zelto-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zelto-llms.txt
- group: other
  href: https://artifacts.apis.io/zelto/a2a/zelto-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/zelto-a2a.yml
- group: auth
  href: https://artifacts.apis.io/zelto/well-known/zelto-dashboard-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/zelto-dashboard-security.txt
- group: auth
  href: https://artifacts.apis.io/zelto/well-known/zelto-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/zelto-api-security.txt
- group: agent
  href: https://artifacts.apis.io/zelto/well-known/zelto-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zelto-well-known.yml
- group: other
  href: https://artifacts.apis.io/zelto/hosts/zelto-hosts.yml
  title: ''
  type: Hosts
  url: hosts/zelto-hosts.yml
- group: other
  href: https://artifacts.apis.io/zelto/vendors/zelto-vendors.yml
  title: ''
  type: Vendors
  url: vendors/zelto-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://api.zelto.ai/signup
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.zelto.ai/docs/quickstart
- group: auth
  href: https://artifacts.apis.io/zelto/authentication/zelto-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zelto-authentication.yml
- group: auth
  href: https://artifacts.apis.io/zelto/security/zelto-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/zelto-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/zelto/security/zelto-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zelto-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://zelto.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.zelto.ai/api-reference
- group: docs
  title: ''
  type: APIReference
  url: https://docs.zelto.ai/api-reference
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://zelto.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://zelto.ai/terms
- group: commercial
  href: https://artifacts.apis.io/zelto/terms/zelto-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/zelto-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/zelto/privacy/zelto-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/zelto-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/zelto/compliance/zelto-compliance.yml
  title: ''
  type: Attestations
  url: compliance/zelto-compliance.yml
- group: other
  href: https://artifacts.apis.io/zelto/eligibility/zelto-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/zelto-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/zelto/data-license/zelto-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/zelto-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.zelto.ai/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.zelto.ai/.well-known/skills/index.json
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://docs.zelto.ai/mcp
  - status: null
    url: https://api.zelto.ai/openapi.json
  - status: null
    url: https://dashboard.zelto.ai/openapi.json
  - status: 401
    url: https://api.zelto.ai/mcp
  - status: 401
    url: https://dashboard.zelto.ai/mcp
  - status: 403
    url: https://trust.zelto.ai/mcp
  reason: partner-login
  state: gated
created: '2026-10-15'
description: Zelto AI provides production QA for voice AI agents, offering analytics and monitoring of conversational pipelines. It ingests calls, transcripts, messages, and LLM traces to surface failures, rank findings, and draft fixes, helping teams improve conversion and reliability at scale. The platform integrates with major voice AI services and offers a dashboard for debugging, testing, and continuous improvement.
image: https://zelto.ai/opengraph-image?4d5829a62bee824e
json_schemas:
- name: ActionCheckInput
  property_count: 5
  slug: zelto-action-check-input
- name: Agent
  property_count: 7
  slug: zelto-agent
- name: Bucket
  property_count: 8
  slug: zelto-bucket
- name: CallIngest
  property_count: 9
  slug: zelto-call-ingest
- name: Company
  property_count: 5
  slug: zelto-company
- name: Conversation
  property_count: 10
  slug: zelto-conversation
- name: CustomerMetric
  property_count: 13
  slug: zelto-customer-metric
- name: CustomerTransferReport
  property_count: 5
  slug: zelto-customer-transfer-report
- name: ExperimentCreate
  property_count: 16
  slug: zelto-experiment-create
- name: Finding
  property_count: 10
  slug: zelto-finding
- name: PageEnvelope
  property_count: 2
  slug: zelto-page-envelope
- name: ProvisionedOrganization
  property_count: 5
  slug: zelto-provisioned-organization
- name: RegisterAgentVersion
  property_count: 3
  slug: zelto-register-agent-version
- name: Review
  property_count: 10
  slug: zelto-review
jsonld:
- class_count: 21
  name: Zelto Context
  property_count: 93
  slug: zelto-context
layout: provider
modified: '2026-10-15'
name: Zelto
nav: Providers
network: true
overview: 'Zelto publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Action checks API, Agents API, Buckets API, and 8 more. Tagged areas include Company, Voice AI, QA, Production, and Analytics.


  The Zelto catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Zelto''s developer surface includes pricing, signup flow, getting-started guide, authentication, documentation, API reference, and 29 more developer resources.'
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Zelto API Rules
  rule_count: 56
  severity_counts:
    error: 47
    hint: 0
    info: 3
    warn: 6
  slug: zelto-rules
score:
  band: strong
  composite: 58.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.98
      facet: regulatory
      mean: 17.9
      score: 31.1
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 52.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.02
  coverage:
    artifact_dirs: 32
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 35.6
    contract_quality: 70.0
    developer_ergonomics: 41.3
    discoverability: 83.9
    operational_transparency: 9.5
  previous_composite: 58.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 31.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
screenshot: https://apis.io/screenshots/zelto/zelto-2026-11-03T150443.png
security:
- kind: authentication
  name: Zelto Authentication
  slug: zelto-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Zelto Domain Security
  slug: zelto-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Zelto Trust Center
  slug: zelto-trust-center
  summary_line: ISO 27001, PCI DSS, HIPAA, GDPR
skill_count: 4
skills:
- name: zelto-create-finding-with-conversation
  slug: zelto-create-finding-with-conversation
  url: https://artifacts.apis.io/zelto/skills/zelto-create-finding-with-conversation.md
- name: zelto-fetch-conversation-transcript
  slug: zelto-fetch-conversation-transcript
  url: https://artifacts.apis.io/zelto/skills/zelto-fetch-conversation-transcript.md
- name: zelto-launch-experiment
  slug: zelto-launch-experiment
  url: https://artifacts.apis.io/zelto/skills/zelto-launch-experiment.md
- name: zelto-list-and-get-agent
  slug: zelto-list-and-get-agent
  url: https://artifacts.apis.io/zelto/skills/zelto-list-and-get-agent.md
slug: zelto
tags:
- Company
- Voice AI
- QA
- Production
- Analytics
- Monitoring
website: https://zelto.ai
---
