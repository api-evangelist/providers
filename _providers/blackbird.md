---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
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
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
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
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Blackbird Agentic Access
  operation_count: 25
  slug: blackbird-agentic-access
  summary_line: 25 operations · 5 acting
api_count: 1
apis:
- baseURL: https://api.blackbird.xyz/flynet/v1
  baseurl_source: declared
  description: The App API from Blackbird — 1 operation(s) for app.
  name: Blackbird App API
  slug: blackbird-app-api
- baseURL: https://api.blackbird.xyz/flynet/v1
  baseurl_source: declared
  description: The Challenges API from Blackbird — 1 operation(s) for challenges.
  name: Blackbird Challenges API
  slug: blackbird-challenges-api
- baseURL: https://api.blackbird.xyz/flynet/v1
  baseurl_source: declared
  description: Filtered visit records.
  name: Blackbird Check-ins API
  slug: blackbird-check-ins-api
- baseURL: https://api.blackbird.xyz/flynet/v1
  baseurl_source: declared
  description: Physical venues and open hours.
  name: Blackbird Locations API
  slug: blackbird-locations-api
- baseURL: https://api.blackbird.xyz/flynet/v1
  baseurl_source: declared
  description: Per-(member, restaurant) loyalty records carrying check-in counts and tiers.
  name: Blackbird Memberships API
  slug: blackbird-memberships-api
- baseURL: https://api.blackbird.xyz/flynet/v1
  baseurl_source: declared
  description: Payment Intents for FLY-funded payments.
  name: Blackbird Payments API
  slug: blackbird-payments-api
- baseURL: https://api.blackbird.xyz/flynet/v1
  baseurl_source: declared
  description: Brand-level restaurant discovery.
  name: Blackbird Restaurants API
  slug: blackbird-restaurants-api
- baseURL: https://api.blackbird.xyz/flynet/v1
  baseurl_source: declared
  description: The Rewards API from Blackbird — 2 operation(s) for rewards.
  name: Blackbird Rewards API
  slug: blackbird-rewards-api
- baseURL: https://api.blackbird.xyz/flynet/v1
  baseurl_source: declared
  description: The Specials API from Blackbird — 1 operation(s) for specials.
  name: Blackbird Specials API
  slug: blackbird-specials-api
- baseURL: https://api.blackbird.xyz/flynet/v1
  baseurl_source: declared
  description: The authenticated member — profile, status, wallets, tags, and check-in history. Subject resolved from the token.
  name: Blackbird Users API
  slug: blackbird-users-api
artifact_total: 29
collections:
- collection_type: open
  name: Flynet App API
  slug: open-blackbird-app-api
- collection_type: open
  name: Flynet App Challenges API
  slug: open-blackbird-challenges-api
- collection_type: open
  name: Flynet App Check-ins API
  slug: open-blackbird-check-ins-api
- collection_type: open
  name: Flynet App Locations API
  slug: open-blackbird-locations-api
- collection_type: open
  name: Flynet App Memberships API
  slug: open-blackbird-memberships-api
- collection_type: open
  name: Flynet App Payments API
  slug: open-blackbird-payments-api
- collection_type: open
  name: Flynet App Restaurants API
  slug: open-blackbird-restaurants-api
- collection_type: open
  name: Flynet App Rewards API
  slug: open-blackbird-rewards-api
- collection_type: open
  name: Flynet App Specials API
  slug: open-blackbird-specials-api
- collection_type: open
  name: Flynet App Users API
  slug: open-blackbird-users-api
common:
- group: company
  title: ''
  type: Blog
  url: https://www.blackbird.xyz/blog
- group: other
  href: https://artifacts.apis.io/blackbird/capabilities/blackbird-capability-edges.yml
  title: Blackbird Business Capability Map
  type: CapabilityMap
  url: capabilities/blackbird-capability-edges.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.blackbird.xyz/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.blackbird.xyz/privacy
- group: company
  title: ''
  type: About
  url: https://www.blackbird.xyz/about
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.blackbird.xyz/partnerhelp
- group: other
  href: https://artifacts.apis.io/blackbird/overlays/blackbird-flynet-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/blackbird-flynet-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://blackbird.xyz
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.flynet.org
- group: docs
  title: ''
  type: Documentation
  url: https://docs.flynet.org
- group: docs
  title: ''
  type: APIReference
  url: https://docs.flynet.org/api-reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.flynet.org/getting-started
- group: operate
  title: ''
  type: Support
  url: https://docs.flynet.org/resources/support
- group: company
  title: ''
  type: Blog
  url: https://www.thesupersonic.blackbird.xyz
- group: start
  title: ''
  type: SignUp
  url: https://docs.flynet.org/resources/request-access
- group: auth
  href: https://artifacts.apis.io/blackbird/authentication/blackbird-authentication.yml
  title: ''
  type: Authentication
  url: authentication/blackbird-authentication.yml
- group: auth
  href: https://artifacts.apis.io/blackbird/scopes/blackbird-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/blackbird-scopes.yml
- group: design
  href: https://artifacts.apis.io/blackbird/conventions/blackbird-conventions.yml
  title: ''
  type: Conventions
  url: conventions/blackbird-conventions.yml
- group: design
  href: https://artifacts.apis.io/blackbird/conventions/blackbird-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/blackbird-conventions.yml
- group: design
  href: https://artifacts.apis.io/blackbird/errors/blackbird-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/blackbird-problem-types.yml
- group: design
  href: https://artifacts.apis.io/blackbird/lifecycle/blackbird-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/blackbird-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/blackbird/changelog/blackbird-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/blackbird-changelog.yml
- group: design
  href: https://artifacts.apis.io/blackbird/data-model/blackbird-data-model.yml
  title: ''
  type: DataModel
  url: data-model/blackbird-data-model.yml
- group: design
  href: https://artifacts.apis.io/blackbird/conformance/blackbird-conformance.yml
  title: ''
  type: Conformance
  url: conformance/blackbird-conformance.yml
- group: start
  href: https://artifacts.apis.io/blackbird/sandbox/blackbird-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/blackbird-sandbox.yml
- group: design
  href: https://artifacts.apis.io/blackbird/components/blackbird-components.yml
  title: ''
  type: Components
  url: components/blackbird-components.yml
- group: agent
  href: https://artifacts.apis.io/blackbird/mcp/blackbird-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/blackbird-mcp.yml
- group: build
  href: https://artifacts.apis.io/blackbird/packages/blackbird-packages.yml
  title: ''
  type: Packages
  url: packages/blackbird-packages.yml
- group: build
  href: https://artifacts.apis.io/blackbird/packages/blackbird-packages.yml
  title: ''
  type: SDKs
  url: packages/blackbird-packages.yml
- group: agent
  href: https://artifacts.apis.io/blackbird/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/blackbird/agentic-access/blackbird-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/blackbird-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/blackbird/llms/blackbird-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/blackbird-llms.txt
- group: auth
  href: https://artifacts.apis.io/blackbird/security/blackbird-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/blackbird-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/blackbird/terms/blackbird-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/blackbird-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/blackbird/privacy/blackbird-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/blackbird-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/blackbird/eligibility/blackbird-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/blackbird-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/blackbird/ai-preferences/blackbird-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/blackbird-ai-preferences.yml
created: '2026-07-17'
description: Blackbird Labs is the membership network for restaurant lovers, founded by Eater and Resy co-founder Ben Leventhal. Its consumer app lets diners earn status, perks, and points at world-class restaurants and pay their check in FLY, Blackbird's loyalty token. Blackbird's developer platform is the Flynet API — read access to the dining network (restaurants, locations, check-ins, member identity, and memberships) plus FLY Payment Intents modeled on Stripe — backed by an OpenAPI spec, first-party TypeScript SDKs (@flynetdev/core and @flynetdev/react), two MCP servers, a published agent skill, and llms.txt. Flynet is a layer-3 network built on Coinbase's Base chain. Backed by a16z, dcvc, and multicoin-capital.
image: https://www.blackbird.xyz/opengraph-image.png
layout: provider
mcp_servers:
- description: Flynet (Blackbird) ships two official MCP servers. The Docs MCP is a hosted, remote HTTP server (Mintlify-hosted, no credentials) that lets any MCP-aware agent search the live Flynet docs. The API MCP
  name: Blackbird MCP Server
  slug: blackbird-mcp-yml
modified: '2026-10-06'
name: Blackbird
nav: Providers
network: true
overview: 'Blackbird publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including App API, Challenges API, Check-ins API, and 7 more. Tagged areas include Company, Restaurant, Loyalty, Payments, and Dining.


  The Blackbird catalog on APIs.io includes 1 Spectral governance ruleset.


  Blackbird''s developer surface includes engineering blog, documentation, API reference, getting-started guide, support, signup flow, authentication, and 30 more developer resources.'
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Blackbird API Rules
  rule_count: 59
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 6
  slug: blackbird-rules
scopes:
- name: Blackbird Scopes
  scope_count: 9
  slug: blackbird-scopes
  summary_line: 9 scopes
score:
  band: developing
  composite: 48.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.92
      facet: regulatory
      mean: 19.5
      score: 25.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.72
  coverage:
    artifact_dirs: 37
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 55.5
    developer_ergonomics: 76.7
    discoverability: 71.7
    operational_transparency: 14.3
  previous_composite: 48.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 25.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/blackbird/blackbird-2026-07-25T203240.png
security:
- kind: authentication
  name: Blackbird Authentication
  slug: blackbird-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Blackbird Domain Security
  slug: blackbird-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: flynet
  slug: blackbird-flynet
  url: https://artifacts.apis.io/blackbird/skills/blackbird-flynet.md
- name: blackbird-member-passport
  slug: blackbird-member-passport
  url: https://artifacts.apis.io/blackbird/skills/blackbird-member-passport.md
- name: blackbird-payment-intent
  slug: blackbird-payment-intent
  url: https://artifacts.apis.io/blackbird/skills/blackbird-payment-intent.md
slug: blackbird
tags:
- Company
- Restaurant
- Loyalty
- Payments
- Dining
- Membership
- Cryptocurrency
- Blockchain
- Web3
website: https://blackbird.xyz
---
