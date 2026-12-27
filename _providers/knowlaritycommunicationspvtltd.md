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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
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
    openapi_examples: verified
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
  score: 28.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 2
  name: Knowlarity Agentic Access
  operation_count: 26
  slug: knowlaritycommunicationspvtltd-agentic-access
  summary_line: 26 operations · 11 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://kpi.knowlarity.com
  baseurl_source: declared
  description: Agent management and status
  name: Knowlarity Agents API
  slug: knowlaritycommunicationspvtltd-agents-api
- baseURL: https://kpi.knowlarity.com
  baseurl_source: declared
  description: Retrieve call history and detailed logs
  name: Knowlarity Call Logs API
  slug: knowlaritycommunicationspvtltd-call-logs-api
- baseURL: https://kpi.knowlarity.com
  baseurl_source: declared
  description: Click-to-Call and outbound call APIs
  name: Knowlarity Calls API
  slug: knowlaritycommunicationspvtltd-calls-api
- baseURL: https://kpi.knowlarity.com
  baseurl_source: declared
  description: OBD campaign management (create, update, add numbers)
  name: Knowlarity Campaigns API
  slug: knowlaritycommunicationspvtltd-campaigns-api
- baseURL: https://kpi.knowlarity.com
  baseurl_source: declared
  description: Webhook/streaming notification registration
  name: Knowlarity Notifications API
  slug: knowlaritycommunicationspvtltd-notifications-api
- baseURL: https://kpi.knowlarity.com
  baseurl_source: declared
  description: Phone number procurement and management
  name: Knowlarity Numbers API
  slug: knowlaritycommunicationspvtltd-numbers-api
- baseURL: https://kpi.knowlarity.com
  baseurl_source: declared
  description: Outbound call center order management
  name: Knowlarity OBD Call Center API
  slug: knowlaritycommunicationspvtltd-obd-call-center-api
- baseURL: https://kpi.knowlarity.com
  baseurl_source: declared
  description: Phonebook management for campaigns
  name: Knowlarity Phonebook API
  slug: knowlaritycommunicationspvtltd-phonebook-api
- baseURL: https://kpi.knowlarity.com
  baseurl_source: declared
  description: Sound file management for IVR and campaigns
  name: Knowlarity Sound API
  slug: knowlaritycommunicationspvtltd-sound-api
- baseURL: https://kpi.knowlarity.com
  baseurl_source: declared
  description: Follow-up task management for missed calls
  name: Knowlarity Tasks API
  slug: knowlaritycommunicationspvtltd-tasks-api
artifact_total: 26
common:
- group: agent
  href: https://artifacts.apis.io/knowlaritycommunicationspvtltd/agentic-access/knowlaritycommunicationspvtltd-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/knowlaritycommunicationspvtltd-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/knowlaritycommunicationspvtltd/rules/knowlaritycommunicationspvtltd-rules.yml
  title: ''
  type: Spectral
  url: rules/knowlaritycommunicationspvtltd-rules.yml
- group: design
  href: https://artifacts.apis.io/knowlaritycommunicationspvtltd/json-ld/knowlaritycommunicationspvtltd-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/knowlaritycommunicationspvtltd-context.jsonld
- group: design
  href: https://artifacts.apis.io/knowlaritycommunicationspvtltd/vocabulary/knowlaritycommunicationspvtltd-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/knowlaritycommunicationspvtltd-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/knowlaritycommunicationspvtltd/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/knowlaritycommunicationspvtltd/data-model/knowlaritycommunicationspvtltd-data-model.yml
  title: ''
  type: DataModel
  url: data-model/knowlaritycommunicationspvtltd-data-model.yml
- group: design
  href: https://artifacts.apis.io/knowlaritycommunicationspvtltd/errors/knowlaritycommunicationspvtltd-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/knowlaritycommunicationspvtltd-problem-types.yml
- group: design
  href: https://artifacts.apis.io/knowlaritycommunicationspvtltd/conformance/knowlaritycommunicationspvtltd-conformance.yml
  title: ''
  type: Conformance
  url: conformance/knowlaritycommunicationspvtltd-conformance.yml
- group: other
  href: https://artifacts.apis.io/knowlaritycommunicationspvtltd/hosts/knowlaritycommunicationspvtltd-hosts.yml
  title: ''
  type: Hosts
  url: hosts/knowlaritycommunicationspvtltd-hosts.yml
- group: other
  href: https://artifacts.apis.io/knowlaritycommunicationspvtltd/vendors/knowlaritycommunicationspvtltd-vendors.yml
  title: ''
  type: Vendors
  url: vendors/knowlaritycommunicationspvtltd-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.knowlarity.com/terms-and-condition
- group: operate
  title: ''
  type: Support
  url: https://support.knowlarity.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.knowlarity.com/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.knowlarity.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://developer.knowlarity.com/
- group: auth
  href: https://artifacts.apis.io/knowlaritycommunicationspvtltd/authentication/knowlaritycommunicationspvtltd-authentication.yml
  title: ''
  type: Authentication
  url: authentication/knowlaritycommunicationspvtltd-authentication.yml
- group: auth
  href: https://artifacts.apis.io/knowlaritycommunicationspvtltd/security/knowlaritycommunicationspvtltd-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/knowlaritycommunicationspvtltd-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.knowlarity.com
created: '2026-12-05'
description: Knowlarity provides cloud-based communication solutions, including virtual numbers, IVR, toll‑free numbers, and AI‑powered voice and chatbot services. Their platform enables businesses to build call‑center software, video and messaging solutions, and integrates with CRM and other enterprise tools, targeting enterprises and small businesses worldwide.
json_schemas:
- name: CreateCampaignRequest
  property_count: 16
  slug: knowlaritycommunicationspvtltd-create-campaign-request
- name: CreateOrderRequest
  property_count: 17
  slug: knowlaritycommunicationspvtltd-create-order-request
- name: NewCallLogRequest
  property_count: 17
  slug: knowlaritycommunicationspvtltd-new-call-log-request
- name: PhonebookListResponse
  property_count: 2
  slug: knowlaritycommunicationspvtltd-phonebook-list-response
- name: SoundListResponse
  property_count: 2
  slug: knowlaritycommunicationspvtltd-sound-list-response
- name: Task
  property_count: 14
  slug: knowlaritycommunicationspvtltd-task
jsonld:
- class_count: 19
  name: Knowlaritycommunicationspvtltd Context
  property_count: 79
  slug: knowlaritycommunicationspvtltd-context
layout: provider
modified: '2026-12-05'
name: Knowlarity
nav: Providers
network: true
overview: 'Knowlarity publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Agents API, Call Logs API, Calls API, and 7 more. Tagged areas include Communications, Cloud, Telephony, Artificial Intelligence, and Enterprise.


  The Knowlarity catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Knowlarity''s developer surface includes support, engineering blog, documentation, authentication, and 14 more developer resources.'
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Knowlarity API Rules
  rule_count: 65
  severity_counts:
    error: 58
    hint: 0
    info: 2
    warn: 5
  slug: knowlaritycommunicationspvtltd-rules
score:
  band: thin
  composite: 35.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.61
  coverage:
    artifact_dirs: 22
    catalog_earned: 57.2
    catalog_earned_first_party: 0.0
    catalog_gap: 57.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 69.7
    developer_ergonomics: 29.7
    discoverability: 62.5
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/knowlaritycommunicationspvtltd/knowlaritycommunicationspvtltd-2026-12-08T223134.png
security:
- kind: authentication
  name: Knowlarity Authentication
  slug: knowlaritycommunicationspvtltd-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Knowlarity Domain Security
  slug: knowlaritycommunicationspvtltd-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: knowlaritycommunicationspvtltd-create-and-manage-campaign
  slug: knowlaritycommunicationspvtltd-create-and-manage-campaign
  url: https://artifacts.apis.io/knowlaritycommunicationspvtltd/skills/knowlaritycommunicationspvtltd-create-and-manage-campaign.md
- name: knowlaritycommunicationspvtltd-fetch-call-logs
  slug: knowlaritycommunicationspvtltd-fetch-call-logs
  url: https://artifacts.apis.io/knowlaritycommunicationspvtltd/skills/knowlaritycommunicationspvtltd-fetch-call-logs.md
- name: knowlaritycommunicationspvtltd-manage-notifications
  slug: knowlaritycommunicationspvtltd-manage-notifications
  url: https://artifacts.apis.io/knowlaritycommunicationspvtltd/skills/knowlaritycommunicationspvtltd-manage-notifications.md
- name: knowlaritycommunicationspvtltd-obd-call-center-create-order
  slug: knowlaritycommunicationspvtltd-obd-call-center-create-order-
  url: https://artifacts.apis.io/knowlaritycommunicationspvtltd/skills/knowlaritycommunicationspvtltd-obd-call-center-create-order-.md
- name: knowlaritycommunicationspvtltd-phonebook-sync
  slug: knowlaritycommunicationspvtltd-phonebook-sync
  url: https://artifacts.apis.io/knowlaritycommunicationspvtltd/skills/knowlaritycommunicationspvtltd-phonebook-sync.md
slug: knowlaritycommunicationspvtltd
tags:
- Communications
- Cloud
- Telephony
- Artificial Intelligence
- Enterprise
website: https://www.knowlarity.com
---
