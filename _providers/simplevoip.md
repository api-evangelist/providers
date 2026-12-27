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
    cli: false
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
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
  score: 28.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: SimpleVoIP Agentic Access
  operation_count: 5
  slug: simplevoip-agentic-access
  summary_line: 5 operations · 3 acting
api_count: 1
apis:
- baseURL: https://public.simplevoip.us
  baseurl_source: declared
  description: Retrieval of recorded call audio.
  name: SimpleVoIP Call Recordings API
  phrasing_intents:
  - id: fetchCallRecording
    intent: Stream a recorded call's audio
    question: How do I download the audio of a recorded call?
  phrasing_ops: 1
  slug: simplevoip-call-recordings-api
- baseURL: https://public.simplevoip.us
  baseurl_source: declared
  description: Call detail record (CDR) notification webhook, fired when a call completes.
  name: SimpleVoIP CDR API
  slug: simplevoip-cdr-api
- baseURL: https://public.simplevoip.us
  baseurl_source: declared
  description: Bulk management of per-site Music on Hold settings.
  name: SimpleVoIP Music on Hold API
  phrasing_intents:
  - id: modifyMusicOnHold
    intent: Set music on hold for sites
    question: How do I put a custom song on hold for several sites at once?
  phrasing_ops: 1
  slug: simplevoip-music-on-hold-api
- baseURL: https://public.simplevoip.us
  baseurl_source: declared
  description: Programmatic SMS/MMS sending and inbound/outbound notification webhooks.
  name: SimpleVoIP SMS API
  phrasing_intents:
  - id: sendSms
    intent: Send an SMS or MMS message
    question: How do I send a text message from my SimpleVoIP number?
  phrasing_ops: 1
  slug: simplevoip-sms-api
- baseURL: https://public.simplevoip.us
  baseurl_source: declared
  description: Bulk management of per-site call routing rules based on time of day.
  name: SimpleVoIP Time of Day API
  phrasing_intents:
  - id: fetchTodRules
    intent: List Time of Day rules for all locations
    question: What Time of Day rules are set for my locations?
  - id: modifyTodRules
    intent: Bulk change Time of Day rules
    question: How do I change the open and closed rules for several sites at once?
  phrasing_ops: 2
  slug: simplevoip-time-of-day-api
artifact_total: 18
asyncapis:
- description: ''
  name: Simplevoip Webhooks
  slug: simplevoip-webhooks
common:
- group: auth
  href: https://artifacts.apis.io/simplevoip/well-known/simplevoip-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/simplevoip-status-security.txt
- group: other
  href: https://artifacts.apis.io/simplevoip/capabilities/simplevoip-capability-edges.yml
  title: SimpleVoIP Business Capability Map
  type: CapabilityMap
  url: capabilities/simplevoip-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/simplevoip/well-known/simplevoip-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/simplevoip-well-known.yml
- group: agent
  href: https://artifacts.apis.io/simplevoip/agentic-access/simplevoip-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/simplevoip-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/simplevoip/rules/simplevoip-rules.yml
  title: ''
  type: Spectral
  url: rules/simplevoip-rules.yml
- group: design
  href: https://artifacts.apis.io/simplevoip/json-ld/simplevoip-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/simplevoip-context.jsonld
- group: design
  href: https://artifacts.apis.io/simplevoip/vocabulary/simplevoip-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/simplevoip-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/simplevoip/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/simplevoip/asyncapi/simplevoip-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/simplevoip-webhooks.yml
- group: design
  href: https://artifacts.apis.io/simplevoip/data-model/simplevoip-data-model.yml
  title: ''
  type: DataModel
  url: data-model/simplevoip-data-model.yml
- group: auth
  href: https://artifacts.apis.io/simplevoip/authentication/simplevoip-authentication.yml
  title: ''
  type: Authentication
  url: authentication/simplevoip-authentication.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.simplevoip.us/
- group: design
  href: https://artifacts.apis.io/simplevoip/lifecycle/simplevoip-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/simplevoip-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/simplevoip/errors/simplevoip-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/simplevoip-problem-types.yml
- group: design
  href: https://artifacts.apis.io/simplevoip/conformance/simplevoip-conformance.yml
  title: ''
  type: Conformance
  url: conformance/simplevoip-conformance.yml
- group: other
  href: https://artifacts.apis.io/simplevoip/hosts/simplevoip-hosts.yml
  title: ''
  type: Hosts
  url: hosts/simplevoip-hosts.yml
- group: other
  href: https://artifacts.apis.io/simplevoip/vendors/simplevoip-vendors.yml
  title: ''
  type: Vendors
  url: vendors/simplevoip-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://simplevoip.com/sign-up-for-simplevoip-newsletter/
- group: auth
  href: https://artifacts.apis.io/simplevoip/security/simplevoip-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/simplevoip-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://simplevoip.com/
- group: docs
  title: ''
  type: Documentation
  url: https://simplevoip.com/apis/
- group: docs
  title: ''
  type: APIReference
  url: https://simplevoip.github.io/sv_portal/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://q.simplevoip.com/
- group: operate
  title: ''
  type: Support
  url: https://support.simplevoip.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://simplevoip.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/simplevoip
- group: commercial
  title: ''
  type: Pricing
  url: https://simplevoip.com/features-and-plans/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://support.simplevoip.com/hc/en-us/articles/360056923954
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://support.simplevoip.com/hc/en-us/articles/27831208180247-SMS-Privacy-Policy-Template
- group: commercial
  href: https://artifacts.apis.io/simplevoip/terms/simplevoip-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/simplevoip-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/simplevoip/privacy/simplevoip-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/simplevoip-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/simplevoip/eligibility/simplevoip-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/simplevoip-eligibility.yml
created: '2026-10-28'
description: SimpleVoIP provides cloud‑based voice communication solutions for distributed enterprises and small‑to‑medium businesses. Their platform offers VoIP phone services, AI‑driven call analytics, integration with CRM and POS systems, and customizable deployment options, aiming to simplify communications and improve operational efficiency.
image: https://simplevoip.com/wp-content/uploads/Updated-SV-Logo.png
json_schemas:
- name: EnqueueJobResponse
  property_count: 2
  slug: simplevoip-enqueue-job-response
- name: ModifyMohRequest
  property_count: 4
  slug: simplevoip-modify-moh-request
- name: ModifyTodRulesRequest
  property_count: 2
  slug: simplevoip-modify-tod-rules-request
- name: SendSmsRequest
  property_count: 5
  slug: simplevoip-send-sms-request
- name: SendSmsResponseFailure
  property_count: 2
  slug: simplevoip-send-sms-response-failure
- name: SendSmsResponseSuccess
  property_count: 2
  slug: simplevoip-send-sms-response-success
jsonld:
- class_count: 9
  name: Simplevoip Context
  property_count: 65
  slug: simplevoip-context
layout: provider
modified: '2026-10-28'
name: SimpleVoIP
nav: Providers
network: true
overview: 'SimpleVoIP publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Call Recordings API, CDR API, Music on Hold API, and 2 more. Tagged areas include VoIP, Communications, UCaaS, Artificial Intelligence, and Small Business.


  The SimpleVoIP catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  SimpleVoIP''s developer surface includes authentication, signup flow, documentation, API reference, support, engineering blog, pricing, and 25 more developer resources.'
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: SimpleVoIP API Rules
  rule_count: 59
  severity_counts:
    error: 55
    hint: 0
    info: 2
    warn: 2
  slug: simplevoip-rules
score:
  band: developing
  composite: 52.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.13
      facet: regulatory
      mean: 15.1
      score: 22.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.22
  coverage:
    artifact_dirs: 40
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 22.0
    contract_quality: 73.3
    developer_ergonomics: 45.8
    discoverability: 76.8
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: unknown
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
    score: 0.0
screenshot: https://apis.io/screenshots/simplevoip/simplevoip-2026-11-03T143230.png
security:
- kind: authentication
  name: SimpleVoIP Authentication
  slug: simplevoip-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: SimpleVoIP Domain Security
  slug: simplevoip-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: send-sms
  slug: simplevoip-send-sms
  url: https://artifacts.apis.io/simplevoip/skills/simplevoip-send-sms.md
slug: simplevoip
tags:
- VoIP
- Communications
- UCaaS
- Artificial Intelligence
- Small Business
website: https://simplevoip.com/
---
