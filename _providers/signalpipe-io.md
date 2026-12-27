---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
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
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 41.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 18
  human_in_the_loop: 0
  name: SignalPipe Agentic Access
  operation_count: 23
  slug: signalpipe-io-agentic-access
  summary_line: 23 operations · 18 acting
api_count: 1
apis:
- baseURL: https://api.signalpipe.io
  baseurl_source: declared
  description: The Actions API from SignalPipe — 4 operation(s) for actions.
  name: SignalPipe Actions API
  slug: signalpipe-io-actions-api
- baseURL: https://api.signalpipe.io
  baseurl_source: declared
  description: The Companion API from SignalPipe — 1 operation(s) for companion.
  name: SignalPipe Companion API
  slug: signalpipe-io-companion-api
- baseURL: https://api.signalpipe.io
  baseurl_source: declared
  description: The Health API from SignalPipe — 1 operation(s) for health.
  name: SignalPipe Health API
  slug: signalpipe-io-health-api
- baseURL: https://api.signalpipe.io
  baseurl_source: declared
  description: The Products API from SignalPipe — 5 operation(s) for products.
  name: SignalPipe Products API
  slug: signalpipe-io-products-api
- baseURL: https://api.signalpipe.io
  baseurl_source: declared
  description: The Quiet Hours API from SignalPipe — 1 operation(s) for quiet hours.
  name: SignalPipe Quiet Hours API
  slug: signalpipe-io-quiet-hours-api
- baseURL: https://api.signalpipe.io
  baseurl_source: declared
  description: The Scout API from SignalPipe — 2 operation(s) for scout.
  name: SignalPipe Scout API
  slug: signalpipe-io-scout-api
- baseURL: https://api.signalpipe.io
  baseurl_source: declared
  description: The Signal API from SignalPipe — 2 operation(s) for signal.
  name: SignalPipe Signal API
  slug: signalpipe-io-signal-api
- baseURL: https://api.signalpipe.io
  baseurl_source: declared
  description: The Stations API from SignalPipe — 5 operation(s) for stations.
  name: SignalPipe Stations API
  slug: signalpipe-io-stations-api
- baseURL: https://api.signalpipe.io
  baseurl_source: declared
  description: The Sync API from SignalPipe — 1 operation(s) for sync.
  name: SignalPipe Sync API
  slug: signalpipe-io-sync-api
artifact_total: 19
common:
- group: other
  href: https://artifacts.apis.io/signalpipe-io/capabilities/signalpipe-io-capability-edges.yml
  title: SignalPipe Business Capability Map
  type: CapabilityMap
  url: capabilities/signalpipe-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/signalpipe-io/agentic-access/signalpipe-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/signalpipe-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/signalpipe-io/plans/signalpipe-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/signalpipe-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/signalpipe-io/rules/signalpipe-io-rules.yml
  title: ''
  type: Spectral
  url: rules/signalpipe-io-rules.yml
- group: design
  href: https://artifacts.apis.io/signalpipe-io/json-ld/signalpipe-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/signalpipe-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/signalpipe-io/vocabulary/signalpipe-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/signalpipe-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/signalpipe-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/signalpipe-io/data-model/signalpipe-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/signalpipe-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/signalpipe-io/changelog/signalpipe-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/signalpipe-io-changelog.yml
- group: auth
  title: ''
  type: Security
  url: https://signalpipe.io/security
- group: design
  href: https://artifacts.apis.io/signalpipe-io/errors/signalpipe-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/signalpipe-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/signalpipe-io/conformance/signalpipe-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/signalpipe-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/signalpipe-io/llms/signalpipe-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/signalpipe-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/signalpipe-io/mcp/signalpipe-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/signalpipe-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/signalpipe-io/well-known/signalpipe-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/signalpipe-io-security.txt
- group: auth
  href: https://artifacts.apis.io/signalpipe-io/well-known/signalpipe-io-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/signalpipe-io-api-security.txt
- group: agent
  href: https://artifacts.apis.io/signalpipe-io/well-known/signalpipe-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/signalpipe-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/signalpipe-io/hosts/signalpipe-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/signalpipe-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/signalpipe-io/vendors/signalpipe-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/signalpipe-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://signalpipe.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://signalpipe.io/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://signalpipe.io/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://signalpipe.io/changelog
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.signalpipe.io</code
- group: docs
  title: ''
  type: APIReference
  url: https://signalpipe.io/llms.txt
- group: auth
  href: https://artifacts.apis.io/signalpipe-io/authentication/signalpipe-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/signalpipe-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/signalpipe-io/security/signalpipe-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/signalpipe-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/signalpipe-io/security/signalpipe-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/signalpipe-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://signalpipe.io/
created: '2026-11-24'
description: SignalPipe provides a buying‑intent judgement layer for AI agents. It analyses any text—Reddit posts, Slack messages, emails, support tickets—and three AI judges independently assess whether the author is a real buyer, returning a verdict and a drafted reply. Available via REST or MCP, pricing starts at $29 / month.
image: https://signalpipe.io/opengraph-image?adae63556c2a7766
json_schemas:
- name: Mission
  property_count: 8
  slug: signalpipe-io-mission
jsonld:
- class_count: 3
  name: Signalpipe Io Context
  property_count: 26
  slug: signalpipe-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.signalpipe.io.
  name: SignalPipe MCP Server
  slug: signalpipe-io-mcp-yml
modified: '2026-11-24'
name: SignalPipe
nav: Providers
network: true
overview: 'SignalPipe publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Actions API, Companion API, Health API, and 6 more. Tagged areas include Company, Artificial Intelligence, Buying Intent, Lead Scoring, and Automation.


  The SignalPipe catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SignalPipe''s developer surface includes changelog, pricing, API reference, authentication, and 25 more developer resources.'
plans:
- name: SignalPipe Plans Pricing
  plan_count: 2
  slug: signalpipe-io-plans-pricing
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: SignalPipe API Rules
  rule_count: 51
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 3
  slug: signalpipe-io-rules
score:
  band: developing
  composite: 47.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.91
      facet: regulatory
      mean: 15.1
      score: 27.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.04
  coverage:
    artifact_dirs: 23
    catalog_earned: 64.2
    catalog_earned_first_party: 8.0
    catalog_gap: 50.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 35.6
    contract_quality: 65.8
    developer_ergonomics: 25.0
    discoverability: 85.0
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 47.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: SignalPipe Authentication
  slug: signalpipe-io-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: SignalPipe Domain Security
  slug: signalpipe-io-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: SignalPipe Vulnerability Disclosure
  slug: signalpipe-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: missions
  slug: signalpipe-io-missions-skill
  url: https://artifacts.apis.io/signalpipe-io/skills/signalpipe-io-missions-skill.md
slug: signalpipe-io
tags:
- Company
- Artificial Intelligence
- Buying Intent
- Lead Scoring
- Automation
website: https://signalpipe.io/
---
