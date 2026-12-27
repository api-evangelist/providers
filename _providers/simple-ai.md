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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: false
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 47.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 31
  human_in_the_loop: 0
  name: Simple AI Agentic Access
  operation_count: 58
  slug: simple-ai-agentic-access
  summary_line: 58 operations · 31 acting
api_count: 1
apis:
- baseURL: https://api.usesimple.ai/api/v1
  baseurl_source: declared
  description: The Agents API from Simple AI — 2 operation(s) for agents.
  name: Simple AI Agents API
  slug: simple-ai-agents-api
- baseURL: https://api.usesimple.ai/api/v1
  baseurl_source: declared
  description: The Call Notes API from Simple AI — 1 operation(s) for call notes.
  name: Simple AI Call Notes API
  slug: simple-ai-call-notes-api
- baseURL: https://api.usesimple.ai/api/v1
  baseurl_source: declared
  description: The Call Tags API from Simple AI — 1 operation(s) for call tags.
  name: Simple AI Call Tags API
  slug: simple-ai-call-tags-api
- baseURL: https://api.usesimple.ai/api/v1
  baseurl_source: declared
  description: The Calls API from Simple AI — 5 operation(s) for calls.
  name: Simple AI Calls API
  slug: simple-ai-calls-api
- baseURL: https://api.usesimple.ai/api/v1
  baseurl_source: declared
  description: The Contacts API from Simple AI — 5 operation(s) for contacts.
  name: Simple AI Contacts API
  slug: simple-ai-contacts-api
- baseURL: https://api.usesimple.ai/api/v1
  baseurl_source: declared
  description: The Custom Data API from Simple AI — 7 operation(s) for custom data.
  name: Simple AI Custom Data API
  slug: simple-ai-custom-data-api
- baseURL: https://api.usesimple.ai/api/v1
  baseurl_source: declared
  description: The External Calls API from Simple AI — 3 operation(s) for external calls.
  name: Simple AI External Calls API
  slug: simple-ai-external-calls-api
- baseURL: https://api.usesimple.ai/api/v1
  baseurl_source: declared
  description: The Feedback API from Simple AI — 3 operation(s) for feedback.
  name: Simple AI Feedback API
  slug: simple-ai-feedback-api
- baseURL: https://api.usesimple.ai/api/v1
  baseurl_source: declared
  description: The Interactions API from Simple AI — 2 operation(s) for interactions.
  name: Simple AI Interactions API
  slug: simple-ai-interactions-api
- baseURL: https://api.usesimple.ai/api/v1
  baseurl_source: declared
  description: The Journeys API from Simple AI — 2 operation(s) for journeys.
  name: Simple AI Journeys API
  slug: simple-ai-journeys-api
- baseURL: https://api.usesimple.ai/api/v1
  baseurl_source: declared
  description: The Numbers API from Simple AI — 5 operation(s) for numbers.
  name: Simple AI Numbers API
  slug: simple-ai-numbers-api
- baseURL: https://api.usesimple.ai/api/v1
  baseurl_source: declared
  description: The Voices API from Simple AI — 2 operation(s) for voices.
  name: Simple AI Voices API
  slug: simple-ai-voices-api
- baseURL: https://api.usesimple.ai/api/v1
  baseurl_source: declared
  description: The Webhooks API from Simple AI — 2 operation(s) for webhooks.
  name: Simple AI Webhooks API
  slug: simple-ai-webhooks-api
artifact_total: 48
common:
- group: other
  href: https://artifacts.apis.io/simple-ai/capabilities/simple-ai-capability-edges.yml
  title: Simple AI Business Capability Map
  type: CapabilityMap
  url: capabilities/simple-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/simple-ai/agentic-access/simple-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/simple-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/simple-ai/rules/simple-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/simple-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/simple-ai/json-ld/simple-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/simple-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/simple-ai/vocabulary/simple-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/simple-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/simple-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/simple-ai/data-model/simple-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/simple-ai-data-model.yml
- group: auth
  href: https://artifacts.apis.io/simple-ai/authentication/simple-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/simple-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/simple-ai/errors/simple-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/simple-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/simple-ai/conformance/simple-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/simple-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/simple-ai/llms/simple-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/simple-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/simple-ai/a2a/simple-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/simple-ai-a2a.yml
- group: build
  href: https://artifacts.apis.io/simple-ai/mcp/simple-ai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/simple-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/simple-ai/mcp/simple-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/simple-ai-mcp.yml
- group: auth
  href: https://artifacts.apis.io/simple-ai/well-known/simple-ai-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/simple-ai-docs-security.txt
- group: auth
  href: https://artifacts.apis.io/simple-ai/well-known/simple-ai-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/simple-ai-api-security.txt
- group: auth
  href: https://artifacts.apis.io/simple-ai/well-known/simple-ai-account-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/simple-ai-account-security.txt
- group: agent
  href: https://artifacts.apis.io/simple-ai/well-known/simple-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/simple-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/simple-ai/hosts/simple-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/simple-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/simple-ai/vendors/simple-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/simple-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/simple-ai/packages/simple-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/simple-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/simple-ai/packages/simple-ai-packages.yml
  title: ''
  type: Packages
  url: packages/simple-ai-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.usesimple.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.usesimple.ai/privacy
- group: auth
  href: https://artifacts.apis.io/simple-ai/security/simple-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/simple-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://usesimple.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dashboard.usesimple.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.usesimple.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.usesimple.ai/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.usesimple.ai/introduction
- group: company
  title: ''
  type: Blog
  url: https://www.usesimple.ai/blog/
- group: commercial
  href: https://artifacts.apis.io/simple-ai/terms/simple-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/simple-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/simple-ai/privacy/simple-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/simple-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/simple-ai/eligibility/simple-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/simple-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/simple-ai/ai-preferences/simple-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/simple-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/simple-ai/data-license/simple-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/simple-ai-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.usesimple.ai/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.usesimple.ai/.well-known/skills/index.json
created: '2026-10-29'
description: Simple AI provides enterprise-ready voice AI solutions that enable phone agents powered by conversational artificial intelligence. Their platform lets businesses deploy scalable, human-like call handling in days, supporting thousands of simultaneous calls. The service focuses on contact center automation, improving customer experience and operational efficiency across industries.
image: https://framerusercontent.com/images/vha96mFqF3cVzkIRDEA8s4HOv0.png
json_schemas:
- name: AgentResponse
  property_count: 12
  slug: simple-ai-agent-response
- name: AvailableNumberResponse
  property_count: 5
  slug: simple-ai-available-number-response
- name: CallDetailsResponse
  property_count: 33
  slug: simple-ai-call-details-response
- name: Call Note Request
  property_count: 2
  slug: simple-ai-call-note-request
- name: Call Note Response
  property_count: 6
  slug: simple-ai-call-note-response
- name: Call Request
  property_count: 13
  slug: simple-ai-call-request
- name: Call Tag Request
  property_count: 4
  slug: simple-ai-call-tag-request
- name: Call Tag Response
  property_count: 8
  slug: simple-ai-call-tag-response
- name: Create External Call Request
  property_count: 2
  slug: simple-ai-create-external-call-request
- name: Custom Data Facets Response
  property_count: 4
  slug: simple-ai-custom-data-facets-response
- name: Custom Data Query Request
  property_count: 5
  slug: simple-ai-custom-data-query-request
- name: Custom Data Record List Response
  property_count: 4
  slug: simple-ai-custom-data-record-list-response
- name: Custom Data Table Create
  property_count: 4
  slug: simple-ai-custom-data-table-create
- name: Custom Data Table
  property_count: 8
  slug: simple-ai-custom-data-table
- name: Custom Data Table Update
  property_count: 3
  slug: simple-ai-custom-data-table-update
- name: External Call Create Response
  property_count: 2
  slug: simple-ai-external-call-create-response
- name: External Call Details
  property_count: 15
  slug: simple-ai-external-call-details
- name: External Call List Response
  property_count: 5
  slug: simple-ai-external-call-list-response
- name: External Call Upload Request
  property_count: 3
  slug: simple-ai-external-call-upload-request
- name: External Call Upload Response
  property_count: 3
  slug: simple-ai-external-call-upload-response
- name: InteractionDetailsResponse
  property_count: 25
  slug: simple-ai-interaction-details-response
- name: Enroll in Journey Request
  property_count: 8
  slug: simple-ai-journey-enroll-request
- name: PhoneNumberResponse
  property_count: 8
  slug: simple-ai-phone-number-response
- name: Upsert Synced Contact Request
  property_count: 11
  slug: simple-ai-upsert-synced-contact-request
- name: Utterance Feedback Response
  property_count: 18
  slug: simple-ai-utterance-feedback-response
- name: Voice Response
  property_count: 8
  slug: simple-ai-voice-response
- name: Webhook Request
  property_count: 5
  slug: simple-ai-webhook-request
- name: Webhook Response
  property_count: 6
  slug: simple-ai-webhook-response
jsonld:
- class_count: 84
  name: Simple Ai Context
  property_count: 201
  slug: simple-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at docs.usesimple.ai.
  name: Simple AI MCP Server
  slug: simple-ai-mcp-yml
modified: '2026-10-29'
name: Simple AI
nav: Providers
network: true
overview: 'Simple AI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Agents API, Call Notes API, Call Tags API, and 10 more. Tagged areas include Artificial Intelligence, Voice, Telephony, Software-as-a-Service, and Automation.


  The Simple AI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Simple AI''s developer surface includes authentication, documentation, API reference, getting-started guide, engineering blog, and 33 more developer resources.'
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Simple AI API Rules
  rule_count: 58
  severity_counts:
    error: 43
    hint: 0
    info: 2
    warn: 13
  slug: simple-ai-rules
score:
  band: strong
  composite: 59.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.28
      facet: regulatory
      mean: 15.1
      score: 23.6
      weight: 0.15
    - against: peer mean
      contribution: 8.18
      facet: upsert
      mean: 7.06
      score: 88.9
      weight: 0.1
    base: 49.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.22
  coverage:
    artifact_dirs: 43
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 22.0
    contract_quality: 72.5
    developer_ergonomics: 64.4
    discoverability: 85.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 59.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 13
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 88.9
screenshot: https://apis.io/screenshots/simple-ai/simple-ai-2026-11-03T143257.png
security:
- kind: authentication
  name: Simple AI Authentication
  slug: simple-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Simple AI Domain Security
  slug: simple-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: calls
  slug: simple-ai-calls-skill
  url: https://artifacts.apis.io/simple-ai/skills/simple-ai-calls-skill.md
slug: simple-ai
tags:
- Artificial Intelligence
- Voice
- Telephony
- Software-as-a-Service
- Automation
- Contact Center
website: https://usesimple.ai
---
