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
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 46.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 15
  human_in_the_loop: 0
  name: Hotelumo Agentic Access
  operation_count: 25
  slug: hotelumo-com-agentic-access
  summary_line: 25 operations · 15 acting
api_count: 1
apis:
- baseURL: https://api.hotelumo.com
  baseurl_source: declared
  description: The Availability API from Hotelumo — 2 operation(s) for availability.
  name: Hotelumo Availability API
  slug: hotelumo-com-availability-api
- baseURL: https://api.hotelumo.com
  baseurl_source: declared
  description: The Daily rates API from Hotelumo — 1 operation(s) for daily rates.
  name: Hotelumo Daily rates API
  slug: hotelumo-com-daily-rates-api
- baseURL: https://api.hotelumo.com
  baseurl_source: declared
  description: The Guests API from Hotelumo — 2 operation(s) for guests.
  name: Hotelumo Guests API
  slug: hotelumo-com-guests-api
- baseURL: https://api.hotelumo.com
  baseurl_source: declared
  description: The Rate plans API from Hotelumo — 1 operation(s) for rate plans.
  name: Hotelumo Rate plans API
  slug: hotelumo-com-rate-plans-api
- baseURL: https://api.hotelumo.com
  baseurl_source: declared
  description: The Reservations API from Hotelumo — 3 operation(s) for reservations.
  name: Hotelumo Reservations API
  slug: hotelumo-com-reservations-api
- baseURL: https://api.hotelumo.com
  baseurl_source: declared
  description: The Room types API from Hotelumo — 1 operation(s) for room types.
  name: Hotelumo Room types API
  slug: hotelumo-com-room-types-api
- baseURL: https://api.hotelumo.com
  baseurl_source: declared
  description: The Rooms API from Hotelumo — 1 operation(s) for rooms.
  name: Hotelumo Rooms API
  slug: hotelumo-com-rooms-api
- baseURL: https://api.hotelumo.com
  baseurl_source: declared
  description: The Webhook subscriptions API from Hotelumo — 2 operation(s) for webhook subscriptions.
  name: Hotelumo Webhook subscriptions API
  slug: hotelumo-com-webhook-subscriptions-api
artifact_total: 16
common:
- group: other
  href: https://artifacts.apis.io/hotelumo-com/capabilities/hotelumo-com-capability-edges.yml
  title: Hotelumo Business Capability Map
  type: CapabilityMap
  url: capabilities/hotelumo-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/hotelumo-com/agentic-access/hotelumo-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hotelumo-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/hotelumo-com/rules/hotelumo-com-rules.yml
  title: ''
  type: Spectral
  url: rules/hotelumo-com-rules.yml
- group: design
  href: https://artifacts.apis.io/hotelumo-com/vocabulary/hotelumo-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hotelumo-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/hotelumo-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/hotelumo-com/cli/hotelumo-com-cli.yml
  title: ''
  type: CLI
  url: cli/hotelumo-com-cli.yml
- group: design
  href: https://artifacts.apis.io/hotelumo-com/errors/hotelumo-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hotelumo-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hotelumo-com/conformance/hotelumo-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hotelumo-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/hotelumo-com/llms/hotelumo-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hotelumo-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/hotelumo-com/mcp/hotelumo-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/hotelumo-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/hotelumo-com/well-known/hotelumo-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hotelumo-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/hotelumo-com/hosts/hotelumo-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hotelumo-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/hotelumo-com/vendors/hotelumo-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hotelumo-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/hotelumo-com/packages/hotelumo-com-packages.yml
  title: ''
  type: SDKs
  url: packages/hotelumo-com-packages.yml
- group: build
  href: https://artifacts.apis.io/hotelumo-com/packages/hotelumo-com-packages.yml
  title: ''
  type: Packages
  url: packages/hotelumo-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hotelumo.com/en/terms-and-conditions/
- group: operate
  title: ''
  type: StatusPage
  url: https://www.hotelumo.com/status
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hotelumo.com/en/privacy-policy/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.hotelumo.com</span
- group: docs
  title: ''
  type: APIReference
  url: https://www.hotelumo.com/api/
- group: auth
  href: https://artifacts.apis.io/hotelumo-com/authentication/hotelumo-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hotelumo-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/hotelumo-com/security/hotelumo-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hotelumo-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hotelumo.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.hotelumo.com/docs/en/
- group: company
  title: ''
  type: Blog
  url: https://www.hotelumo.com/blog/en/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.hotelumo.com/en/pricing/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.hotelumo.com/en/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://hotelumo.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://hotelumo.com/.well-known/skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.hotelumo.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.hotelumo.com/.well-known/skills/index.json
created: '2026-11-11'
description: Hotelumo provides a comprehensive hotel management software solution that streamlines reservations, check‑in/check‑out, housekeeping, and guest services. Trusted by hotels and resorts worldwide, the platform offers an all‑in‑one system to manage front‑desk operations, guest experiences, and property administration efficiently.
image: https://www.imagelato.com/images/og-hotelumo-en-862dd701.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.hotelumo.com.
  name: Hotelumo MCP Server
  slug: hotelumo-com-mcp-yml
modified: '2026-11-11'
name: Hotelumo
nav: Providers
network: true
overview: 'Hotelumo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Availability API, Daily rates API, Guests API, and 5 more. Tagged areas include Hotel Management, Hospitality, Software-as-a-Service, Reservations, and Guest Services.


  The Hotelumo catalog on APIs.io includes 1 Spectral governance ruleset.


  Hotelumo''s developer surface includes CLI, API reference, authentication, documentation, engineering blog, pricing, getting-started guide, and 24 more developer resources.'
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Hotelumo API Rules
  rule_count: 44
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 5
  slug: hotelumo-com-rules
score:
  band: developing
  composite: 47.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 44.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.18
  coverage:
    artifact_dirs: 23
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 55.2
    developer_ergonomics: 64.5
    discoverability: 85.0
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 47.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: first-party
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
    score: 22.2
screenshot: https://apis.io/screenshots/hotelumo-com/hotelumo-com-2026-12-08T215150.png
security:
- kind: authentication
  name: Hotelumo Authentication
  slug: hotelumo-com-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Hotelumo Domain Security
  slug: hotelumo-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: hotelumo-com-create-and-approve-reservation
  slug: hotelumo-com-create-and-approve-reservation
  url: https://artifacts.apis.io/hotelumo-com/skills/hotelumo-com-create-and-approve-reservation.md
- name: hotelumo-com-manage-webhook-subscriptions
  slug: hotelumo-com-manage-webhook-subscriptions
  url: https://artifacts.apis.io/hotelumo-com/skills/hotelumo-com-manage-webhook-subscriptions.md
- name: hotelumo-com-rooms-create
  slug: hotelumo-com-rooms-create
  url: https://artifacts.apis.io/hotelumo-com/skills/hotelumo-com-rooms-create.md
slug: hotelumo-com
tags:
- Hotel Management
- Hospitality
- Software-as-a-Service
- Reservations
- Guest Services
- Company
website: https://hotelumo.com/
---
