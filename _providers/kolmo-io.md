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
  band: agent-aware
  dimensions:
    agent_card: flavored
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 28.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Kolmo Construction Agentic Access
  operation_count: 18
  slug: kolmo-io-agentic-access
  summary_line: 18 operations · 1 acting
api_count: 1
apis:
- baseURL: https://www.kolmo.io
  baseurl_source: declared
  description: The Public API from Kolmo Construction — 18 operation(s) for public.
  name: Kolmo Construction Public API
  slug: kolmo-io-public-api
artifact_total: 7
common:
- group: agent
  href: https://artifacts.apis.io/kolmo-io/agentic-access/kolmo-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/kolmo-io-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/kolmo-io/rules/kolmo-io-rules.yml
  title: ''
  type: Spectral
  url: rules/kolmo-io-rules.yml
- group: agent
  href: https://artifacts.apis.io/kolmo-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  title: ''
  type: Security
  url: https://www.kolmo.io/privacy-policy
- group: design
  href: https://artifacts.apis.io/kolmo-io/errors/kolmo-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/kolmo-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/kolmo-io/conformance/kolmo-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kolmo-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/kolmo-io/llms/kolmo-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kolmo-io-llms.txt
- group: other
  href: https://artifacts.apis.io/kolmo-io/a2a/kolmo-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/kolmo-io-a2a.yml
- group: agent
  href: https://artifacts.apis.io/kolmo-io/mcp/kolmo-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/kolmo-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/kolmo-io/well-known/kolmo-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/kolmo-io-security.txt
- group: auth
  href: https://artifacts.apis.io/kolmo-io/well-known/kolmo-io-kolmo-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/kolmo-io-kolmo-security.txt
- group: agent
  href: https://artifacts.apis.io/kolmo-io/well-known/kolmo-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kolmo-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/kolmo-io/hosts/kolmo-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kolmo-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/kolmo-io/vendors/kolmo-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kolmo-io-vendors.yml
- group: company
  title: ''
  type: Blog
  url: https://www.kolmo.io/blog
- group: docs
  title: ''
  type: APIReference
  url: https://www.kolmo.io/developers
- group: auth
  href: https://artifacts.apis.io/kolmo-io/security/kolmo-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/kolmo-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/kolmo-io/security/kolmo-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kolmo-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kolmo.io/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.kolmo.io/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.kolmo.io/terms-of-service
created: '2026-11-13'
description: Kolmo Construction is a Seattle‑based general contractor offering residential remodeling, commercial construction, and public works services across the greater Puget Sound area. The company provides design‑build solutions, cost calculators, permit lookup tools, and a portfolio of projects ranging from kitchen remodels to municipal facility upgrades. Kolmo emphasizes licensed, bonded, and insured work, with a focus on quality, sustainability, and client collaboration.
image: https://www.kolmo.io/og-image.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at www.kolmo.io.
  name: Kolmo Construction MCP Server
  slug: kolmo-io-mcp-yml
modified: '2026-11-13'
name: Kolmo Construction
nav: Providers
network: true
overview: 'Kolmo Construction publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Public API. Tagged areas include Construction, General Contractor, Residential Remodeling, Commercial Construction, and Seattle.


  The Kolmo Construction catalog on APIs.io includes 1 Spectral governance ruleset.


  Kolmo Construction''s developer surface includes engineering blog, API reference, and 19 more developer resources.'
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: Kolmo Construction API Rules
  rule_count: 37
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 1
  slug: kolmo-io-rules
score:
  band: thin
  composite: 31.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.52
  coverage:
    artifact_dirs: 20
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 52.0
    developer_ergonomics: 11.0
    discoverability: 85.0
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 31.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/kolmo-io/kolmo-io-2026-12-08T223251.png
security:
- kind: domain-security
  name: Kolmo Construction Domain Security
  slug: kolmo-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Kolmo Construction Vulnerability Disclosure
  slug: kolmo-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: kolmo-io-calculate-estimate
  slug: kolmo-io-calculate-estimate
  url: https://artifacts.apis.io/kolmo-io/skills/kolmo-io-calculate-estimate.md
slug: kolmo-io
tags:
- Construction
- General Contractor
- Residential Remodeling
- Commercial Construction
- Seattle
website: https://kolmo.io/
---
