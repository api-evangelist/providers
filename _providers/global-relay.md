---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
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
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Global Relay Agentic Access
  operation_count: 8
  slug: global-relay-agentic-access
  summary_line: 8 operations · 8 acting
api_count: 4
apis:
- baseURL: https://conversations.api.globalrelay.com/v2
  baseurl_source: spec
  description: Endpoints for archiving conversations
  name: Global Relay Conversations API
  slug: global-relay-conversations-api
- baseURL: https://email.api.globalrelay.com/v2
  baseurl_source: spec
  description: Endpoints for archiving email messages
  name: Global Relay Email API
  slug: global-relay-email-api
- baseURL: https://events.api.globalrelay.com/v2
  baseurl_source: spec
  description: Endpoints for archiving event cards
  name: Global Relay Events API
  slug: global-relay-events-api
- baseURL: https://conversations.api.globalrelay.com/v2
  baseurl_source: spec
  description: Endpoints for uploading file attachments
  name: Global Relay Files API
  slug: global-relay-files-api
- baseURL: https://voice.api.globalrelay.com/v2
  baseurl_source: spec
  description: Endpoints for archiving voice and video recordings
  name: Global Relay Voice API
  slug: global-relay-voice-api
artifact_total: 31
collections:
- collection_type: open
  name: Global Relay Conversation Archiving API
  slug: open-global-relay-conversation-archiving-api
- collection_type: open
  name: Global Relay Conversation Archiving Conversations API
  slug: open-global-relay-conversations-api
- collection_type: open
  name: Global Relay Conversation Archiving Conversations Email API
  slug: open-global-relay-email-api
- collection_type: open
  name: Global Relay Email Archiving API
  slug: open-global-relay-email-archiving-api
- collection_type: open
  name: Global Relay Event Archiving API
  slug: open-global-relay-event-archiving-api
- collection_type: open
  name: Global Relay Conversation Archiving Conversations Events API
  slug: open-global-relay-events-api
- collection_type: open
  name: Global Relay Conversation Archiving Conversations Files API
  slug: open-global-relay-files-api
- collection_type: open
  name: Global Relay Conversation Archiving Conversations Voice API
  slug: open-global-relay-voice-api
- collection_type: open
  name: Global Relay Voice Archiving API
  slug: open-global-relay-voice-archiving-api
common:
- group: commercial
  href: https://artifacts.apis.io/global-relay/plans/global-relay-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/global-relay-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/global-relay/rate-limits/global-relay-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/global-relay-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/global-relay/finops/global-relay-finops.yml
  title: ''
  type: FinOps
  url: finops/global-relay-finops.yml
- group: other
  href: https://artifacts.apis.io/global-relay/capabilities/global-relay-capability-edges.yml
  title: Global Relay Business Capability Map
  type: CapabilityMap
  url: capabilities/global-relay-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.globalrelay.com/
- group: agent
  href: https://artifacts.apis.io/global-relay/agentic-access/global-relay-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/global-relay-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/global-relay/security/global-relay-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/global-relay-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/global-relay/security/global-relay-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/global-relay-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/global-relay/authentication/global-relay-authentication.yml
  title: ''
  type: Authentication
  url: authentication/global-relay-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/globalrelay
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/global-relay
- group: start
  title: Global Relay Developers
  type: Portal
  url: https://developers.globalrelay.com/
- group: docs
  title: Conversation Archiving
  type: Documentation
  url: https://www.globalrelay.com/connector/conversation-archiving-api/
- group: docs
  title: Event Feed Archiving
  type: Documentation
  url: https://www.globalrelay.com/connector/eventfeed-archiving-api/
- group: docs
  title: Voice Archiving
  type: Documentation
  url: https://www.globalrelay.com/connector/voice-archiving-api/
- group: agent
  title: ''
  type: LlmsText
  url: https://globalrelay.com/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://www.globalrelay.com/resources/blog/
- group: other
  href: https://artifacts.apis.io/global-relay/compliance/global-relay-compliance.yml
  title: ''
  type: Attestations
  url: compliance/global-relay-compliance.yml
created: '2025-01-01'
description: Global Relay is an enterprise-grade archiving and compliance platform for electronic communications including email, instant messaging, voice, video, and collaboration tools across regulated industries. It provides APIs for archiving conversations, emails, voice recordings, and event feeds from social media and collaboration platforms, ensuring organizations meet their compliance and regulatory requirements through secure, tamper-proof archiving with OAuth 2.0 authenticated REST APIs.
finops:
- has_sources: true
  method: generated
  name: Global Relay Finops
  primary_unit: ''
  service_category: Compliance / Archiving
  slug: global-relay-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/global-relay.png
json_schemas:
- name: Global Relay Conversation
  property_count: 5
  slug: global-relay-conversation
- name: Global Relay Email Address
  property_count: 2
  slug: global-relay-email-address
- name: Global Relay Email
  property_count: 11
  slug: global-relay-email
- name: Global Relay Event Card
  property_count: 5
  slug: global-relay-event-card
- name: Global Relay Event
  property_count: 6
  slug: global-relay-event
- name: Global Relay File
  property_count: 4
  slug: global-relay-file
- name: Global Relay Participant
  property_count: 4
  slug: global-relay-participant
- name: Global Relay Voice Record
  property_count: 9
  slug: global-relay-voice-record
jsonld:
- class_count: 31
  name: Global Relay Context
  property_count: 15
  slug: global-relay-context
layout: provider
modified: '2026-05-19'
name: Global Relay
nav: Providers
network: true
overview: 'Global Relay publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Conversations API, Email API, Events API, and 2 more. Tagged areas include Archiving, Compliance, Data Retention, Email Security, and Regulatory Compliance.


  The Global Relay catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Global Relay''s developer surface includes authentication, developer portal, documentation, engineering blog, and 14 more developer resources.'
plans:
- name: Global Relay Plans Pricing
  plan_count: 2
  slug: global-relay-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 1
  name: Global Relay Rate Limits
  slug: global-relay-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Global Relay — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: global-relay-jsonschema-spectral-rules
score:
  band: thin
  composite: 34.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.29
      facet: regulatory
      mean: 15.1
      score: 17.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.25
  coverage:
    artifact_dirs: 20
    catalog_earned: 53.3
    catalog_earned_first_party: 0.0
    catalog_gap: 61.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 9.8
    contract_quality: 63.2
    developer_ergonomics: 32.6
    discoverability: 69.6
    operational_transparency: 9.5
  previous_composite: 34.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 80.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/global-relay/global-relay-2026-06-20T181917.png
security:
- kind: authentication
  name: Global Relay Authentication
  slug: global-relay-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Global Relay Domain Security
  slug: global-relay-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Global Relay Trust Center
  slug: global-relay-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018, HIPAA, FedRAMP, GDPR
slug: global-relay
tags:
- Archiving
- Compliance
- Data Retention
- Email Security
- Regulatory Compliance
website: https://www.globalrelay.com/
---
