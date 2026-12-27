---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    event_surface_described: verified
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
  score: 42.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 24
  human_in_the_loop: 0
  name: Dregs Agentic Access
  operation_count: 59
  slug: dregs-com-agentic-access
  summary_line: 59 operations · 24 acting
api_count: 1
apis:
- baseURL: https://dregs.com
  baseurl_source: declared
  description: Badge rule management
  name: Dregs Badge Rules API
  slug: dregs-com-badge-rules-api
- baseURL: https://dregs.com
  baseurl_source: declared
  description: Notification channel management
  name: Dregs Channels API
  slug: dregs-com-channels-api
- baseURL: https://dregs.com
  baseurl_source: declared
  description: Dashboard summary data
  name: Dregs Dashboard API
  slug: dregs-com-dashboard-api
- baseURL: https://dregs.com
  baseurl_source: declared
  description: Dataset management for analyzers
  name: Dregs Datasets API
  slug: dregs-com-datasets-api
- baseURL: https://dregs.com
  baseurl_source: declared
  description: Devices tracked by Dregs
  name: Dregs Devices API
  slug: dregs-com-devices-api
- baseURL: https://dregs.com
  baseurl_source: declared
  description: Escalation rule management
  name: Dregs Escalation Rules API
  slug: dregs-com-escalation-rules-api
- baseURL: https://dregs.com
  baseurl_source: declared
  description: Escalation management
  name: Dregs Escalations API
  slug: dregs-com-escalations-api
- baseURL: https://dregs.com
  baseurl_source: declared
  description: Event tracking and management endpoints
  name: Dregs Events API
  slug: dregs-com-events-api
- baseURL: https://dregs.com
  baseurl_source: declared
  description: Groups (organizations, teams, workspaces, or whatever your app calls them) that identities belong to
  name: Dregs Groups API
  slug: dregs-com-groups-api
- baseURL: https://dregs.com
  baseurl_source: declared
  description: Identities known to Dregs
  name: Dregs Identities API
  slug: dregs-com-identities-api
- baseURL: https://dregs.com
  baseurl_source: declared
  description: Manage mappings from customer-supplied names to canonical fields and event types
  name: Dregs Mappings API
  slug: dregs-com-mappings-api
artifact_total: 57
asyncapis:
- description: ''
  name: Dregs Com Webhooks
  slug: dregs-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/dregs-com/capabilities/dregs-com-capability-edges.yml
  title: Dregs Business Capability Map
  type: CapabilityMap
  url: capabilities/dregs-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/dregs-com/agentic-access/dregs-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dregs-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/dregs-com/plans/dregs-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dregs-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/dregs-com/rules/dregs-com-rules.yml
  title: ''
  type: Spectral
  url: rules/dregs-com-rules.yml
- group: design
  href: https://artifacts.apis.io/dregs-com/json-ld/dregs-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/dregs-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/dregs-com/vocabulary/dregs-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/dregs-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/dregs-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/dregs-com/asyncapi/dregs-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/dregs-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/dregs-com/data-model/dregs-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/dregs-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/dregs-com/changelog/dregs-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/dregs-com-changelog.yml
- group: auth
  href: https://artifacts.apis.io/dregs-com/authentication/dregs-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dregs-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/dregs-com/errors/dregs-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/dregs-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/dregs-com/conformance/dregs-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dregs-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/dregs-com/llms/dregs-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dregs-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/dregs-com/well-known/dregs-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dregs-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/dregs-com/hosts/dregs-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dregs-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/dregs-com/vendors/dregs-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dregs-com-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://dregs.com/manual/webhooks/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dregs.com/legal/terms/
- group: start
  title: ''
  type: SignUp
  url: https://dregs.com/dashboard/register
- group: auth
  title: ''
  type: Security
  url: https://dregs.com/legal/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dregs.com/legal/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://dregs.com/pricing/
- group: other
  title: ''
  type: Leadership
  url: https://dregs.com/manual/team/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/dregs-sdk/
- group: docs
  title: ''
  type: Documentation
  url: https://dregs.com/guides/
- group: start
  title: ''
  type: GettingStarted
  url: https://dregs.com/manual/getting-started/
- group: docs
  title: ''
  type: APIReference
  url: https://dregs.com/changelog/
- group: auth
  href: https://artifacts.apis.io/dregs-com/security/dregs-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dregs-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dregs.com/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/dregs-sdk/dregs-mcp
created: '2026-11-05'
description: Dregs provides fraud detection and abuse prevention services for SaaS applications. It scores user identities on humanity, authenticity, uniqueness, and behavior to identify bots, duplicate accounts, and malicious activity. The platform offers SDKs, a REST API, notifications, escalations, and autonomous remediation to protect free trials, payment sign‑ups, and overall platform integrity.
finops:
- has_sources: true
  method: derived
  name: Dregs Finops
  primary_unit: subscription
  service_category: ''
  slug: dregs-com-finops
  template: false
image: https://dregs.com/images/og/home.png
json_schemas:
- name: PageV1ChannelDelivery
  property_count: 11
  slug: dregs-com-page-v1-channel-delivery
- name: V1AnalysisCycle
  property_count: 12
  slug: dregs-com-v1-analysis-cycle
- name: V1BadgeRule
  property_count: 11
  slug: dregs-com-v1-badge-rule
- name: V1Channel
  property_count: 7
  slug: dregs-com-v1-channel
- name: V1ChannelWithSecret
  property_count: 8
  slug: dregs-com-v1-channel-with-secret
- name: V1CreateBadgeRuleRequest
  property_count: 6
  slug: dregs-com-v1-create-badge-rule-request
- name: V1CreateChannelRequest
  property_count: 4
  slug: dregs-com-v1-create-channel-request
- name: V1CreateEscalationRuleRequest
  property_count: 7
  slug: dregs-com-v1-create-escalation-rule-request
- name: V1CreateGroupRequest
  property_count: 3
  slug: dregs-com-v1-create-group-request
- name: V1Device
  property_count: 16
  slug: dregs-com-v1-device
- name: V1Discovery
  property_count: 1
  slug: dregs-com-v1-discovery
- name: V1EscalationRulePreview
  property_count: 2
  slug: dregs-com-v1-escalation-rule-preview
- name: V1EscalationRule
  property_count: 12
  slug: dregs-com-v1-escalation-rule
- name: V1Escalation
  property_count: 20
  slug: dregs-com-v1-escalation
- name: V1Group
  property_count: 8
  slug: dregs-com-v1-group
- name: V1IdentityReview
  property_count: 12
  slug: dregs-com-v1-identity-review
- name: V1Identity
  property_count: 15
  slug: dregs-com-v1-identity
- name: V1LinkedIdentity
  property_count: 9
  slug: dregs-com-v1-linked-identity
- name: V1Mapping
  property_count: 6
  slug: dregs-com-v1-mapping
- name: V1PageV1DatasetEntry
  property_count: 8
  slug: dregs-com-v1-page-v1-dataset-entry
- name: V1PageV1Device
  property_count: 8
  slug: dregs-com-v1-page-v1-device
- name: V1PageV1Escalation
  property_count: 8
  slug: dregs-com-v1-page-v1-escalation
- name: V1PageV1Group
  property_count: 8
  slug: dregs-com-v1-page-v1-group
- name: V1PageV1Identity
  property_count: 8
  slug: dregs-com-v1-page-v1-identity
- name: V1PageV1TrackedEvent
  property_count: 8
  slug: dregs-com-v1-page-v1-tracked-event
- name: V1PatchDeviceRequest
  property_count: 1
  slug: dregs-com-v1-patch-device-request
- name: V1PreviewEscalationRuleRequest
  property_count: 1
  slug: dregs-com-v1-preview-escalation-rule-request
- name: V1ScoreHistoryEntry
  property_count: 8
  slug: dregs-com-v1-score-history-entry
- name: V1SetMappingRequest
  property_count: 4
  slug: dregs-com-v1-set-mapping-request
- name: V1TrackRequest
  property_count: 9
  slug: dregs-com-v1-track-request
- name: V1TrackedEvent
  property_count: 12
  slug: dregs-com-v1-tracked-event
- name: V1UpdateBadgeRuleRequest
  property_count: 7
  slug: dregs-com-v1-update-badge-rule-request
- name: V1UpdateChannelRequest
  property_count: 4
  slug: dregs-com-v1-update-channel-request
- name: V1UpdateEscalationRuleRequest
  property_count: 8
  slug: dregs-com-v1-update-escalation-rule-request
- name: V1UpdateGroupRequest
  property_count: 1
  slug: dregs-com-v1-update-group-request
jsonld:
- class_count: 78
  name: Dregs Com Context
  property_count: 202
  slug: dregs-com-context
layout: provider
modified: '2026-11-05'
name: Dregs
nav: Providers
network: true
overview: 'Dregs publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Badge Rules API, Channels API, Dashboard API, and 8 more. Tagged areas include Fraud Prevention, Abuse Prevention, Identity Scoring, Bot Detection, and Account Verification.


  The Dregs catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Dregs'' developer surface includes changelog, authentication, signup flow, pricing, documentation, getting-started guide, API reference, and 24 more developer resources.'
plans:
- name: Dregs Plans Pricing
  plan_count: 3
  slug: dregs-com-plans-pricing
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Dregs API Rules
  rule_count: 59
  severity_counts:
    error: 52
    hint: 0
    info: 3
    warn: 4
  slug: dregs-com-rules
score:
  band: strong
  composite: 56.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.62
  coverage:
    artifact_dirs: 30
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 76.5
    developer_ergonomics: 41.3
    discoverability: 75.0
    operational_transparency: 35.7
  previous_composite: 56.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Dregs Authentication
  slug: dregs-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Dregs Domain Security
  slug: dregs-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: dregs-com-add-dataset-entries
  slug: dregs-com-add-dataset-entries
  url: https://artifacts.apis.io/dregs-com/skills/dregs-com-add-dataset-entries.md
- name: dregs-com-manage-group-identities
  slug: dregs-com-manage-group-identities
  url: https://artifacts.apis.io/dregs-com/skills/dregs-com-manage-group-identities.md
- name: dregs-com-review-identity
  slug: dregs-com-review-identity
  url: https://artifacts.apis.io/dregs-com/skills/dregs-com-review-identity.md
slug: dregs-com
tags:
- Fraud Prevention
- Abuse Prevention
- Identity Scoring
- Bot Detection
- Account Verification
website: https://dregs.com/
---
