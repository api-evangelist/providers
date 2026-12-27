---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: conformant
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 36.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Hedge Fund Alpha Agentic Access
  operation_count: 2
  slug: hedgefundalpha-com-agentic-access
  summary_line: 2 operations · 1 acting
api_count: 1
apis:
- description: Public-only discovery and deterministic A2A interface. MCP uses the MCP Streamable HTTP protocol at /mcp.
  name: Public Agent Service
  slug: public-agent-service
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/hedgefundalpha-com/agentic-access/hedgefundalpha-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hedgefundalpha-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/hedgefundalpha-com/rules/hedgefundalpha-com-rules.yml
  title: ''
  type: Spectral
  url: rules/hedgefundalpha-com-rules.yml
- group: design
  href: https://artifacts.apis.io/hedgefundalpha-com/errors/hedgefundalpha-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hedgefundalpha-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hedgefundalpha-com/conformance/hedgefundalpha-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hedgefundalpha-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/hedgefundalpha-com/llms/hedgefundalpha-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hedgefundalpha-com-llms.txt
- group: other
  href: https://artifacts.apis.io/hedgefundalpha-com/a2a/hedgefundalpha-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/hedgefundalpha-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/hedgefundalpha-com/well-known/hedgefundalpha-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hedgefundalpha-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/hedgefundalpha-com/hosts/hedgefundalpha-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hedgefundalpha-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/hedgefundalpha-com/vendors/hedgefundalpha-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hedgefundalpha-com-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hedgefundalpha.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://hedgefundalpha.com/news/
- group: auth
  href: https://artifacts.apis.io/hedgefundalpha-com/security/hedgefundalpha-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hedgefundalpha-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hedgefundalpha.com/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://hedgefundalpha.com/.well-known/agent-skills/index.json
created: '2026-11-11'
description: Hedge Fund Alpha (HFA), formerly known as ValueWalkPremium, is an institutional investor intelligence service offering a large database of hedge fund letters, conference pitches, and manager interviews. It provides tools for filtering managers or stocks, market updates, and evergreen content aimed at enriching investment strategies for institutional and retail investors. Over 15 years of operation, HFA curates exclusive insights on the hedge fund industry with a focus on equity and emerging managers.
image: https://hedgefundalpha.com/wp-content/uploads/2024/03/HedgeFundAlpha.avif
layout: provider
modified: '2026-11-11'
name: Hedge Fund Alpha
nav: Providers
network: true
overview: 'Hedge Fund Alpha is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Finance, Hedge Funds, Investment, and Data.


  The Hedge Fund Alpha catalog on APIs.io includes 1 Spectral governance ruleset.'
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 60
  extends:
  - spectral:oas
  name: Hedge Fund Alpha API Rules
  rule_count: 19
  severity_counts:
    error: 17
    hint: 0
    info: 1
    warn: 1
  slug: hedgefundalpha-com-rules
score:
  band: emerging
  composite: 14.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.31
      facet: regulatory
      mean: 15.1
      score: 17.2
      weight: 0.15
    base: 13.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.03
  coverage:
    artifact_dirs: 14
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 6.3
    discoverability: 85.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.0
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hedgefundalpha-com/hedgefundalpha-com-2026-12-08T214140.png
security:
- kind: domain-security
  name: Hedge Fund Alpha Domain Security
  slug: hedgefundalpha-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: hedgefundalpha-com
tags:
- Company
- Finance
- Hedge Funds
- Investment
- Data
website: https://hedgefundalpha.com/
---
