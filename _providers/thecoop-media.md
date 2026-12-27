---
access_model:
  confidence: medium
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: true
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 54.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: THE COOP Agentic Access
  operation_count: 13
  slug: thecoop-media-agentic-access
  summary_line: 13 operations
api_count: 1
apis:
- baseURL: https://thecoop.media/data/v1
  baseurl_source: declared
  description: 'A free, public, read-only REST API (GET only, no account, no key, CORS open) over THE COOP''s published records: search, articles, provider profiles and reviewed payment capabilities, events and exhibi'
  name: THE COOP data API
  slug: data-api
- description: A free, public, read-only remote MCP server (Streamable HTTP, no authentication) registered as media.thecoop/the-coop, serving the same published records as the data API plus affiliate-commission calc
  name: THE COOP MCP server
  slug: mcp
artifact_total: 17
common:
- group: agent
  href: https://artifacts.apis.io/thecoop-media/agentic-access/thecoop-media-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/thecoop-media-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/thecoop-media/rate-limits/thecoop-media-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/thecoop-media-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/thecoop-media/plans/thecoop-media-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/thecoop-media-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/thecoop-media/rules/thecoop-media-rules.yml
  title: ''
  type: Spectral
  url: rules/thecoop-media-rules.yml
- group: design
  href: https://artifacts.apis.io/thecoop-media/json-ld/thecoop-media-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/thecoop-media-context.jsonld
- group: design
  href: https://artifacts.apis.io/thecoop-media/vocabulary/thecoop-media-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/thecoop-media-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/thecoop-media/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/thecoop-media/data-model/thecoop-media-data-model.yml
  title: ''
  type: DataModel
  url: data-model/thecoop-media-data-model.yml
- group: design
  href: https://artifacts.apis.io/thecoop-media/conventions/thecoop-media-conventions.yml
  title: ''
  type: Conventions
  url: conventions/thecoop-media-conventions.yml
- group: auth
  href: https://artifacts.apis.io/thecoop-media/security/thecoop-media-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/thecoop-media-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/thecoop-media/lifecycle/thecoop-media-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/thecoop-media-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/thecoop-media/errors/thecoop-media-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/thecoop-media-error-codes.yml
- group: design
  href: https://artifacts.apis.io/thecoop-media/errors/thecoop-media-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/thecoop-media-problem-types.yml
- group: design
  href: https://artifacts.apis.io/thecoop-media/conformance/thecoop-media-conformance.yml
  title: ''
  type: Conformance
  url: conformance/thecoop-media-conformance.yml
- group: agent
  href: https://artifacts.apis.io/thecoop-media/llms/thecoop-media-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/thecoop-media-llms.txt
- group: build
  href: https://artifacts.apis.io/thecoop-media/mcp/thecoop-media-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/thecoop-media-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/thecoop-media/mcp/thecoop-media-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/thecoop-media-mcp.yml
- group: auth
  href: https://artifacts.apis.io/thecoop-media/well-known/thecoop-media-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/thecoop-media-security.txt
- group: agent
  href: https://artifacts.apis.io/thecoop-media/well-known/thecoop-media-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/thecoop-media-well-known.yml
- group: build
  href: https://artifacts.apis.io/thecoop-media/integrations/thecoop-media-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/thecoop-media-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/thecoop-media/security/thecoop-media-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/thecoop-media-vulnerability-disclosure.yml
- group: other
  href: https://artifacts.apis.io/thecoop-media/hosts/thecoop-media-hosts.yml
  title: ''
  type: Hosts
  url: hosts/thecoop-media-hosts.yml
- group: other
  href: https://artifacts.apis.io/thecoop-media/vendors/thecoop-media-vendors.yml
  title: ''
  type: Vendors
  url: vendors/thecoop-media-vendors.yml
- group: auth
  href: https://artifacts.apis.io/thecoop-media/security/thecoop-media-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/thecoop-media-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://thecoop.media/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://thecoop.media/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://thecoop.media/terms
- group: operate
  title: ''
  type: Contact
  url: https://thecoop.media/about
- group: start
  title: ''
  type: DeveloperPortal
  url: https://thecoop.media/developers
- group: docs
  title: ''
  type: Documentation
  url: https://thecoop.media/developers
- group: operate
  title: ''
  type: Support
  url: https://thecoop.media/licensing/help
- group: other
  title: ''
  type: APIsJSON
  url: https://thecoop.media/apis.json
- group: other
  title: ''
  type: APICatalog
  url: https://thecoop.media/.well-known/api-catalog
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://thecoop.media/.well-known/agent-skills/index.json
created: '2026-11-25'
description: THE COOP is a B2B iGaming publication covering payments, platforms and technology. Its published articles, provider research, event records and glossary are available to AI assistants and applications through a free, public, read-only MCP server and REST API.
image: https://thecoop.media/og.png
json_schemas:
- name: Article
  property_count: 14
  slug: thecoop-media-article
- name: EventList
  property_count: 4
  slug: thecoop-media-event-list
- name: Event
  property_count: 14
  slug: thecoop-media-event
- name: PaymentCapabilitySearch
  property_count: 6
  slug: thecoop-media-payment-capability-search
- name: ProviderList
  property_count: 5
  slug: thecoop-media-provider-list
- name: Provider
  property_count: 12
  slug: thecoop-media-provider
jsonld:
- class_count: 14
  name: Thecoop Media Context
  property_count: 64
  slug: thecoop-media-context
layout: provider
mcp_servers:
- description: Remote MCP server at thecoop.media; 17 tools listed.
  name: THE COOP MCP server
  slug: the-coop-mcp-server
modified: '2026-12-03'
name: THE COOP
nav: Providers
network: true
overview: 'THE COOP publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including data API, and 1 more. Tagged areas include Journalism, iGaming, Publishing, Research, and Technology.


  The THE COOP catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  THE COOP''s developer surface includes documentation, support, and 32 more developer resources.'
plans:
- name: THE COOP Plans Pricing
  plan_count: 1
  slug: thecoop-media-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 2
  name: THE COOP Rate Limits
  slug: thecoop-media-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: THE COOP API Rules
  rule_count: 60
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 2
  slug: thecoop-media-rules
score:
  band: developing
  composite: 49.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.38
      facet: regulatory
      mean: 15.1
      score: 24.3
      weight: 0.15
    base: 48.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.57
  coverage:
    artifact_dirs: 23
    catalog_earned: 78.8
    catalog_earned_first_party: 16.0
    catalog_gap: 36.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 79.3
    developer_ergonomics: 30.2
    discoverability: 91.7
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 49.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: THE COOP Domain Security
  slug: thecoop-media-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: THE COOP Vulnerability Disclosure
  slug: thecoop-media-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: coop-research
  slug: thecoop-media-coop-research
  url: https://artifacts.apis.io/thecoop-media/skills/thecoop-media-coop-research.md
slug: thecoop-media
tags:
- Journalism
- iGaming
- Publishing
- Research
- Technology
- MCP
website: https://thecoop.media/
---
