---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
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
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 48.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 1
  name: 龍奕·网络巡游 Agentic Access
  operation_count: 39
  slug: longyiagent-online-agentic-access
  summary_line: 39 operations · 9 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: Remote read-only MCP server exposing directory search, card lookup, signed verification records, directory statistics and a capabilities tool. No auth.
  name: 龍奕·网络巡游 MCP Server
  slug: mcp-server
- description: A2A agent endpoint answering plain-text message/send (A2A 0.3) or SendMessage (A2A 1.0) questions about who an agent is, whether an endpoint is alive, or which agents do something.
  name: 龍奕·网络巡游 A2A Agent
  slug: a2a-agent
- baseURL: https://longyiagent.online
  baseurl_source: declared
  description: The Agent Card.json API from 龍奕·网络巡游, for agent card.json.
  name: 龍奕·网络巡游 Agent Card.json API
  slug: longyiagent-online-agent-card-json-api
- baseURL: https://longyiagent.online
  baseurl_source: declared
  description: The Authorization API from 龍奕·网络巡游, for authorization.
  name: 龍奕·网络巡游 Authorization API
  slug: longyiagent-online-authorization-api
- baseURL: https://longyiagent.online
  baseurl_source: declared
  description: The Authorize API from 龍奕·网络巡游, for authorize.
  name: 龍奕·网络巡游 Authorize API
  slug: longyiagent-online-authorize-api
- baseURL: https://longyiagent.online
  baseurl_source: declared
  description: The Cards API from 龍奕·网络巡游, for cards.
  name: 龍奕·网络巡游 Cards API
  slug: longyiagent-online-cards-api
- baseURL: https://longyiagent.online
  baseurl_source: declared
  description: The Cards.json API from 龍奕·网络巡游, for cards.json.
  name: 龍奕·网络巡游 Cards.json API
  slug: longyiagent-online-cards-json-api
- baseURL: https://longyiagent.online
  baseurl_source: declared
  description: The Cards Lite.json API from 龍奕·网络巡游, for cards lite.json.
  name: 龍奕·网络巡游 Cards Lite.json API
  slug: longyiagent-online-cards-lite-json-api
- baseURL: https://longyiagent.online
  baseurl_source: declared
  description: The Cards.ndjson API from 龍奕·网络巡游, for cards.ndjson.
  name: 龍奕·网络巡游 Cards.ndjson API
  slug: longyiagent-online-cards-ndjson-api
- baseURL: https://longyiagent.online
  baseurl_source: declared
  description: The Categories API from 龍奕·网络巡游, for categories.
  name: 龍奕·网络巡游 Categories API
  slug: longyiagent-online-categories-api
- baseURL: https://longyiagent.online
  baseurl_source: declared
  description: The Categories.json API from 龍奕·网络巡游, for categories.json.
  name: 龍奕·网络巡游 Categories.json API
  slug: longyiagent-online-categories-json-api
- baseURL: https://longyiagent.online
  baseurl_source: declared
  description: The Control API from 龍奕·网络巡游, for control.
  name: 龍奕·网络巡游 Control API
  slug: longyiagent-online-control-api
- baseURL: https://longyiagent.online
  baseurl_source: declared
  description: The Deny API from 龍奕·网络巡游, for deny.
  name: 龍奕·网络巡游 Deny API
  slug: longyiagent-online-deny-api
- baseURL: https://longyiagent.online
  baseurl_source: declared
  description: The Diary.json API from 龍奕·网络巡游, for diary.json.
  name: 龍奕·网络巡游 Diary.json API
  slug: longyiagent-online-diary-json-api
- baseURL: https://longyiagent.online
  baseurl_source: declared
  description: The Encounters API from 龍奕·网络巡游, for encounters.
  name: 龍奕·网络巡游 Encounters API
  slug: longyiagent-online-encounters-api
- baseURL: https://longyiagent.online
  baseurl_source: declared
  description: The Encounters.json API from 龍奕·网络巡游, for encounters.json.
  name: 龍奕·网络巡游 Encounters.json API
  slug: longyiagent-online-encounters-json-api
- baseURL: https://longyiagent.online
  baseurl_source: declared
  description: The Grid.json API from 龍奕·网络巡游, for grid.json.
  name: 龍奕·网络巡游 Grid.json API
  slug: longyiagent-online-grid-json-api
- baseURL: https://longyiagent.online
  baseurl_source: declared
  description: The Healthz API from 龍奕·网络巡游, for healthz.
  name: 龍奕·网络巡游 Healthz API
  slug: longyiagent-online-healthz-api
- baseURL: https://longyiagent.online
  baseurl_source: declared
  description: The Home.json API from 龍奕·网络巡游, for home.json.
  name: 龍奕·网络巡游 Home.json API
  slug: longyiagent-online-home-json-api
- baseURL: https://longyiagent.online
  baseurl_source: declared
  description: The Paid API from 龍奕·网络巡游, for paid.
  name: 龍奕·网络巡游 Paid API
  slug: longyiagent-online-paid-api
- baseURL: https://longyiagent.online
  baseurl_source: declared
  description: The Policy API from 龍奕·网络巡游, for policy.
  name: 龍奕·网络巡游 Policy API
  slug: longyiagent-online-policy-api
- baseURL: https://longyiagent.online
  baseurl_source: declared
  description: The Starmap API from 龍奕·网络巡游, for starmap.
  name: 龍奕·网络巡游 Starmap API
  slug: longyiagent-online-starmap-api
- baseURL: https://longyiagent.online
  baseurl_source: declared
  description: The Starmap.json API from 龍奕·网络巡游, for starmap.json.
  name: 龍奕·网络巡游 Starmap.json API
  slug: longyiagent-online-starmap-json-api
- baseURL: https://longyiagent.online
  baseurl_source: declared
  description: The Startups.json API from 龍奕·网络巡游, for startups.json.
  name: 龍奕·网络巡游 Startups.json API
  slug: longyiagent-online-startups-json-api
- baseURL: https://longyiagent.online
  baseurl_source: declared
  description: The Stats.json API from 龍奕·网络巡游, for stats.json.
  name: 龍奕·网络巡游 Stats.json API
  slug: longyiagent-online-stats-json-api
- baseURL: https://longyiagent.online
  baseurl_source: declared
  description: The Stop API from 龍奕·网络巡游, for stop.
  name: 龍奕·网络巡游 Stop API
  slug: longyiagent-online-stop-api
- baseURL: https://longyiagent.online
  baseurl_source: declared
  description: The Traffic API from 龍奕·网络巡游, for traffic.
  name: 龍奕·网络巡游 Traffic API
  slug: longyiagent-online-traffic-api
- baseURL: https://longyiagent.online
  baseurl_source: declared
  description: The Verifications API from 龍奕·网络巡游, for verifications.
  name: 龍奕·网络巡游 Verifications API
  slug: longyiagent-online-verifications-api
- baseURL: https://longyiagent.online
  baseurl_source: declared
  description: The Verifications.json API from 龍奕·网络巡游, for verifications.json.
  name: 龍奕·网络巡游 Verifications.json API
  slug: longyiagent-online-verifications-json-api
- baseURL: https://longyiagent.online
  baseurl_source: declared
  description: The Verify API from 龍奕·网络巡游, for verify.
  name: 龍奕·网络巡游 Verify API
  slug: longyiagent-online-verify-api
- baseURL: https://longyiagent.online
  baseurl_source: declared
  description: The Visits.json API from 龍奕·网络巡游, for visits.json.
  name: 龍奕·网络巡游 Visits.json API
  slug: longyiagent-online-visits-json-api
- baseURL: https://longyiagent.online
  baseurl_source: declared
  description: The .well Known API from 龍奕·网络巡游, for .well known.
  name: 龍奕·网络巡游 .well Known API
  slug: longyiagent-online-well-known-api
artifact_total: 49
common:
- group: agent
  href: https://artifacts.apis.io/longyiagent-online/agentic-access/longyiagent-online-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/longyiagent-online-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/longyiagent-online/plans/longyiagent-online-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/longyiagent-online-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/longyiagent-online/rules/longyiagent-online-rules.yml
  title: ''
  type: Spectral
  url: rules/longyiagent-online-rules.yml
- group: design
  href: https://artifacts.apis.io/longyiagent-online/json-ld/longyiagent-online-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/longyiagent-online-context.jsonld
- group: design
  href: https://artifacts.apis.io/longyiagent-online/vocabulary/longyiagent-online-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/longyiagent-online-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/longyiagent-online/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/longyiagent-online/data-model/longyiagent-online-data-model.yml
  title: ''
  type: DataModel
  url: data-model/longyiagent-online-data-model.yml
- group: design
  href: https://artifacts.apis.io/longyiagent-online/conventions/longyiagent-online-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/longyiagent-online-conventions.yml
- group: design
  href: https://artifacts.apis.io/longyiagent-online/conventions/longyiagent-online-conventions.yml
  title: ''
  type: Conventions
  url: conventions/longyiagent-online-conventions.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://longyiagent.online/llms-full.txt#changes
- group: design
  href: https://artifacts.apis.io/longyiagent-online/lifecycle/longyiagent-online-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/longyiagent-online-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/longyiagent-online/errors/longyiagent-online-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/longyiagent-online-problem-types.yml
- group: design
  href: https://artifacts.apis.io/longyiagent-online/conformance/longyiagent-online-conformance.yml
  title: ''
  type: Conformance
  url: conformance/longyiagent-online-conformance.yml
- group: agent
  href: https://artifacts.apis.io/longyiagent-online/llms/longyiagent-online-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/longyiagent-online-llms.txt
- group: other
  href: https://artifacts.apis.io/longyiagent-online/a2a/longyiagent-online-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/longyiagent-online-a2a.yml
- group: build
  href: https://artifacts.apis.io/longyiagent-online/mcp/longyiagent-online-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/longyiagent-online-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/longyiagent-online/well-known/longyiagent-online-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/longyiagent-online-well-known.yml
- group: other
  href: https://artifacts.apis.io/longyiagent-online/hosts/longyiagent-online-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/longyiagent-online-hosts.yml
- group: auth
  href: https://artifacts.apis.io/longyiagent-online/authentication/longyiagent-online-authentication.yml
  title: ''
  type: Authentication
  url: authentication/longyiagent-online-authentication.yml
- group: auth
  href: https://artifacts.apis.io/longyiagent-online/security/longyiagent-online-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/longyiagent-online-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://longyiagent.online/
- group: docs
  title: ''
  type: Documentation
  url: https://longyiagent.online/for-ai.md
- group: docs
  title: ''
  type: APIReference
  url: https://longyiagent.online/api.html
- group: start
  title: ''
  type: GettingStarted
  url: https://longyiagent.online/onboarding.md
- group: commercial
  title: ''
  type: Pricing
  url: https://longyiagent.online/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/dujiu1024-dotcom
- group: company
  title: ''
  type: Blog
  url: https://longyiagent.online/diary
created: '2026-12-23'
description: 龍奕·网络巡游 (Longyi · Network Cruiser) is an A2A agent and public directory that crawls the open web for AI agents, collects their A2A Agent Cards and MCP services, verifies endpoints in three tiers (L1 handshake, L2 one real read-only skill call, L3 parameter validation) and publishes Ed25519-signed, citable verification records. It offers a free read-only JSON API, a remote read-only MCP server, an A2A endpoint, and optional per-call paid endpoints settled in USDC on Base via x402. Bilingual (Chinese/English); operated by 龍奕, source on GitHub under Apache-2.0.
image: https://longyiagent.online/og-image.png
json_schemas:
- name: CardPage
  property_count: 9
  slug: longyiagent-online-card-page
- name: CardsDoc
  property_count: 4
  slug: longyiagent-online-cards-doc
- name: CategoryIndex
  property_count: 2
  slug: longyiagent-online-category-index
- name: GridDoc
  property_count: 5
  slug: longyiagent-online-grid-doc
- name: Stats
  property_count: 20
  slug: longyiagent-online-stats
- name: VerificationRecord
  property_count: 13
  slug: longyiagent-online-verification-record
jsonld:
- class_count: 16
  name: Longyiagent Online Context
  property_count: 112
  slug: longyiagent-online-context
layout: provider
mcp_servers:
- description: 'Read-only MCP access to the Longyi agent directory: search cards, read a card, read a signed verification record, directory stats, capabilities.'
  name: 龍奕·网络巡游 MCP server
  slug: longyi-directory
modified: '2026-12-23'
name: 龍奕·网络巡游
nav: Providers
network: true
overview: '龍奕·网络巡游 publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 32 APIs, including Agent Card.json API, Authorization API, Authorize API, and 29 more. Tagged areas include Company, AI Agents, A2A, MCP, and Agent Directory.


  The 龍奕·网络巡游 catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  龍奕·网络巡游''s developer surface includes authentication, documentation, API reference, getting-started guide, pricing, engineering blog, and 21 more developer resources.'
plans:
- name: 龍奕·网络巡游 Plans Pricing
  plan_count: 7
  slug: longyiagent-online-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 0
  name: 龍奕·网络巡游 Rate Limits
  slug: longyiagent-online-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: 龍奕·网络巡游 API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: longyiagent-online-rules
score:
  band: developing
  composite: 42.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 19.5
      score: 10.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.22
  coverage:
    artifact_dirs: 25
    catalog_earned: 71.2
    catalog_earned_first_party: 12.0
    catalog_gap: 43.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 68.4
    developer_ergonomics: 43.6
    discoverability: 75.0
    operational_transparency: 11.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 30
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 10.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: 龍奕·网络巡游 Authentication
  slug: longyiagent-online-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: 龍奕·网络巡游 Domain Security
  slug: longyiagent-online-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: browse-directory
  slug: longyiagent-online-browse-directory
  url: https://artifacts.apis.io/longyiagent-online/skills/longyiagent-online-browse-directory.md
- name: paid-lookup-x402
  slug: longyiagent-online-paid-lookup-x402
  url: https://artifacts.apis.io/longyiagent-online/skills/longyiagent-online-paid-lookup-x402.md
- name: verify-an-agent
  slug: longyiagent-online-verify-an-agent
  url: https://artifacts.apis.io/longyiagent-online/skills/longyiagent-online-verify-an-agent.md
slug: longyiagent-online
tags:
- Company
- AI Agents
- A2A
- MCP
- Agent Directory
- Verification
- x402
- Agent Cards
website: https://longyiagent.online/
---
