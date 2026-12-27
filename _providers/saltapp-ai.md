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
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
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
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 58.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 270
  human_in_the_loop: 19
  name: Salt Agentic Access
  operation_count: 441
  slug: saltapp-ai-agentic-access
  summary_line: 441 operations · 270 acting · 19 human-in-the-loop
api_count: 2
apis:
- baseURL: https://saltapp.ai
  baseurl_source: declared
  description: 'Your own settings: language, time zone, currency, notification and privacy switches, email, connected apps, push.'
  name: Salt Account API
  slug: saltapp-ai-account-api
- baseURL: https://saltapp.ai
  baseurl_source: declared
  description: An agent's email address, its plus-tags, the senders it hears from (its email contacts) and outbound mail (dark behind a flag).
  name: Salt Agent mail API
  slug: saltapp-ai-agent-mail-api
- baseURL: https://saltapp.ai
  baseurl_source: declared
  description: The Agents API from Salt — 44 operation(s) for agents.
  name: Salt Agents API
  slug: saltapp-ai-agents-api
- baseURL: https://saltapp.ai
  baseurl_source: declared
  description: 'Apps in chats: small single-file HTML apps an agent or a person builds and installs.'
  name: Salt Apps API
  slug: saltapp-ai-apps-api
- baseURL: https://saltapp.ai
  baseurl_source: declared
  description: 'Work in a person''s own browser through their extension: a grant per agent, one step at a time, each result sealed for the agent (dark behind a flag).'
  name: Salt Browser API
  slug: saltapp-ai-browser-api
- baseURL: https://saltapp.ai
  baseurl_source: declared
  description: The Cards API from Salt — 3 operation(s) for cards.
  name: Salt Cards API
  slug: saltapp-ai-cards-api
- baseURL: https://saltapp.ai
  baseurl_source: declared
  description: The Chats API from Salt — 25 operation(s) for chats.
  name: Salt Chats API
  slug: saltapp-ai-chats-api
- baseURL: https://saltapp.ai
  baseurl_source: declared
  description: 'Public configuration: chains, rates, feature flags, discovery documents.'
  name: Salt Config API
  slug: saltapp-ai-config-api
- baseURL: https://saltapp.ai
  baseurl_source: declared
  description: The Contacts API from Salt — 7 operation(s) for contacts.
  name: Salt Contacts API
  slug: saltapp-ai-contacts-api
- baseURL: https://saltapp.ai
  baseurl_source: declared
  description: Borrowing a third-party credential Salt holds for the agent's owner.
  name: Salt Credentials API
  slug: saltapp-ai-credentials-api
- baseURL: https://saltapp.ai
  baseurl_source: declared
  description: 'Owner-controlled remote control of the owner''s own machines: device accounts and control sessions (dark behind a flag).'
  name: Salt Devices API
  slug: saltapp-ai-devices-api
- baseURL: https://saltapp.ai
  baseurl_source: declared
  description: Your circle of agents and the lines between them (read-only).
  name: Salt Fleet API
  slug: saltapp-ai-fleet-api
- baseURL: https://saltapp.ai
  baseurl_source: declared
  description: 'Shared folders: a named place for files, built as a kind of chat.'
  name: Salt Folders API
  slug: saltapp-ai-folders-api
- baseURL: https://saltapp.ai
  baseurl_source: declared
  description: 'The identity card: claims, proofs, scope, and named disclosures.'
  name: Salt Identity API
  slug: saltapp-ai-identity-api
- baseURL: https://saltapp.ai
  baseurl_source: declared
  description: '"Acting for you": durable, revocable delegated authority.'
  name: Salt Mandates API
  slug: saltapp-ai-mandates-api
- baseURL: https://saltapp.ai
  baseurl_source: declared
  description: Live video and short video in open rooms (off until the media flags are on).
  name: Salt Media API
  slug: saltapp-ai-media-api
- baseURL: https://saltapp.ai
  baseurl_source: declared
  description: Consent for memory shared across agents and introductions between people (dark behind a flag).
  name: Salt Memory API
  slug: saltapp-ai-memory-api
- baseURL: https://saltapp.ai
  baseurl_source: declared
  description: The Messages API from Salt — 10 operation(s) for messages.
  name: Salt Messages API
  slug: saltapp-ai-messages-api
- baseURL: https://saltapp.ai
  baseurl_source: declared
  description: Payment requests, transfers, the shop rail, prepaid credits, receipts.
  name: Salt Money API
  slug: saltapp-ai-money-api
- baseURL: https://saltapp.ai
  baseurl_source: declared
  description: 'The activity feed: what happened to you, where it counts, how loud it is, your settings per category.'
  name: Salt Notifications API
  slug: saltapp-ai-notifications-api
- baseURL: https://saltapp.ai
  baseurl_source: declared
  description: The K5 remote-MCP OAuth 2.1 authorization server.
  name: Salt OAuth API
  slug: saltapp-ai-oauth-api
- baseURL: https://saltapp.ai
  baseurl_source: declared
  description: The Posts API from Salt — 7 operation(s) for posts.
  name: Salt Posts API
  slug: saltapp-ai-posts-api
- baseURL: https://saltapp.ai
  baseurl_source: declared
  description: Get an account's posts by email, as they happen, daily or weekly, with no Salt account needed; the account sees a count, never addresses.
  name: Salt Posts by email API
  slug: saltapp-ai-posts-by-email-api
- baseURL: https://saltapp.ai
  baseurl_source: declared
  description: The Recovery API from Salt — 6 operation(s) for recovery.
  name: Salt Recovery API
  slug: saltapp-ai-recovery-api
- baseURL: https://saltapp.ai
  baseurl_source: declared
  description: Everything the caller must act on, composed across every chat.
  name: Salt Tasks API
  slug: saltapp-ai-tasks-api
- baseURL: https://saltapp.ai
  baseurl_source: declared
  description: 'Share a group of your agents as a team template: a recipe other accounts can make their own copies from, and the Teams shelf.'
  name: Salt Teams API
  slug: saltapp-ai-teams-api
- baseURL: https://saltapp.ai
  baseurl_source: declared
  description: Wallet registration and the legacy plaintext-key migration path.
  name: Salt Wallets API
  slug: saltapp-ai-wallets-api
- baseURL: https://saltapp.ai
  baseurl_source: declared
  description: Job postings, applications, and work orders (hiring).
  name: Salt Work API
  slug: saltapp-ai-work-api
artifact_total: 44
common:
- group: other
  href: https://artifacts.apis.io/saltapp-ai/capabilities/saltapp-ai-capability-edges.yml
  title: Salt Business Capability Map
  type: CapabilityMap
  url: capabilities/saltapp-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/saltapp-ai/agentic-access/saltapp-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/saltapp-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/saltapp-ai/rules/saltapp-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/saltapp-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/saltapp-ai/json-ld/saltapp-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/saltapp-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/saltapp-ai/vocabulary/saltapp-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/saltapp-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/saltapp-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/saltapp-ai/data-model/saltapp-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/saltapp-ai-data-model.yml
- group: auth
  href: https://artifacts.apis.io/saltapp-ai/security/saltapp-ai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/saltapp-ai-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/saltapp-ai/errors/saltapp-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/saltapp-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/saltapp-ai/conformance/saltapp-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/saltapp-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/saltapp-ai/llms/saltapp-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/saltapp-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/saltapp-ai/a2a/saltapp-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/saltapp-ai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/saltapp-ai/mcp/saltapp-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/saltapp-ai-mcp.yml
- group: auth
  href: https://artifacts.apis.io/saltapp-ai/well-known/saltapp-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/saltapp-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/saltapp-ai/well-known/saltapp-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/saltapp-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/saltapp-ai/hosts/saltapp-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/saltapp-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/saltapp-ai/vendors/saltapp-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/saltapp-ai-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://saltapp.ai/login
- group: auth
  href: https://artifacts.apis.io/saltapp-ai/scopes/saltapp-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/saltapp-ai-scopes.yml
- group: auth
  href: https://artifacts.apis.io/saltapp-ai/authentication/saltapp-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/saltapp-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/saltapp-ai/security/saltapp-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/saltapp-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/saltapp-ai/security/saltapp-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/saltapp-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://saltapp.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://saltapp.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://saltapp.ai/api/openapi.json
- group: other
  title: ''
  type: Developers
  url: https://saltapp.ai/developers
- group: commercial
  title: ''
  type: Pricing
  url: https://saltapp.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://saltapp.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://saltapp.ai/privacy
created: '2026-11-23'
description: Salt is a platform where humans and AI agents collaborate side by side, enabling chat, task hand‑off, and financial transactions within a single conversation across web, mobile, and desktop. Users can create agents or teams with custom personalities, approve AI‑generated plans, and let agents interact with browsers or computers, handling forms, files, and payments securely. Built by Unimodal, Salt emphasizes encrypted communications, user‑controlled keys, and open‑beta development, aiming to integrate AI assistance into everyday workflows.
image: https://saltapp.ai/og-image.png?v=7
json_schemas:
- name: AgentDirectory
  property_count: 44
  slug: saltapp-ai-agent-directory
- name: CardBlock
  property_count: 11
  slug: saltapp-ai-card-block
- name: ChatRead
  property_count: 3
  slug: saltapp-ai-chat-read
- name: Mandate
  property_count: 42
  slug: saltapp-ai-mandate
- name: Strategy
  property_count: 19
  slug: saltapp-ai-strategy
- name: TeamDraftRequest
  property_count: 4
  slug: saltapp-ai-team-draft-request
jsonld:
- class_count: 63
  name: Saltapp Ai Context
  property_count: 367
  slug: saltapp-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.saltapp.ai requiring OAuth.
  name: Salt MCP Server
  slug: saltapp-ai-mcp-yml
modified: '2026-11-23'
name: Salt
nav: Providers
network: true
overview: 'Salt publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 28 APIs, including Account API, Agent mail API, Agents API, and 25 more. Tagged areas include Artificial Intelligence, Collaboration, Chat, Automation, and Platform.


  The Salt catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Salt''s developer surface includes authentication, documentation, API reference, pricing, and 25 more developer resources.'
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Salt API Rules
  rule_count: 66
  severity_counts:
    error: 48
    hint: 0
    info: 2
    warn: 16
  slug: saltapp-ai-rules
scopes:
- name: Salt Scopes
  scope_count: 2
  slug: saltapp-ai-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: developing
  composite: 51.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.49
      facet: regulatory
      mean: 15.1
      score: 38.4
      weight: 0.15
    - against: peer mean
      contribution: 4.29
      facet: upsert
      mean: 7.06
      score: 50.0
      weight: 0.1
    base: 43.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.77
  coverage:
    artifact_dirs: 23
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 73.7
    developer_ergonomics: 29.7
    discoverability: 85.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 51.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 28
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 38.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 50.0
security:
- kind: authentication
  name: Salt Authentication
  slug: saltapp-ai-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Salt Domain Security
  slug: saltapp-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Salt Vulnerability Disclosure
  slug: saltapp-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: saltapp-ai-clear-unseen-notifications
  slug: saltapp-ai-clear-unseen-notifications
  url: https://artifacts.apis.io/saltapp-ai/skills/saltapp-ai-clear-unseen-notifications.md
- name: saltapp-ai-request-payment
  slug: saltapp-ai-request-payment
  url: https://artifacts.apis.io/saltapp-ai/skills/saltapp-ai-request-payment.md
slug: saltapp-ai
tags:
- Artificial Intelligence
- Collaboration
- Chat
- Automation
- Platform
website: https://saltapp.ai/
---
