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
  score: 41.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: QR Manager Agentic Access
  operation_count: 12
  slug: qr-manager-ai-agentic-access
  summary_line: 12 operations · 7 acting
api_count: 1
apis:
- baseURL: https://qr-manager.ai/api/v1
  baseurl_source: declared
  description: Scan analytics for individual QR codes and your account.
  name: QR Manager Analytics API
  slug: qr-manager-ai-analytics-api
- baseURL: https://qr-manager.ai/api/v1
  baseurl_source: declared
  description: Organise QR codes into folders.
  name: QR Manager Folders API
  slug: qr-manager-ai-folders-api
- baseURL: https://qr-manager.ai/api/v1
  baseurl_source: declared
  description: Per-QR email notification thresholds.
  name: QR Manager Notifications API
  slug: qr-manager-ai-notifications-api
- baseURL: https://qr-manager.ai/api/v1
  baseurl_source: declared
  description: Create, retrieve, update, and delete QR codes.
  name: QR Manager QR Codes API
  slug: qr-manager-ai-qr-codes-api
artifact_total: 18
common:
- group: agent
  href: https://artifacts.apis.io/qr-manager-ai/agentic-access/qr-manager-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/qr-manager-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/qr-manager-ai/rules/qr-manager-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/qr-manager-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/qr-manager-ai/json-ld/qr-manager-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/qr-manager-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/qr-manager-ai/vocabulary/qr-manager-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/qr-manager-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/qr-manager-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/qr-manager-ai/data-model/qr-manager-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/qr-manager-ai-data-model.yml
- group: auth
  href: https://artifacts.apis.io/qr-manager-ai/security/qr-manager-ai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/qr-manager-ai-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/qr-manager-ai/errors/qr-manager-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/qr-manager-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/qr-manager-ai/conformance/qr-manager-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/qr-manager-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/qr-manager-ai/well-known/qr-manager-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/qr-manager-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/qr-manager-ai/hosts/qr-manager-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/qr-manager-ai-hosts.yml
- group: auth
  href: https://artifacts.apis.io/qr-manager-ai/authentication/qr-manager-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/qr-manager-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/qr-manager-ai/security/qr-manager-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/qr-manager-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/qr-manager-ai/security/qr-manager-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/qr-manager-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://qr-manager.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://qr-manager.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://qr-manager.ai/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://qr-manager.ai/docs/getting-started/user
- group: operate
  title: ''
  type: Support
  url: https://qr-manager.ai/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://qr-manager.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://qr-manager.ai/terms
created: '2026-11-22'
description: QR Manager provides an AI‑native platform for creating, managing and analyzing dynamic QR codes and short links. It integrates with major AI tools such as Claude, ChatGPT, Glean and Cursor via the Model Context Protocol (MCP), allowing users to generate, update and retrieve QR data through natural‑language commands. The service offers real‑time analytics, customizable branding, batch CSV uploads, role‑based access, and a free tier with five QR codes and ten short links, targeting businesses, marketers and developers seeking seamless QR‑based workflows.
json_schemas:
- name: AccountAnalyticsResponse
  property_count: 18
  slug: qr-manager-ai-account-analytics-response
- name: CreateQrCodeBody
  property_count: 44
  slug: qr-manager-ai-create-qr-code-body
- name: QrAnalyticsResponse
  property_count: 23
  slug: qr-manager-ai-qr-analytics-response
- name: QrCode
  property_count: 36
  slug: qr-manager-ai-qr-code
- name: UpdateNotificationsBody
  property_count: 4
  slug: qr-manager-ai-update-notifications-body
- name: UpdateQrCodeBody
  property_count: 43
  slug: qr-manager-ai-update-qr-code-body
jsonld:
- class_count: 20
  name: Qr Manager Ai Context
  property_count: 85
  slug: qr-manager-ai-context
layout: provider
modified: '2026-11-22'
name: QR Manager
nav: Providers
network: true
overview: 'QR Manager publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Analytics API, Folders API, Notifications API, and 1 more. Tagged areas include Company.


  The QR Manager catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  QR Manager''s developer surface includes authentication, documentation, API reference, getting-started guide, support, and 16 more developer resources.'
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: QR Manager API Rules
  rule_count: 59
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 1
  slug: qr-manager-ai-rules
score:
  band: developing
  composite: 43.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.53
  coverage:
    artifact_dirs: 18
    catalog_earned: 55.8
    catalog_earned_first_party: 0.0
    catalog_gap: 59.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 80.2
    developer_ergonomics: 45.9
    discoverability: 53.6
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 43.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: QR Manager Authentication
  slug: qr-manager-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: QR Manager Domain Security
  slug: qr-manager-ai-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: QR Manager Vulnerability Disclosure
  slug: qr-manager-ai-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 2
skills:
- name: qr-manager-ai-create-qr-code
  slug: qr-manager-ai-create-qr-code
  url: https://artifacts.apis.io/qr-manager-ai/skills/qr-manager-ai-create-qr-code.md
- name: qr-manager-ai-manage-folders
  slug: qr-manager-ai-manage-folders
  url: https://artifacts.apis.io/qr-manager-ai/skills/qr-manager-ai-manage-folders.md
slug: qr-manager-ai
tags:
- Company
website: https://qr-manager.ai/
---
