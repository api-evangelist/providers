---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 1
  name: SuVerse Agentic Access
  operation_count: 15
  slug: suverse-io-agentic-access
  summary_line: 15 operations · 13 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.suverse.io
  baseurl_source: declared
  description: The Freight API from SuVerse, for freight.
  name: SuVerse Freight API
  slug: suverse-io-freight-api
- baseURL: https://api.suverse.io
  baseurl_source: declared
  description: The Gov API from SuVerse, for gov.
  name: SuVerse Gov API
  slug: suverse-io-gov-api
- baseURL: https://api.suverse.io
  baseurl_source: declared
  description: The Health API from SuVerse, for health.
  name: SuVerse Health API
  slug: suverse-io-health-api
artifact_total: 8
common:
- group: agent
  href: https://artifacts.apis.io/suverse-io/agentic-access/suverse-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/suverse-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/suverse-io/plans/suverse-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/suverse-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/suverse-io/rules/suverse-io-rules.yml
  title: ''
  type: Spectral
  url: rules/suverse-io-rules.yml
- group: build
  href: https://artifacts.apis.io/suverse-io/cli/suverse-io-cli.yml
  title: ''
  type: CLI
  url: cli/suverse-io-cli.yml
- group: design
  href: https://artifacts.apis.io/suverse-io/errors/suverse-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/suverse-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/suverse-io/conformance/suverse-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/suverse-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/suverse-io/llms/suverse-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/suverse-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/suverse-io/mcp/suverse-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/suverse-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/suverse-io/hosts/suverse-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/suverse-io-hosts.yml
- group: start
  title: ''
  type: Login
  url: https://www.suverse.io/my/login
- group: auth
  href: https://artifacts.apis.io/suverse-io/security/suverse-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/suverse-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.suverse.io/
- group: docs
  title: ''
  type: Documentation
  url: https://www.suverse.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.suverse.io/docs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.suverse.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.suverse.io/privacy
created: '2026-12-24'
description: SuVerse is an AI‑driven platform that helps local businesses become discoverable by AI assistants. By analyzing a business’s website or basic information, SuVerse generates a detailed “card” containing services, pricing, hours, and contact details, which is then indexed in a catalogue that AI assistants can query. The service is free, requires no sign‑up or payment card, and aims to ensure that when customers ask AI assistants “who to call,” the business appears as a recommended option. SuVerse also provides documentation for developers and maintains transparent terms and privacy policies.
image: https://www.suverse.io/home-v08/og.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at www.suverse.io.
  name: SuVerse MCP Server
  slug: suverse-io-mcp-yml
modified: '2026-12-24'
name: SuVerse
nav: Providers
network: true
overview: 'SuVerse publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Freight API, Gov API, and Health API. Tagged areas include Company, Artificial Intelligence, Business Discovery, Local Businesses, and Platform.


  The SuVerse catalog on APIs.io includes 1 Spectral governance ruleset.


  SuVerse''s developer surface includes CLI, documentation, API reference, and 13 more developer resources.'
plans:
- name: SuVerse Plans Pricing
  plan_count: 3
  slug: suverse-io-plans-pricing
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 71
  extends:
  - spectral:oas
  name: SuVerse API Rules
  rule_count: 30
  severity_counts:
    error: 25
    hint: 0
    info: 4
    warn: 1
  slug: suverse-io-rules
score:
  band: thin
  composite: 38.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.44
      facet: regulatory
      mean: 15.1
      score: 12.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.11
  coverage:
    artifact_dirs: 17
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 31.8
    contract_quality: 48.7
    developer_ergonomics: 25.6
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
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
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: SuVerse Domain Security
  slug: suverse-io-domain-security
  summary_line: TLSv1.3 · DMARC
slug: suverse-io
tags:
- Company
- Artificial Intelligence
- Business Discovery
- Local Businesses
- Platform
website: https://www.suverse.io/
---
