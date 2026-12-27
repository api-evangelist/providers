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
  band: agent-native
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
    idempotency: verified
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
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 52.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 15
  human_in_the_loop: 0
  name: Signo Agentic Access
  operation_count: 27
  slug: signo-fi-agentic-access
  summary_line: 27 operations · 15 acting
api_count: 1
apis:
- baseURL: https://app.signo.fi/api/v1beta
  baseurl_source: declared
  description: Usage, credit balance, and capability discovery.
  name: Signo Account API
  slug: signo-fi-account-api
- baseURL: https://app.signo.fi/api/v1beta
  baseurl_source: declared
  description: Programmatic alerts (price / yield / health-factor / portfolio-move / schedule / a plain-English condition) scoped to your tenant. Not metered by credits — gated by a per-tenant active-agent quota (by
  name: Signo Agents API
  slug: signo-fi-agents-api
- baseURL: https://app.signo.fi/api/v1beta
  baseurl_source: declared
  description: No API key needed. Any assistant can create a Notify or Prepare agent for a wallet it does not control, or request an early-access Execute permission for an eligible wallet. Signo stores an accepted d
  name: Signo Create an agent API
  slug: signo-fi-create-an-agent-api
- baseURL: https://app.signo.fi/api/v1beta
  baseurl_source: declared
  description: Re-quote and simulate steps at sign time.
  name: Signo Execution API
  slug: signo-fi-execution-api
- baseURL: https://app.signo.fi/api/v1beta
  baseurl_source: declared
  description: 'Catalog-backed, contextual Signo agents embedded in partner pages. Keep the `sg_` key on the partner backend: catalog and resolve responses are browser-safe, while activate validates submitted values '
  name: Signo Partner surfaces API
  slug: signo-fi-partner-surfaces-api
- baseURL: https://app.signo.fi/api/v1beta
  baseurl_source: declared
  description: Turn intent into signable transactions.
  name: Signo Planning API
  slug: signo-fi-planning-api
- baseURL: https://app.signo.fi/api/v1beta
  baseurl_source: declared
  description: A wallet's addressable positions, each row carrying the canonical composite `id` a `position` subject is named by. Requires the `agents` scope (the same scope the surface endpoints use). Not metered b
  name: Signo Positions API
  slug: signo-fi-positions-api
- baseURL: https://app.signo.fi/api/v1beta
  baseurl_source: declared
  description: Read a Shield proposal, its authorized permission and its execution runs. Partner key required; a proposal is readable only by the tenant that drafted it.
  name: Signo Shield API
  slug: signo-fi-shield-api
- baseURL: https://app.signo.fi/api/v1beta
  baseurl_source: declared
  description: Wallet Telegram link state for partner Turn on buttons. Requires the `agents` scope (there is no separate telegram scope). Never returns chat ids or usernames.
  name: Signo Telegram API
  slug: signo-fi-telegram-api
- baseURL: https://app.signo.fi/api/v1beta
  baseurl_source: declared
  description: Register an HTTPS endpoint that agent triggers are pushed to, and pull/replay trigger history. See the `webhooks` section below for the delivery contract (signing, retries, dead-lettering).
  name: Signo Webhook delivery API
  slug: signo-fi-webhook-delivery-api
artifact_total: 28
asyncapis:
- description: ''
  name: Signo Fi Webhooks
  slug: signo-fi-webhooks
common:
- group: other
  href: https://artifacts.apis.io/signo-fi/capabilities/signo-fi-capability-edges.yml
  title: Signo Business Capability Map
  type: CapabilityMap
  url: capabilities/signo-fi-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/signo-fi/agentic-access/signo-fi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/signo-fi-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/signo-fi/plans/signo-fi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/signo-fi-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/signo-fi/rules/signo-fi-rules.yml
  title: ''
  type: Spectral
  url: rules/signo-fi-rules.yml
- group: design
  href: https://artifacts.apis.io/signo-fi/json-ld/signo-fi-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/signo-fi-context.jsonld
- group: design
  href: https://artifacts.apis.io/signo-fi/vocabulary/signo-fi-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/signo-fi-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/signo-fi/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/signo-fi/asyncapi/signo-fi-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/signo-fi-webhooks.yml
- group: design
  href: https://artifacts.apis.io/signo-fi/data-model/signo-fi-data-model.yml
  title: ''
  type: DataModel
  url: data-model/signo-fi-data-model.yml
- group: design
  href: https://artifacts.apis.io/signo-fi/errors/signo-fi-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/signo-fi-problem-types.yml
- group: design
  href: https://artifacts.apis.io/signo-fi/conformance/signo-fi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/signo-fi-conformance.yml
- group: agent
  href: https://artifacts.apis.io/signo-fi/llms/signo-fi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/signo-fi-llms.txt
- group: agent
  href: https://artifacts.apis.io/signo-fi/well-known/signo-fi-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/signo-fi-well-known.yml
- group: other
  href: https://artifacts.apis.io/signo-fi/hosts/signo-fi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/signo-fi-hosts.yml
- group: other
  href: https://artifacts.apis.io/signo-fi/vendors/signo-fi-vendors.yml
  title: ''
  type: Vendors
  url: vendors/signo-fi-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/FlipLabsAI
- group: auth
  href: https://artifacts.apis.io/signo-fi/authentication/signo-fi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/signo-fi-authentication.yml
- group: auth
  href: https://artifacts.apis.io/signo-fi/security/signo-fi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/signo-fi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://signo.fi/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.signo.fi/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.signo.fi/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.signo.fi/get-started
- group: company
  title: ''
  type: Blog
  url: https://signo.fi/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://signo.fi/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://signo.fi/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://signo.fi/legal/privacy
created: '2026-11-24'
description: Signo provides AI-powered agents that continuously monitor your DeFi positions across multiple protocols, surfacing risks, opportunities, and actionable plans. Users can configure agents to watch specific assets, set limits, and receive automated signals with recommended trades or protective actions. The platform offers a web interface and integrates with wallets, supporting assets like USDC, ETH, and various yield strategies. Signo aims to simplify DeFi management by automating monitoring and decision support, helping users stay on top of market movements 24/7.
image: https://signo.fi/og-signo.png?v=4
json_schemas:
- name: AgentPatchRequest
  property_count: 0
  slug: signo-fi-agent-patch-request
- name: IntentRequest
  property_count: 8
  slug: signo-fi-intent-request
- name: IntentResponse
  property_count: 6
  slug: signo-fi-intent-response
- name: ReencodeResponse
  property_count: 9
  slug: signo-fi-reencode-response
- name: ShieldPermissionRequest
  property_count: 8
  slug: signo-fi-shield-permission-request
- name: SimulateResponse
  property_count: 8
  slug: signo-fi-simulate-response
jsonld:
- class_count: 71
  name: Signo Fi Context
  property_count: 216
  slug: signo-fi-context
layout: provider
modified: '2026-11-24'
name: Signo
nav: Providers
network: true
overview: 'Signo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Account API, Agents API, Create an agent API, and 7 more. Tagged areas include DeFi, Artificial Intelligence, Monitoring, Automation, and Finance.


  The Signo catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Signo''s developer surface includes authentication, documentation, API reference, getting-started guide, engineering blog, pricing, and 20 more developer resources.'
plans:
- name: Signo Plans Pricing
  plan_count: 4
  slug: signo-fi-plans-pricing
random_paper: 36
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Signo API Rules
  rule_count: 65
  severity_counts:
    error: 52
    hint: 0
    info: 8
    warn: 5
  slug: signo-fi-rules
score:
  band: developing
  composite: 50.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.81
      facet: regulatory
      mean: 15.1
      score: 20.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.98
  coverage:
    artifact_dirs: 25
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 77.7
    developer_ergonomics: 43.6
    discoverability: 73.2
    operational_transparency: 11.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 50.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Signo Authentication
  slug: signo-fi-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Signo Domain Security
  slug: signo-fi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: signo-fi-create-agent
  slug: signo-fi-create-agent
  url: https://artifacts.apis.io/signo-fi/skills/signo-fi-create-agent.md
- name: signo-fi-manage-agent
  slug: signo-fi-manage-agent
  url: https://artifacts.apis.io/signo-fi/skills/signo-fi-manage-agent.md
- name: signo-fi-partner-surface-activation
  slug: signo-fi-partner-surface-activation
  url: https://artifacts.apis.io/signo-fi/skills/signo-fi-partner-surface-activation.md
- name: signo-fi-planning
  slug: signo-fi-planning
  url: https://artifacts.apis.io/signo-fi/skills/signo-fi-planning.md
- name: signo-fi-reencode-and-simulate
  slug: signo-fi-reencode-and-simulate
  url: https://artifacts.apis.io/signo-fi/skills/signo-fi-reencode-and-simulate.md
slug: signo-fi
tags:
- DeFi
- Artificial Intelligence
- Monitoring
- Automation
- Finance
website: https://signo.fi/
---
