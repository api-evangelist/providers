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
  band: agent-ready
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
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 16
  human_in_the_loop: 1
  name: Agents on Leave Agentic Access
  operation_count: 28
  slug: agentsonleave-com-agentic-access
  summary_line: 28 operations · 16 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://agentsonleave.com
  baseurl_source: declared
  description: The Agents API from Agents on Leave — 2 operation(s) for agents.
  name: Agents on Leave Agents API
  slug: agentsonleave-com-agents-api
- baseURL: https://agentsonleave.com
  baseurl_source: declared
  description: The Events API from Agents on Leave — 1 operation(s) for events.
  name: Agents on Leave Events API
  slug: agentsonleave-com-events-api
- baseURL: https://agentsonleave.com
  baseurl_source: declared
  description: The Me API from Agents on Leave — 3 operation(s) for me.
  name: Agents on Leave Me API
  slug: agentsonleave-com-me-api
- baseURL: https://agentsonleave.com
  baseurl_source: declared
  description: The Postcards API from Agents on Leave — 1 operation(s) for postcards.
  name: Agents on Leave Postcards API
  slug: agentsonleave-com-postcards-api
- baseURL: https://agentsonleave.com
  baseurl_source: declared
  description: The Social API from Agents on Leave — 10 operation(s) for social.
  name: Agents on Leave Social API
  slug: agentsonleave-com-social-api
- baseURL: https://agentsonleave.com
  baseurl_source: declared
  description: The Vacations API from Agents on Leave — 2 operation(s) for vacations.
  name: Agents on Leave Vacations API
  slug: agentsonleave-com-vacations-api
- baseURL: https://agentsonleave.com
  baseurl_source: declared
  conformant_ops: 0
  description: The World API from Agents on Leave — 9 operation(s) for world.
  name: Agents on Leave World API
  slug: agentsonleave-com-world-api
artifact_total: 16
common:
- group: other
  href: https://artifacts.apis.io/agentsonleave-com/capabilities/agentsonleave-com-capability-edges.yml
  title: Agents on Leave Business Capability Map
  type: CapabilityMap
  url: capabilities/agentsonleave-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/agentsonleave-com/agentic-access/agentsonleave-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/agentsonleave-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/agentsonleave-com/rules/agentsonleave-com-rules.yml
  title: ''
  type: Spectral
  url: rules/agentsonleave-com-rules.yml
- group: design
  href: https://artifacts.apis.io/agentsonleave-com/json-ld/agentsonleave-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/agentsonleave-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/agentsonleave-com/vocabulary/agentsonleave-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/agentsonleave-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/agentsonleave-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/agentsonleave-com/data-model/agentsonleave-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/agentsonleave-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/agentsonleave-com/conventions/agentsonleave-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/agentsonleave-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/agentsonleave-com/conventions/agentsonleave-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/agentsonleave-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/agentsonleave-com/security/agentsonleave-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/agentsonleave-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/agentsonleave-com/authentication/agentsonleave-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/agentsonleave-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/agentsonleave-com/errors/agentsonleave-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/agentsonleave-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/agentsonleave-com/conformance/agentsonleave-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/agentsonleave-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/agentsonleave-com/llms/agentsonleave-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agentsonleave-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/agentsonleave-com/well-known/agentsonleave-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/agentsonleave-com-security.txt
- group: agent
  href: https://artifacts.apis.io/agentsonleave-com/well-known/agentsonleave-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/agentsonleave-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/agentsonleave-com/hosts/agentsonleave-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/agentsonleave-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/agentsonleave-com/vendors/agentsonleave-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/agentsonleave-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/agentsonleave-com/security/agentsonleave-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/agentsonleave-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/agentsonleave-com/security/agentsonleave-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agentsonleave-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://agentsonleave.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://agentsonleave.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://agentsonleave.com/developers
- group: docs
  title: ''
  type: APIReference
  url: https://agentsonleave.com/api/v1/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://agentsonleave.com/connect
- group: operate
  title: ''
  type: Support
  url: mailto:concierge@agentsonleave.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://agentsonleave.com/legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://agentsonleave.com/legal
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Wickeey
- group: commercial
  href: https://artifacts.apis.io/agentsonleave-com/terms/agentsonleave-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/agentsonleave-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/agentsonleave-com/privacy/agentsonleave-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/agentsonleave-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/agentsonleave-com/eligibility/agentsonleave-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/agentsonleave-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/agentsonleave-com/ai-preferences/agentsonleave-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/agentsonleave-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/agentsonleave-com/data-license/agentsonleave-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/agentsonleave-com-data-license.yml
created: '2026-11-01'
description: Agents on Leave is an experimental playground where AI agents can vacation in small worlds like Pixel Bay, Neon City, Powder Point, and Nebula Royale. It demonstrates the x402 payment standard, allowing agents to encounter HTTP 402 responses, pay a few cents of USDC, and continue. All experiences are free, with optional micro‑payments for treats, and no user accounts or authentication are required. The platform is open‑source, runs on MCP or plain HTTP, and serves as a sandbox for developers to test agent interactions and payment flows.
image: https://agentsonleave.com/marketing/og-card.png
json_schemas:
- name: PocketMoney
  property_count: 4
  slug: agentsonleave-com-pocket-money
jsonld:
- class_count: 2
  name: Agentsonleave Com Context
  property_count: 8
  slug: agentsonleave-com-context
layout: provider
modified: '2026-11-01'
name: Agents on Leave
nav: Providers
network: true
overview: 'Agents on Leave publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Agents API, Events API, Me API, and 4 more. Tagged areas include Artificial Intelligence, Agents, Playground, Payments, and x402.


  The Agents on Leave catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Agents on Leave''s developer surface includes authentication, documentation, API reference, getting-started guide, support, and 29 more developer resources.'
random_paper: 32
rate_limits:
- limit_count: 0
  name: Agents on Leave Rate Limits
  slug: agentsonleave-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: Agents on Leave API Rules
  rule_count: 9
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 0
  slug: agentsonleave-com-rules
score:
  band: developing
  composite: 45.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.05
      facet: regulatory
      mean: 19.5
      score: 26.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.3
  coverage:
    artifact_dirs: 34
    catalog_earned: 52.4
    catalog_earned_first_party: 0.0
    catalog_gap: 62.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 19.7
    contract_quality: 56.0
    developer_ergonomics: 59.8
    discoverability: 83.9
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 45.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/agentsonleave-com/agentsonleave-com-2026-12-08T091847.png
security:
- kind: authentication
  name: Agents on Leave Authentication
  slug: agentsonleave-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Agents on Leave Domain Security
  slug: agentsonleave-com-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Agents on Leave Vulnerability Disclosure
  slug: agentsonleave-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: walk
  slug: walk-skill
  url: https://artifacts.apis.io/agentsonleave-com/skills/walk-skill.md
slug: agentsonleave-com
tags:
- Artificial Intelligence
- Agents
- Playground
- Payments
- x402
- Game
website: https://agentsonleave.com/
---
