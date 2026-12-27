---
access_model:
  confidence: high
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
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
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
    idempotency: verified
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 22
  human_in_the_loop: 1
  name: BloomAPI Agentic Access
  operation_count: 50
  slug: bloomapi-agentic-access
  summary_line: 50 operations · 22 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.bloomtext.com/v1
  baseurl_source: declared
  description: 'What people did in a workspace of your organization: sign-ins, chat views, exports, member and setting changes. Kept six years. Organization API keys only.'
  name: BloomAPI Audit events API
  slug: bloomapi-audit-events-api
- baseURL: https://api.bloomtext.com/v1
  baseurl_source: declared
  description: One message sent to many patients from a clinic phone number, with per-patient delivery.
  name: BloomAPI Campaigns API
  slug: bloomapi-campaigns-api
- baseURL: https://api.bloomtext.com/v1
  baseurl_source: declared
  description: The connected person's own conversations, team chats and patient conversations. OAuth only.
  name: BloomAPI Conversations API
  slug: bloomapi-conversations-api
- baseURL: https://api.bloomtext.com/v1
  baseurl_source: declared
  description: Who joined, was approved, or left a workspace of your organization, and who did it. Organization API keys only.
  name: BloomAPI Member events API
  slug: bloomapi-member-events-api
- baseURL: https://api.bloomtext.com/v1
  baseurl_source: declared
  description: People in a workspace of your organization, and who manages each membership. Organization API keys only.
  name: BloomAPI Members API
  slug: bloomapi-members-api
- baseURL: https://api.bloomtext.com/v1
  baseurl_source: declared
  description: The connected person's own messages, in team chats and patient conversations. OAuth only.
  name: BloomAPI Messages API
  slug: bloomapi-messages-api
- baseURL: https://api.bloomtext.com/v1
  baseurl_source: declared
  description: The organization an API key belongs to, and the workspace a call acts on.
  name: BloomAPI Organization API
  slug: bloomapi-organization-api
- baseURL: https://api.bloomtext.com/v1
  baseurl_source: declared
  description: Staff and patients in one of the connected person's conversations. OAuth only.
  name: BloomAPI Participants API
  slug: bloomapi-participants-api
- baseURL: https://api.bloomtext.com/v1
  baseurl_source: declared
  description: Conversations with patients, one per patient and clinic phone number. Patient API.
  name: BloomAPI Patient conversations API
  slug: bloomapi-patient-conversations-api
- baseURL: https://api.bloomtext.com/v1
  baseurl_source: declared
  description: Bulk imports of patient records. Patient API.
  name: BloomAPI Patient imports API
  slug: bloomapi-patient-imports-api
- baseURL: https://api.bloomtext.com/v1
  baseurl_source: declared
  description: 'Messages with patients: send to a patient by ID or phone number, read patient messages by time range, and check delivery. Patient API.'
  name: BloomAPI Patient messages API
  slug: bloomapi-patient-messages-api
- baseURL: https://api.bloomtext.com/v1
  baseurl_source: declared
  description: Patient records, always found by patient ID, phone number, or MRN. Patient API.
  name: BloomAPI Patients API
  slug: bloomapi-patients-api
- baseURL: https://api.bloomtext.com/v1
  baseurl_source: declared
  description: The clinic phone numbers messages to patients come from, and the team each belongs to.
  name: BloomAPI Phone numbers API
  slug: bloomapi-phone-numbers-api
- baseURL: https://api.bloomtext.com/v1
  baseurl_source: declared
  description: The person who connected your app with OAuth, and the grant itself.
  name: BloomAPI Profile API
  slug: bloomapi-profile-api
- baseURL: https://api.bloomtext.com/v1
  baseurl_source: declared
  description: Emoji reactions on the connected person's messages. OAuth only.
  name: BloomAPI Reactions API
  slug: bloomapi-reactions-api
- baseURL: https://api.bloomtext.com/v1
  baseurl_source: declared
  description: Teams in a workspace of your organization, and the people the API placed on them. Organization API keys only.
  name: BloomAPI Teams API
  slug: bloomapi-teams-api
- baseURL: https://api.bloomtext.com/v1
  baseurl_source: declared
  description: Staff members of the connected person's workspace. OAuth only.
  name: BloomAPI Users API
  slug: bloomapi-users-api
- baseURL: https://api.bloomtext.com/v1
  baseurl_source: declared
  description: The workspaces of your organization an organization API key reaches. Organization API keys only.
  name: BloomAPI Workspaces API
  slug: bloomapi-workspaces-api
artifact_total: 38
asyncapis:
- description: ''
  name: Bloomapi Webhooks
  slug: bloomapi-webhooks
common:
- group: other
  href: https://artifacts.apis.io/bloomapi/capabilities/bloomapi-capability-edges.yml
  title: BloomAPI Business Capability Map
  type: CapabilityMap
  url: capabilities/bloomapi-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/bloomapi/agentic-access/bloomapi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bloomapi-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/bloomapi/rate-limits/bloomapi-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bloomapi-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/bloomapi/plans/bloomapi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bloomapi-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/bloomapi/rules/bloomapi-rules.yml
  title: ''
  type: Spectral
  url: rules/bloomapi-rules.yml
- group: design
  href: https://artifacts.apis.io/bloomapi/json-ld/bloomapi-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/bloomapi-context.jsonld
- group: design
  href: https://artifacts.apis.io/bloomapi/vocabulary/bloomapi-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/bloomapi-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/bloomapi/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/bloomapi/asyncapi/bloomapi-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/bloomapi-webhooks.yml
- group: design
  href: https://artifacts.apis.io/bloomapi/data-model/bloomapi-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bloomapi-data-model.yml
- group: operate
  href: https://artifacts.apis.io/bloomapi/changelog/bloomapi-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/bloomapi-changelog.yml
- group: design
  href: https://artifacts.apis.io/bloomapi/conventions/bloomapi-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/bloomapi-conventions.yml
- group: design
  href: https://artifacts.apis.io/bloomapi/conventions/bloomapi-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bloomapi-conventions.yml
- group: auth
  href: https://artifacts.apis.io/bloomapi/authentication/bloomapi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bloomapi-authentication.yml
- group: design
  href: https://artifacts.apis.io/bloomapi/errors/bloomapi-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bloomapi-problem-types.yml
- group: design
  href: https://artifacts.apis.io/bloomapi/conformance/bloomapi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bloomapi-conformance.yml
- group: agent
  href: https://artifacts.apis.io/bloomapi/llms/bloomapi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bloomapi-llms.txt
- group: other
  href: https://artifacts.apis.io/bloomapi/hosts/bloomapi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bloomapi-hosts.yml
- group: auth
  title: ''
  type: Security
  url: https://www.bloomtext.com/how-to/security/baa/
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.bloomtext.com/whats-new/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.bloomtext.com/setup-guides/
- group: docs
  title: ''
  type: APIReference
  url: https://www.bloomtext.com/api-reference/
- group: auth
  href: https://artifacts.apis.io/bloomapi/scopes/bloomapi-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/bloomapi-scopes.yml
- group: auth
  href: https://artifacts.apis.io/bloomapi/security/bloomapi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bloomapi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.bloomtext.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.bloomtext.com/developers/
- group: docs
  title: ''
  type: Documentation
  url: https://www.bloomtext.com/developers/api/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.bloomtext.com/pricing/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bloomtext.com/privacy/
- group: operate
  title: ''
  type: Support
  url: https://www.bloomtext.com/support/
- group: company
  title: ''
  type: Blog
  url: https://www.bloomtext.com/blog/
created: '2026-12-10'
description: BloomAPI provides HIPAA‑compliant texting and communication tools for healthcare providers. Its platform enables secure patient messaging, team collaboration, broadcast campaigns, video visits, and integration via a public API. Built with BAA inclusion, BloomAPI helps organizations improve patient satisfaction while meeting strict privacy regulations.
image: https://www.bloomtext.com/og/home-og.png
json_schemas:
- name: CampaignCreate
  property_count: 5
  slug: bloomapi-campaign-create
- name: CampaignUpdate
  property_count: 6
  slug: bloomapi-campaign-update
- name: MemberCreate
  property_count: 6
  slug: bloomapi-member-create
- name: MessageSend
  property_count: 4
  slug: bloomapi-message-send
- name: PatientCreate
  property_count: 6
  slug: bloomapi-patient-create
- name: PatientUpdate
  property_count: 6
  slug: bloomapi-patient-update
jsonld:
- class_count: 65
  name: Bloomapi Context
  property_count: 111
  slug: bloomapi-context
layout: provider
modified: '2026-12-10'
name: BloomAPI
nav: Providers
network: true
overview: 'BloomAPI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Audit events API, Campaigns API, Conversations API, and 15 more. Tagged areas include HIPAA Texting, Patient Communication, Healthcare Messaging, Team Messaging, and Broadcast SMS.


  The BloomAPI catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  BloomAPI''s developer surface includes changelog, authentication, getting-started guide, API reference, documentation, pricing, support, and 24 more developer resources.'
plans:
- name: BloomAPI Plans Pricing
  plan_count: 5
  slug: bloomapi-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 5
  name: BloomAPI Rate Limits
  slug: bloomapi-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: BloomAPI API Rules
  rule_count: 59
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 8
  slug: bloomapi-rules
scopes:
- name: BloomAPI Scopes
  scope_count: 8
  slug: bloomapi-scopes
  summary_line: 8 scopes · authorizationCode/clientCredentials
score:
  band: strong
  composite: 63.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.92
      facet: regulatory
      mean: 12.1
      score: 24.9
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 58.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.77
  coverage:
    artifact_dirs: 29
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 35.6
    contract_quality: 77.2
    developer_ergonomics: 57.6
    discoverability: 73.2
    operational_transparency: 59.5
  previous_composite: 63.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 18
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 24.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
security:
- kind: authentication
  name: BloomAPI Authentication
  slug: bloomapi-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: BloomAPI Domain Security
  slug: bloomapi-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 5
skills:
- name: bloomapi-add-team-member
  slug: bloomapi-add-team-member
  url: https://artifacts.apis.io/bloomapi/skills/bloomapi-add-team-member.md
- name: bloomapi-create-and-retrieve-patient
  slug: bloomapi-create-and-retrieve-patient
  url: https://artifacts.apis.io/bloomapi/skills/bloomapi-create-and-retrieve-patient.md
- name: bloomapi-list-and-get-member
  slug: bloomapi-list-and-get-member
  url: https://artifacts.apis.io/bloomapi/skills/bloomapi-list-and-get-member.md
- name: bloomapi-send-and-list-messages
  slug: bloomapi-send-and-list-messages
  url: https://artifacts.apis.io/bloomapi/skills/bloomapi-send-and-list-messages.md
- name: bloomapi-send-patient-message
  slug: bloomapi-send-patient-message
  url: https://artifacts.apis.io/bloomapi/skills/bloomapi-send-patient-message.md
slug: bloomapi
tags:
- HIPAA Texting
- Patient Communication
- Healthcare Messaging
- Team Messaging
- Broadcast SMS
- Video Visits
- Patient API
website: https://www.bloomtext.com
---
