---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    event_surface_described: verified
    idempotency: documented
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 52.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: Postfleet Agentic Access
  operation_count: 15
  slug: postfleet-ai-agentic-access
  summary_line: 15 operations · 9 acting
api_count: 1
apis:
- baseURL: /
  baseurl_source: spec
  description: BYO inbound trust report. No mailbox required.
  name: Postfleet Comprehend API
  slug: postfleet-ai-comprehend-api
- baseURL: /
  baseurl_source: spec
  description: Custom sending-domain management (account-plane, paid plan).
  name: Postfleet Domains API
  slug: postfleet-ai-domains-api
- baseURL: /
  baseurl_source: spec
  description: Human-in-the-loop drafts and approvals.
  name: Postfleet Drafts API
  slug: postfleet-ai-drafts-api
- baseURL: /
  baseurl_source: spec
  description: Mailbox provisioning (account-plane).
  name: Postfleet Mailboxes API
  slug: postfleet-ai-mailboxes-api
- baseURL: /
  baseurl_source: spec
  description: Read inbound/outbound messages.
  name: Postfleet Messages API
  slug: postfleet-ai-messages-api
- baseURL: /
  baseurl_source: spec
  description: Direct outbound send with idempotency.
  name: Postfleet Send API
  slug: postfleet-ai-send-api
artifact_total: 23
asyncapis:
- description: ''
  name: Postfleet Ai Webhooks
  slug: postfleet-ai-webhooks
common:
- group: other
  href: https://artifacts.apis.io/postfleet-ai/capabilities/postfleet-ai-capability-edges.yml
  title: Postfleet Business Capability Map
  type: CapabilityMap
  url: capabilities/postfleet-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/postfleet-ai/agentic-access/postfleet-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/postfleet-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/postfleet-ai/plans/postfleet-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/postfleet-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/postfleet-ai/rules/postfleet-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/postfleet-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/postfleet-ai/json-ld/postfleet-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/postfleet-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/postfleet-ai/vocabulary/postfleet-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/postfleet-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/postfleet-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/postfleet-ai/asyncapi/postfleet-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/postfleet-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/postfleet-ai/data-model/postfleet-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/postfleet-ai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/postfleet-ai/changelog/postfleet-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/postfleet-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/postfleet-ai/conventions/postfleet-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/postfleet-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/postfleet-ai/conventions/postfleet-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/postfleet-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/postfleet-ai/authentication/postfleet-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/postfleet-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/postfleet-ai/errors/postfleet-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/postfleet-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/postfleet-ai/conformance/postfleet-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/postfleet-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/postfleet-ai/llms/postfleet-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/postfleet-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/postfleet-ai/well-known/postfleet-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/postfleet-ai-security.txt
- group: auth
  href: https://artifacts.apis.io/postfleet-ai/well-known/postfleet-ai-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/postfleet-ai-api-security.txt
- group: agent
  href: https://artifacts.apis.io/postfleet-ai/well-known/postfleet-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/postfleet-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/postfleet-ai/hosts/postfleet-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/postfleet-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/postfleet-ai/vendors/postfleet-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/postfleet-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/postfleet-ai/packages/postfleet-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/postfleet-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/postfleet-ai/packages/postfleet-ai-packages.yml
  title: ''
  type: Packages
  url: packages/postfleet-ai-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://postfleet.ai/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://postfleet.ai/status
- group: auth
  title: ''
  type: Security
  url: https://postfleet.ai/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://postfleet.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://postfleet.ai/pricing
- group: start
  title: ''
  type: Login
  url: https://postfleet.ai/login
- group: docs
  title: ''
  type: Documentation
  url: https://postfleet.ai/docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://postfleet.ai/changelog
- group: company
  title: ''
  type: Blog
  url: https://postfleet.ai/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://postfleet.ai/docs/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://postfleet.ai/docs/api
- group: auth
  href: https://artifacts.apis.io/postfleet-ai/security/postfleet-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/postfleet-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/postfleet-ai/security/postfleet-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/postfleet-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://postfleet.ai/
created: '2026-11-21'
description: 'postfleet-ai is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
json_schemas:
- name: ComprehendResult
  property_count: 18
  slug: postfleet-ai-comprehend-result
- name: Draft
  property_count: 12
  slug: postfleet-ai-draft
- name: Mailbox
  property_count: 7
  slug: postfleet-ai-mailbox
- name: MessageDetail
  property_count: 20
  slug: postfleet-ai-message-detail
- name: SendRequest
  property_count: 8
  slug: postfleet-ai-send-request
- name: UpdateDraftRequest
  property_count: 4
  slug: postfleet-ai-update-draft-request
jsonld:
- class_count: 27
  name: Postfleet Ai Context
  property_count: 58
  slug: postfleet-ai-context
layout: provider
modified: '2026-11-21'
name: Postfleet
nav: Providers
network: true
overview: 'Postfleet publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Comprehend API, Domains API, Drafts API, and 3 more. Tagged areas include Email Infrastructure, AI Agents, JSON Extraction, and Developer Tools.


  The Postfleet catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Postfleet''s developer surface includes changelog, authentication, pricing, documentation, engineering blog, getting-started guide, API reference, and 30 more developer resources.'
plans:
- name: Postfleet Plans Pricing
  plan_count: 4
  slug: postfleet-ai-plans-pricing
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Postfleet API Rules
  rule_count: 54
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 2
  slug: postfleet-ai-rules
score:
  band: strong
  composite: 56.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.44
  coverage:
    artifact_dirs: 28
    catalog_earned: 57.8
    catalog_earned_first_party: 12.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 73.1
    developer_ergonomics: 50.6
    discoverability: 53.6
    operational_transparency: 45.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 56.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Postfleet Authentication
  slug: postfleet-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Postfleet Domain Security
  slug: postfleet-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Postfleet Vulnerability Disclosure
  slug: postfleet-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: postfleet-ai-domain-setup
  slug: postfleet-ai-domain-setup
  url: https://artifacts.apis.io/postfleet-ai/skills/postfleet-ai-domain-setup.md
- name: postfleet-ai-draft-send
  slug: postfleet-ai-draft-send
  url: https://artifacts.apis.io/postfleet-ai/skills/postfleet-ai-draft-send.md
- name: postfleet-ai-mailboxes-manage
  slug: postfleet-ai-mailboxes-manage
  url: https://artifacts.apis.io/postfleet-ai/skills/postfleet-ai-mailboxes-manage.md
slug: postfleet-ai
tags:
- Email Infrastructure
- AI Agents
- JSON Extraction
- Developer Tools
website: https://postfleet.ai/
---
