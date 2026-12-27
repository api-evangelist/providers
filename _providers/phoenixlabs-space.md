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
    consent_identity: signal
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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 46.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 18
  human_in_the_loop: 2
  name: Phoenix Labs Agentic Access
  operation_count: 26
  slug: phoenixlabs-space-agentic-access
  summary_line: 26 operations · 18 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.phoenixlabs.space
  baseurl_source: declared
  description: The Agents API from Phoenix Labs — 1 operation(s) for agents.
  name: Phoenix Labs Agents API
  slug: phoenixlabs-space-agents-api
- baseURL: https://api.phoenixlabs.space
  baseurl_source: declared
  description: The Balance API from Phoenix Labs — 5 operation(s) for balance.
  name: Phoenix Labs Balance API
  slug: phoenixlabs-space-balance-api
- baseURL: https://api.phoenixlabs.space
  baseurl_source: declared
  description: The Cloud Restore API from Phoenix Labs — 6 operation(s) for cloud restore.
  name: Phoenix Labs Cloud Restore API
  slug: phoenixlabs-space-cloud-restore-api
- baseURL: https://api.phoenixlabs.space
  baseurl_source: declared
  description: The Connect API from Phoenix Labs — 5 operation(s) for connect.
  name: Phoenix Labs Connect API
  slug: phoenixlabs-space-connect-api
- baseURL: https://api.phoenixlabs.space
  baseurl_source: declared
  description: The Motion API from Phoenix Labs — 6 operation(s) for motion.
  name: Phoenix Labs Motion API
  slug: phoenixlabs-space-motion-api
artifact_total: 15
common:
- group: other
  href: https://artifacts.apis.io/phoenixlabs-space/capabilities/phoenixlabs-space-capability-edges.yml
  title: Phoenix Labs Business Capability Map
  type: CapabilityMap
  url: capabilities/phoenixlabs-space-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/phoenixlabs-space/agentic-access/phoenixlabs-space-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/phoenixlabs-space-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/phoenixlabs-space/rules/phoenixlabs-space-rules.yml
  title: ''
  type: Spectral
  url: rules/phoenixlabs-space-rules.yml
- group: design
  href: https://artifacts.apis.io/phoenixlabs-space/json-ld/phoenixlabs-space-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/phoenixlabs-space-context.jsonld
- group: design
  href: https://artifacts.apis.io/phoenixlabs-space/vocabulary/phoenixlabs-space-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/phoenixlabs-space-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/phoenixlabs-space/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/phoenixlabs-space/data-model/phoenixlabs-space-data-model.yml
  title: ''
  type: DataModel
  url: data-model/phoenixlabs-space-data-model.yml
- group: design
  href: https://artifacts.apis.io/phoenixlabs-space/errors/phoenixlabs-space-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/phoenixlabs-space-problem-types.yml
- group: design
  href: https://artifacts.apis.io/phoenixlabs-space/conformance/phoenixlabs-space-conformance.yml
  title: ''
  type: Conformance
  url: conformance/phoenixlabs-space-conformance.yml
- group: agent
  href: https://artifacts.apis.io/phoenixlabs-space/llms/phoenixlabs-space-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/phoenixlabs-space-llms.txt
- group: agent
  href: https://artifacts.apis.io/phoenixlabs-space/well-known/phoenixlabs-space-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/phoenixlabs-space-well-known.yml
- group: other
  href: https://artifacts.apis.io/phoenixlabs-space/hosts/phoenixlabs-space-hosts.yml
  title: ''
  type: Hosts
  url: hosts/phoenixlabs-space-hosts.yml
- group: other
  href: https://artifacts.apis.io/phoenixlabs-space/vendors/phoenixlabs-space-vendors.yml
  title: ''
  type: Vendors
  url: vendors/phoenixlabs-space-vendors.yml
- group: auth
  href: https://artifacts.apis.io/phoenixlabs-space/authentication/phoenixlabs-space-authentication.yml
  title: ''
  type: Authentication
  url: authentication/phoenixlabs-space-authentication.yml
- group: auth
  href: https://artifacts.apis.io/phoenixlabs-space/security/phoenixlabs-space-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/phoenixlabs-space-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://phoenixlabs.space/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://phoenixlabs.space/developers
- group: docs
  title: ''
  type: Documentation
  url: https://phoenixlabs.space/developers
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://phoenixlabs.space/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://phoenixlabs.space/terms
created: '2026-11-20'
description: Phoenix Labs makes video tools that restore and upscale old footage, offering both desktop software and cloud services. Founded by an anonymous computer‑science graduate, the company provides Upscaler, Cloud Restore, Motion, Editor, and Local AI, with transparent pricing via Lemon Squeezy and support at support@phoenixlabs.space. It is not related to the video‑game studio of the same name.
image: https://phoenixlabs.space/assets/social/phoenix-labs.jpg
json_schemas:
- name: Clip
  property_count: 11
  slug: phoenixlabs-space-clip
- name: RestoreJob
  property_count: 7
  slug: phoenixlabs-space-restore-job
- name: RestoreRequest
  property_count: 4
  slug: phoenixlabs-space-restore-request
- name: Wallet
  property_count: 6
  slug: phoenixlabs-space-wallet
jsonld:
- class_count: 6
  name: Phoenixlabs Space Context
  property_count: 32
  slug: phoenixlabs-space-context
layout: provider
modified: '2026-11-20'
name: Phoenix Labs
nav: Providers
network: true
overview: 'Phoenix Labs publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Agents API, Balance API, Cloud Restore API, and 2 more. Tagged areas include Video Restoration, Video Upscaling, and Private AI Chat.


  The Phoenix Labs catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Phoenix Labs'' developer surface includes authentication, documentation, and 18 more developer resources.'
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Phoenix Labs API Rules
  rule_count: 51
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 4
  slug: phoenixlabs-space-rules
score:
  band: thin
  composite: 38.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.15
  coverage:
    artifact_dirs: 21
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 69.9
    developer_ergonomics: 36.5
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 38.1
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
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Phoenix Labs Authentication
  slug: phoenixlabs-space-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Phoenix Labs Domain Security
  slug: phoenixlabs-space-domain-security
  summary_line: TLSv1.3
skill_count: 1
skills:
- name: phoenixlabs-space-restore
  slug: phoenixlabs-space-restore
  url: https://artifacts.apis.io/phoenixlabs-space/skills/phoenixlabs-space-restore.md
slug: phoenixlabs-space
tags:
- Video Restoration
- Video Upscaling
- Private AI Chat
website: https://phoenixlabs.space/
---
