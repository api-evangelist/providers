---
access_model:
  confidence: medium
  label: Free
  onboarding: unknown
  pricing: free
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
    agent_card: near-conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: open
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 43.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Olsig Agentic Access
  operation_count: 17
  slug: olsig-io-agentic-access
  summary_line: 17 operations
api_count: 1
apis:
- description: Zero-auth hosted remote MCP server (Streamable HTTP) exposing read-only tools for market concept resolution, live signals, money flow, venue spreads, track record, briefings, semantic contracts, causa
  name: Olsig Public Intelligence MCP
  slug: public-intelligence-mcp
- baseURL: https://olsig.io
  baseurl_source: declared
  description: The Fx API from Olsig, for fx.
  name: Olsig Fx API
  slug: olsig-io-fx-api
- baseURL: https://olsig.io
  baseurl_source: declared
  description: The Health API from Olsig, for health.
  name: Olsig Health API
  slug: olsig-io-health-api
- baseURL: https://olsig.io
  baseurl_source: declared
  description: The Public API from Olsig, for public.
  name: Olsig Public API
  slug: olsig-io-public-api
artifact_total: 15
common:
- group: agent
  href: https://artifacts.apis.io/olsig-io/agentic-access/olsig-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/olsig-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/olsig-io/plans/olsig-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/olsig-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/olsig-io/rules/olsig-io-rules.yml
  title: ''
  type: Spectral
  url: rules/olsig-io-rules.yml
- group: agent
  href: https://artifacts.apis.io/olsig-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/olsig-io/components/olsig-io-components.yml
  title: ''
  type: Components
  url: components/olsig-io-components.yml
- group: design
  href: https://artifacts.apis.io/olsig-io/conventions/olsig-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/olsig-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/olsig-io/authentication/olsig-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/olsig-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/olsig-io/lifecycle/olsig-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/olsig-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/olsig-io/errors/olsig-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/olsig-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/olsig-io/conformance/olsig-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/olsig-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/olsig-io/llms/olsig-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/olsig-io-llms.txt
- group: other
  href: https://artifacts.apis.io/olsig-io/a2a/olsig-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/olsig-io-a2a.yml
- group: build
  href: https://artifacts.apis.io/olsig-io/mcp/olsig-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/olsig-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/olsig-io/well-known/olsig-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/olsig-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/olsig-io/hosts/olsig-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/olsig-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/olsig-io/integrations/olsig-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/olsig-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/olsig-io/vendors/olsig-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/olsig-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/olsig-io/packages/olsig-io-packages.yml
  title: ''
  type: SDKs
  url: packages/olsig-io-packages.yml
- group: build
  href: https://artifacts.apis.io/olsig-io/packages/olsig-io-packages.yml
  title: ''
  type: Packages
  url: packages/olsig-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/olsig-io/security/olsig-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/olsig-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://olsig.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://olsig.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://olsig.io/privacy
- group: company
  title: ''
  type: Blog
  url: https://olsig.io/briefings
- group: company
  title: ''
  type: BlogRSS
  url: https://olsig.io/feed.xml
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/jjongguet-org/olsig-mcp
- group: docs
  title: ''
  type: Documentation
  url: https://olsig.io/llms.txt
created: '2026-12-25'
description: Olsig is a free, non-commercial prediction market intelligence terminal that aggregates live Polymarket and Kalshi implied probabilities, 24-hour probability shifts, cross-venue spreads, $10K+ large-order money flows, KR/US/SG cross-asset impact mapping and a settled-outcome Brier calibration ledger, in English and Korean. It publishes a keyless read-only public REST API with an OpenAPI 3.1 contract and a zero-auth hosted remote MCP server (Olsig Public Intelligence MCP).
image: https://olsig.io/og/home.png?lang=en
layout: provider
mcp_servers:
- description: Remote MCP server at olsig.io over streamable HTTP; 9 tools listed.
  name: Olsig Public Intelligence MCP
  slug: olsig-public-intelligence-mcp
- description: ''
  name: MCP registry manifest (provider-hosted)
  slug: mcp-registry-manifest-provider-hosted
modified: '2026-12-25'
name: Olsig
nav: Providers
network: true
overview: 'Olsig publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Fx API, Health API, Public API, and 1 more. Tagged areas include Company, Prediction Markets, Market Data, Financial Data, and MCP.


  The Olsig catalog on APIs.io includes 1 Spectral governance ruleset.


  Olsig''s developer surface includes authentication, engineering blog, documentation, and 24 more developer resources.'
plans:
- name: Olsig Plans Pricing
  plan_count: 1
  slug: olsig-io-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 0
  name: Olsig Rate Limits
  slug: olsig-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Olsig API Rules
  rule_count: 39
  severity_counts:
    error: 34
    hint: 0
    info: 2
    warn: 3
  slug: olsig-io-rules
score:
  band: thin
  composite: 37.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.83
      facet: regulatory
      mean: 20.6
      score: 26.1
      weight: 0.15
    base: 36.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.56
  coverage:
    artifact_dirs: 23
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 48.9
    developer_ergonomics: 32.0
    discoverability: 85.0
    operational_transparency: 4.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 26.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Olsig Authentication
  slug: olsig-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Olsig Domain Security
  slug: olsig-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: olsig-io-check-calibration
  slug: olsig-io-check-calibration
  url: https://artifacts.apis.io/olsig-io/skills/olsig-io-check-calibration.md
- name: olsig-io-read-live-signals
  slug: olsig-io-read-live-signals
  url: https://artifacts.apis.io/olsig-io/skills/olsig-io-read-live-signals.md
- name: olsig-io-trace-causal-impact
  slug: olsig-io-trace-causal-impact
  url: https://artifacts.apis.io/olsig-io/skills/olsig-io-trace-causal-impact.md
slug: olsig-io
tags:
- Company
- Prediction Markets
- Market Data
- Financial Data
- MCP
- Causal Graph
- Open Data
- South Korea
website: https://olsig.io/
---
