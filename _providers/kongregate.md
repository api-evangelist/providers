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
    cli: na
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
  score: 27.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Kongregate Agentic Access
  operation_count: 15
  slug: kongregate-agentic-access
  summary_line: 15 operations · 7 acting
api_count: 1
apis:
- description: Browser-side JavaScript API loaded by script tag from cdn1.kongregate.com. Exposes kongregate.services.* for player identity (getUserId, getUsername, getGameAuthToken, isGuest, showRegistrationBox, re
  name: Kongregate Client JavaScript API
  slug: kongregate-client-javascript-api
- baseURL: https://api.kongregate.com/api
  baseurl_source: declared
  description: The Authenticate.json API from Kongregate — 1 operation(s) for authenticate.json.
  name: Kongregate Authenticate.json API
  slug: kongregate-authenticate-json-api
- baseURL: https://api.kongregate.com/api
  baseurl_source: declared
  description: The Characters.json API from Kongregate — 1 operation(s) for characters.json.
  name: Kongregate Characters.json API
  slug: kongregate-characters-json-api
- baseURL: https://api.kongregate.com/api
  baseurl_source: declared
  description: The Guilds API from Kongregate — 1 operation(s) for guilds.
  name: Kongregate Guilds API
  slug: kongregate-guilds-api
- baseURL: https://api.kongregate.com/api
  baseurl_source: declared
  description: The Guilds.json API from Kongregate — 1 operation(s) for guilds.json.
  name: Kongregate Guilds.json API
  slug: kongregate-guilds-json-api
- baseURL: https://api.kongregate.com/api
  baseurl_source: declared
  description: The High Scores API from Kongregate — 2 operation(s) for high scores.
  name: Kongregate High Scores API
  slug: kongregate-high-scores-api
- baseURL: https://api.kongregate.com/api
  baseurl_source: declared
  description: The Items.json API from Kongregate — 1 operation(s) for items.json.
  name: Kongregate Items.json API
  slug: kongregate-items-json-api
- baseURL: https://api.kongregate.com/api
  baseurl_source: declared
  conformant_ops: 1
  description: The Kongpanions API from Kongregate — 1 operation(s) for kongpanions.
  name: Kongregate Kongpanions API
  slug: kongregate-kongpanions-api
- baseURL: https://api.kongregate.com/api
  baseurl_source: declared
  conformant_ops: 1
  description: The Kongpanions.json API from Kongregate — 1 operation(s) for kongpanions.json.
  name: Kongregate Kongpanions.json API
  slug: kongregate-kongpanions-json-api
- baseURL: https://api.kongregate.com/api
  baseurl_source: declared
  description: The Shared Links API from Kongregate — 2 operation(s) for shared links.
  name: Kongregate Shared Links API
  slug: kongregate-shared-links-api
- baseURL: https://api.kongregate.com/api
  baseurl_source: declared
  description: The Submit Statistics.json API from Kongregate — 1 operation(s) for submit statistics.json.
  name: Kongregate Submit Statistics.json API
  slug: kongregate-submit-statistics-json-api
- baseURL: https://api.kongregate.com/api
  baseurl_source: declared
  description: The Use Item.json API from Kongregate — 1 operation(s) for use item.json.
  name: Kongregate Use Item.json API
  slug: kongregate-use-item-json-api
- baseURL: https://api.kongregate.com/api
  baseurl_source: declared
  conformant_ops: 1
  description: The User Info.json API from Kongregate — 1 operation(s) for user info.json.
  name: Kongregate User Info.json API
  slug: kongregate-user-info-json-api
- baseURL: https://api.kongregate.com/api
  baseurl_source: declared
  description: The User Items.json API from Kongregate — 1 operation(s) for user items.json.
  name: Kongregate User Items.json API
  slug: kongregate-user-items-json-api
artifact_total: 36
asyncapis:
- description: ''
  name: Kongregate Callbacks Webhooks
  slug: kongregate-callbacks-webhooks
collections:
- collection_type: open
  name: api Authenticate.json API
  slug: open-kongregate-authenticate-json-api
- collection_type: open
  name: api Authenticate.json Characters.json API
  slug: open-kongregate-characters-json-api
- collection_type: open
  name: api Authenticate.json Guilds API
  slug: open-kongregate-guilds-api
- collection_type: open
  name: api Authenticate.json Guilds.json API
  slug: open-kongregate-guilds-json-api
- collection_type: open
  name: api Authenticate.json High Scores API
  slug: open-kongregate-high-scores-api
- collection_type: open
  name: api Authenticate.json Items.json API
  slug: open-kongregate-items-json-api
- collection_type: open
  name: api Authenticate.json Kongpanions API
  slug: open-kongregate-kongpanions-api
- collection_type: open
  name: api Authenticate.json Kongpanions.json API
  slug: open-kongregate-kongpanions-json-api
- collection_type: open
  name: api Authenticate.json Shared Links API
  slug: open-kongregate-shared-links-api
- collection_type: open
  name: api Authenticate.json Submit Statistics.json API
  slug: open-kongregate-submit-statistics-json-api
- collection_type: open
  name: api Authenticate.json Use Item.json API
  slug: open-kongregate-use-item-json-api
- collection_type: open
  name: api Authenticate.json User Info.json API
  slug: open-kongregate-user-info-json-api
- collection_type: open
  name: api Authenticate.json User Items.json API
  slug: open-kongregate-user-items-json-api
common:
- group: commercial
  href: https://artifacts.apis.io/kongregate/terms/kongregate-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/kongregate-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/kongregate/privacy/kongregate-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kongregate-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/kongregate/eligibility/kongregate-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/kongregate-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/kongregate/ai-preferences/kongregate-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/kongregate-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/kongregate/data-license/kongregate-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/kongregate-data-license.yml
- group: company
  title: ''
  type: Website
  url: https://www.kongregate.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.kongregate.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.kongregate.com/docs/integration-overview
- group: docs
  title: ''
  type: APIReference
  url: https://docs.kongregate.com/reference/server-api-authenticate
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.kongregate.com/docs/kongregate-launch-101
- group: operate
  title: ''
  type: Support
  url: https://kongregatesupport.zendesk.com/hc/en-us/categories/26688218392717-Developers
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/kongregate
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.kongregate.com/en/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://privacy.kongregate.com/privacy_policy.html
- group: commercial
  title: ''
  type: Pricing
  url: https://www.kongregate.com/en/kreds
- group: start
  title: ''
  type: SignUp
  url: https://www.kongregate.com/en/accounts/new
- group: docs
  href: https://artifacts.apis.io/kongregate/openapi/_original/kongregate-server-api-openapi-original.json
  title: ''
  type: OpenAPI
  url: openapi/_original/kongregate-server-api-openapi-original.json
- group: other
  href: https://artifacts.apis.io/kongregate/overlays/kongregate-server-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/kongregate-server-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/kongregate/llms/kongregate-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kongregate-llms.txt
- group: agent
  href: https://artifacts.apis.io/kongregate/mcp/kongregate-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/kongregate-mcp.yml
- group: agent
  href: https://artifacts.apis.io/kongregate/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/kongregate/agentic-access/kongregate-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/kongregate-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/kongregate/authentication/kongregate-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kongregate-authentication.yml
- group: design
  href: https://artifacts.apis.io/kongregate/conventions/kongregate-conventions.yml
  title: ''
  type: Conventions
  url: conventions/kongregate-conventions.yml
- group: design
  href: https://artifacts.apis.io/kongregate/errors/kongregate-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/kongregate-problem-types.yml
- group: design
  href: https://artifacts.apis.io/kongregate/data-model/kongregate-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kongregate-data-model.yml
- group: design
  href: https://artifacts.apis.io/kongregate/conformance/kongregate-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kongregate-conformance.yml
- group: design
  href: https://artifacts.apis.io/kongregate/lifecycle/kongregate-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/kongregate-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/kongregate/asyncapi/kongregate-callbacks-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/kongregate-callbacks-webhooks.yml
- group: build
  href: https://artifacts.apis.io/kongregate/packages/kongregate-packages.yml
  title: ''
  type: Packages
  url: packages/kongregate-packages.yml
- group: build
  href: https://artifacts.apis.io/kongregate/packages/kongregate-packages.yml
  title: ''
  type: SDKs
  url: packages/kongregate-packages.yml
- group: start
  href: https://artifacts.apis.io/kongregate/sandbox/kongregate-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/kongregate-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/kongregate/well-known/kongregate-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kongregate-well-known.yml
- group: auth
  href: https://artifacts.apis.io/kongregate/security/kongregate-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kongregate-domain-security.yml
created: '2026-07-17'
description: 'Kongregate is a browser-game platform and publisher that hosts thousands of free online games across action, puzzle, RPG, strategy, idle and multiplayer genres. For game developers it operates a two-part developer API: a CDN-delivered client JavaScript API (with Unity WebGL bindings) handling player identity, in-page registration, statistic submission and the Kreds purchase flow; and a server-side REST API at api.kongregate.com that authenticates players, reads and consumes the Kreds virtual-goods inventory, submits statistics, reads lifetime/weekly/daily/friends leaderboards, and registers game-defined guilds and characters. Kongregate monetizes through Kreds, its own virtual currency, and rewards player engagement with badges and collectible Kongpanions. Outbound API callbacks are delivered as HMAC-SHA256 signed requests. Kongregate Inc. is backed by Lightspeed Venture Partners and Uncork Capital.'
image: https://www.kongregate.com/apple-touch-icon.png
layout: provider
modified: '2026-07-19'
name: Kongregate
nav: Providers
network: true
overview: 'Kongregate publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Authenticate.json API, Characters.json API, Guilds API, and 11 more. Tagged areas include Company, Gaming, Games, Game Development, and Browser Games.


  The Kongregate catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Kongregate''s developer surface includes documentation, API reference, getting-started guide, support, pricing, signup flow, authentication, and 27 more developer resources.'
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Kongregate API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: kongregate-rules
score:
  band: developing
  composite: 49.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.3
  coverage:
    artifact_dirs: 32
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 56.1
    developer_ergonomics: 69.2
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 49.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 13
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/kongregate/kongregate-2026-07-25T224157.png
security:
- kind: authentication
  name: Kongregate Authentication
  slug: kongregate-authentication
  summary_line: apiKey · 3 schemes
- kind: domain-security
  name: Kongregate Domain Security
  slug: kongregate-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
skill_count: 4
skills:
- name: Authenticate a Kongregate player
  slug: kongregate-authenticate-player
  url: https://artifacts.apis.io/kongregate/skills/kongregate-authenticate-player.md
- name: Manage Kongregate guilds and characters
  slug: kongregate-guilds-and-characters
  url: https://artifacts.apis.io/kongregate/skills/kongregate-guilds-and-characters.md
- name: Sell and consume Kongregate virtual goods
  slug: kongregate-sell-and-consume-items
  url: https://artifacts.apis.io/kongregate/skills/kongregate-sell-and-consume-items.md
- name: Submit Kongregate statistics and read leaderboards
  slug: kongregate-statistics-and-leaderboards
  url: https://artifacts.apis.io/kongregate/skills/kongregate-statistics-and-leaderboards.md
slug: kongregate
tags:
- Company
- Gaming
- Games
- Game Development
- Browser Games
- Virtual Goods
- Microtransactions
- Leaderboards
- Player Identity
- Unity
- Developer Platform
website: https://www.kongregate.com
---
