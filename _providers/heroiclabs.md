---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  - sandbox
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
    cli: half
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
    openapi_examples: false
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 241
  human_in_the_loop: 5
  name: Heroic Labs Agentic Access
  operation_count: 310
  slug: heroiclabs-agentic-access
  summary_line: 310 operations · 241 acting · 5 human-in-the-loop
api_count: 4
apis:
- baseURL: https://127.0.0.1:7350
  baseurl_source: declared
  description: The Nakama API is the core REST and WebSocket API for Heroic Labs' open-source game backend server. It provides endpoints for user authentication (social, device, email, and custom), account managemen
  name: Nakama API
  phrasing_intents:
  - id: Nakama_Healthcheck
    intent: Check the Nakama server health
    question: Is the Nakama server up and responding?
  - id: Nakama_GetAccount
    intent: Get the current user's account
    question: What username and display name does the signed-in user have?
  - id: Nakama_DeleteAccount
    intent: Delete the current user's account
    question: How do I permanently delete my Nakama account?
  - id: Nakama_UpdateAccount
    intent: Update the current user's account
    question: How do I change my display name or avatar on Nakama?
  - id: Nakama_AuthenticateApple
    intent: Sign in or register with Apple ID
    question: How do I log in to Nakama with my Apple ID?
  - id: Nakama_AuthenticateCustom
    intent: Sign in or register with a custom ID
    question: How do I log in to Nakama with my own custom user ID?
  - id: Nakama_AuthenticateDevice
    intent: Sign in or register with a device ID
    question: How do I log in to Nakama using my device's identifier?
  - id: Nakama_AuthenticateEmail
    intent: Sign in or register with email and password
    question: How do I log in to Nakama with my email and password?
  phrasing_ops: 87
  slug: nakama-api
- description: The Satori API is Heroic Labs' LiveOps platform API enabling game developers to manage live operations including feature flags, A/B experiments, audiences, and scheduled events without redeploying gam
  name: Satori API
  slug: satori-api
- baseURL: https://127.0.0.1:7350
  baseurl_source: declared
  description: The Console API from Heroic Labs — 73 operation(s) for console.
  name: Heroic Labs Console API
  phrasing_intents:
  - id: ListAccounts
    intent: List user accounts
    question: How do I find all the player accounts in the console?
  - id: DeleteAccounts
    intent: Delete all user accounts
    question: How do I wipe every player account from the console at once?
  - id: ImportAccountFull
    intent: Import a full account export
    question: How do I restore a player account from a full export file?
  - id: ListAccountNotes
    intent: List notes on an account
    question: What notes have been written on a player's account?
  - id: AddAccountNote
    intent: Add a note to an account
    question: How do I leave a note on a player's account?
  - id: DeleteAccountNote
    intent: Delete a note from an account
    question: How do I remove a note from a player's account?
  - id: GetWalletLedger
    intent: Get a player's wallet transaction history
    question: What has a player spent or earned in their wallet?
  - id: GetAccount
    intent: Get detailed information about one account
    question: What are the full details of a single player account?
  phrasing_ops: 92
  slug: heroiclabs-console-api
- baseURL: https://127.0.0.1:7350
  baseurl_source: declared
  description: The Rpc API from Heroic Labs — 131 operation(s) for rpc.
  name: Heroic Labs Rpc API
  slug: heroiclabs-rpc-api
artifact_total: 35
asyncapis:
- description: ''
  name: Heroiclabs Nakama Realtime Events
  slug: heroiclabs-nakama-realtime-events
collections:
- collection_type: open
  name: Hiro RPC Console API
  slug: open-heroiclabs-console-api
- collection_type: open
  name: Hiro RPC Console Nakama API
  slug: open-heroiclabs-nakama-api
- collection_type: open
  name: Hiro Console Rpc API
  slug: open-heroiclabs-rpc-api
common:
- group: other
  href: https://artifacts.apis.io/heroiclabs/overlays/heroiclabs-nakama-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/heroiclabs-nakama-overlay.yaml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/heroiclabs/nakama/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/heroiclabs/nakama/releases
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/heroiclabs/nakama/blob/master/LICENSE
- group: agent
  href: https://artifacts.apis.io/heroiclabs/agentic-access/heroiclabs-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/heroiclabs-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/heroiclabs/security/heroiclabs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/heroiclabs-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/heroiclabs/authentication/heroiclabs-authentication.yml
  title: ''
  type: Authentication
  url: authentication/heroiclabs-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://heroiclabs.com/
- group: docs
  title: ''
  type: Documentation
  url: https://heroiclabs.com/docs/nakama/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/heroiclabs
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/heroic-labs
- group: company
  title: ''
  type: Blog
  url: https://heroiclabs.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://heroiclabs.com/pricing/
- group: operate
  title: ''
  type: StatusPage
  url: https://heroiclabs.com/docs/nakama/getting-started/console/status/
- group: other
  title: ''
  type: X
  url: https://twitter.com/heroicdev
- group: operate
  title: ''
  type: Forums
  url: https://forum.heroiclabs.com/
- group: commercial
  href: https://artifacts.apis.io/heroiclabs/plans/heroiclabs-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/heroiclabs-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/heroiclabs/rate-limits/heroiclabs-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/heroiclabs-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/heroiclabs/finops/heroiclabs-finops.yml
  title: ''
  type: FinOps
  url: finops/heroiclabs-finops.yml
- group: design
  href: https://artifacts.apis.io/heroiclabs/vocabulary/heroiclabs-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/heroiclabs-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/heroiclabs/json-ld/heroiclabs-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/heroiclabs-context.jsonld
- group: start
  title: ''
  type: DeveloperPortal
  url: https://heroiclabs.com/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://heroiclabs.com/docs/nakama/
- group: start
  title: ''
  type: GettingStarted
  url: https://heroiclabs.com/docs/nakama/getting-started/
- group: operate
  title: ''
  type: Support
  url: https://forum.heroiclabs.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/heroiclabs
- group: start
  title: ''
  type: SignUp
  url: https://cloud.heroiclabs.com/register
- group: start
  title: ''
  type: Login
  url: https://cloud.heroiclabs.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://heroiclabs.com/tos.txt
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://heroiclabs.com/privacypolicy.txt
- group: build
  href: https://artifacts.apis.io/heroiclabs/packages/heroiclabs-packages.yml
  title: ''
  type: Packages
  url: packages/heroiclabs-packages.yml
- group: build
  href: https://artifacts.apis.io/heroiclabs/packages/heroiclabs-packages.yml
  title: ''
  type: SDKs
  url: packages/heroiclabs-packages.yml
- group: agent
  href: https://artifacts.apis.io/heroiclabs/mcp/heroiclabs-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/heroiclabs-mcp.yml
- group: agent
  href: https://artifacts.apis.io/heroiclabs/llms/heroiclabs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/heroiclabs-llms.txt
- group: other
  href: https://artifacts.apis.io/heroiclabs/grpc/heroiclabs-nakama-realtime.proto
  title: ''
  type: Protobuf
  url: grpc/heroiclabs-nakama-realtime.proto
- group: design
  href: https://artifacts.apis.io/heroiclabs/conformance/heroiclabs-conformance.yml
  title: ''
  type: Conformance
  url: conformance/heroiclabs-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://heroiclabs.com/docs/heroic-cloud/enterprise/privacy-compliance/
- group: design
  href: https://artifacts.apis.io/heroiclabs/errors/heroiclabs-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/heroiclabs-problem-types.yml
- group: design
  href: https://artifacts.apis.io/heroiclabs/lifecycle/heroiclabs-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/heroiclabs-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/heroiclabs/changelog/heroiclabs-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/heroiclabs-changelog.yml
- group: build
  href: https://artifacts.apis.io/heroiclabs/cli/heroiclabs-cli.yml
  title: ''
  type: CLI
  url: cli/heroiclabs-cli.yml
- group: start
  href: https://artifacts.apis.io/heroiclabs/sandbox/heroiclabs-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/heroiclabs-sandbox.yml
- group: design
  href: https://artifacts.apis.io/heroiclabs/conventions/heroiclabs-conventions.yml
  title: ''
  type: Conventions
  url: conventions/heroiclabs-conventions.yml
- group: design
  href: https://artifacts.apis.io/heroiclabs/data-model/heroiclabs-data-model.yml
  title: ''
  type: DataModel
  url: data-model/heroiclabs-data-model.yml
- group: design
  href: https://artifacts.apis.io/heroiclabs/asyncapi/heroiclabs-nakama-realtime-events.yml
  title: ''
  type: Webhooks
  url: asyncapi/heroiclabs-nakama-realtime-events.yml
- group: agent
  href: https://artifacts.apis.io/heroiclabs/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/heroiclabs/terms/heroiclabs-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/heroiclabs-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/heroiclabs/privacy/heroiclabs-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/heroiclabs-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/heroiclabs/compliance/heroiclabs-compliance.yml
  title: ''
  type: Attestations
  url: compliance/heroiclabs-compliance.yml
- group: other
  href: https://artifacts.apis.io/heroiclabs/eligibility/heroiclabs-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/heroiclabs-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/heroiclabs/ai-preferences/heroiclabs-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/heroiclabs-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/heroiclabs/data-license/heroiclabs-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/heroiclabs-data-license.yml
created: '2026-06-12'
description: Heroic Labs is the company behind Nakama, a leading open-source game backend server providing a comprehensive REST, WebSocket, and gRPC API for building scalable multiplayer and social games. The platform delivers essential backend services including real-time matchmaking, leaderboards, tournaments, chat, friend systems, and presence tracking. Nakama exposes its functionality via RESTful HTTP endpoints, real-time WebSocket connections, and gRPC, with server runtime support for custom logic in Go, TypeScript, and Lua. Heroic Labs also offers Heroic Cloud as a fully managed deployment platform and Satori as a LiveOps product for feature flags, A/B experiments, and live events.
examples:
- key_count: 3
  name: Heroic Labs Authenticate Email Example
  slug: heroiclabs-authenticate-email-example
- key_count: 3
  name: Heroic Labs Create Match Example
  slug: heroiclabs-create-match-example
- key_count: 3
  name: Heroic Labs List Leaderboard Records Example
  slug: heroiclabs-list-leaderboard-records-example
- key_count: 3
  name: Heroic Labs Send Event Example
  slug: heroiclabs-send-event-example
- key_count: 3
  name: Heroic Labs Write Storage Object Example
  slug: heroiclabs-write-storage-object-example
finops:
- has_sources: true
  method: derived
  name: Heroic Labs Finops
  primary_unit: subscription
  service_category: ''
  slug: heroiclabs-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/heroiclabs.png
json_schemas:
- name: apiAccount
  property_count: 7
  slug: apiAccount
- name: apiChannelMessage
  property_count: 13
  slug: apiChannelMessage
- name: apiFriend
  property_count: 4
  slug: apiFriend
- name: apiGroup
  property_count: 12
  slug: apiGroup
- name: apiLeaderboardRecord
  property_count: 12
  slug: apiLeaderboardRecord
- name: apiMatch
  property_count: 6
  slug: apiMatch
- name: apiNotification
  property_count: 7
  slug: apiNotification
- name: apiSession
  property_count: 3
  slug: apiSession
- name: apiStorageObject
  property_count: 9
  slug: apiStorageObject
- name: apiTournament
  property_count: 21
  slug: apiTournament
jsonld:
- class_count: 0
  name: Heroiclabs Context
  property_count: 54
  slug: heroiclabs-context
layout: provider
modified: '2026-08-08'
name: Heroic Labs
nav: Providers
network: true
overview: 'Heroic Labs publishes 4 API contracts indexed on the [APIs.io](https://apis.io/) network, including Nakama API, Console API, Rpc API, and 1 more. Tagged areas include Game Backend, Multiplayer, Real-Time, WebSocket, and Matchmaking.


  The Heroic Labs catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Heroic Labs'' developer surface includes authentication, documentation, engineering blog, pricing, API reference, getting-started guide, support, and 45 more developer resources.'
plans:
- name: Heroic Labs Plans Pricing
  plan_count: 4
  slug: heroiclabs-plans-pricing
- name: Heroic Labs Price Estimates
  plan_count: 0
  slug: heroiclabs-price-estimates
random_paper: 12
rate_limits:
- limit_count: 6
  name: Heroic Labs Rate Limits
  slug: heroiclabs-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Heroic Labs — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: heroiclabs-jsonschema-spectral-rules
score:
  band: strong
  composite: 63.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.89
      facet: regulatory
      mean: 15.1
      score: 21.0
      weight: 0.15
    - against: base
      contribution: -3.8
      facet: open_source
      score: 25.0
      weight: 0.1
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 62.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.26
  coverage:
    artifact_dirs: 45
    catalog_earned: 73.8
    catalog_earned_first_party: 12.0
    catalog_gap: 41.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 79.8
    contract_governance: 41.7
    contract_quality: 54.7
    developer_ergonomics: 80.8
    discoverability: 78.6
    operational_transparency: 33.3
  open_source:
    applies: true
    score: 25.0
  previous_composite: 63.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
screenshot: https://apis.io/screenshots/heroiclabs/heroiclabs-2026-07-25T221028.png
security:
- kind: authentication
  name: Heroic Labs Authentication
  slug: heroiclabs-authentication
  summary_line: apiKey/http · 4 schemes
- kind: domain-security
  name: Heroic Labs Domain Security
  slug: heroiclabs-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 3
skills:
- name: Authenticate a player and read their account
  slug: heroiclabs-authenticate-and-get-account
  url: https://artifacts.apis.io/heroiclabs/skills/heroiclabs-authenticate-and-get-account.md
- name: Read and write player storage objects
  slug: heroiclabs-read-write-storage
  url: https://artifacts.apis.io/heroiclabs/skills/heroiclabs-read-write-storage.md
- name: Submit and read a leaderboard score
  slug: heroiclabs-submit-leaderboard-score
  url: https://artifacts.apis.io/heroiclabs/skills/heroiclabs-submit-leaderboard-score.md
slug: heroiclabs
tags:
- Game Backend
- Multiplayer
- Real-Time
- WebSocket
- Matchmaking
- Leaderboards
- Social Gaming
- Open Source
- LiveOps
- gRPC
website: https://heroiclabs.com/
---
