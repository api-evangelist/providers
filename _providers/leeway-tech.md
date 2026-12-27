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
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: na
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 42.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Leeway Agentic Access
  operation_count: 66
  slug: leeway-tech-agentic-access
  summary_line: 66 operations
api_count: 1
apis:
- baseURL: https://api.leeway.tech
  baseurl_source: declared
  description: The Public API from Leeway — 66 operation(s) for public.
  name: Leeway Public API
  slug: leeway-tech-public-api
artifact_total: 6
common:
- group: other
  href: https://artifacts.apis.io/leeway-tech/capabilities/leeway-tech-capability-edges.yml
  title: Leeway Business Capability Map
  type: CapabilityMap
  url: capabilities/leeway-tech-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/leeway-tech/agentic-access/leeway-tech-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/leeway-tech-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/leeway-tech/plans/leeway-tech-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/leeway-tech-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/leeway-tech/rules/leeway-tech-rules.yml
  title: ''
  type: Spectral
  url: rules/leeway-tech-rules.yml
- group: design
  href: https://artifacts.apis.io/leeway-tech/errors/leeway-tech-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/leeway-tech-problem-types.yml
- group: design
  href: https://artifacts.apis.io/leeway-tech/conformance/leeway-tech-conformance.yml
  title: ''
  type: Conformance
  url: conformance/leeway-tech-conformance.yml
- group: agent
  href: https://artifacts.apis.io/leeway-tech/llms/leeway-tech-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/leeway-tech-llms.txt
- group: agent
  href: https://artifacts.apis.io/leeway-tech/well-known/leeway-tech-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/leeway-tech-well-known.yml
- group: other
  href: https://artifacts.apis.io/leeway-tech/hosts/leeway-tech-hosts.yml
  title: ''
  type: Hosts
  url: hosts/leeway-tech-hosts.yml
- group: start
  title: ''
  type: Login
  url: https://leeway.tech/login
- group: other
  title: ''
  type: Leadership
  url: https://leeway.tech/team/all
- group: auth
  href: https://artifacts.apis.io/leeway-tech/authentication/leeway-tech-authentication.yml
  title: ''
  type: Authentication
  url: authentication/leeway-tech-authentication.yml
- group: auth
  href: https://artifacts.apis.io/leeway-tech/security/leeway-tech-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/leeway-tech-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://leeway.tech/
- group: docs
  title: ''
  type: Documentation
  url: https://leeway.tech/api-doc/general
- group: docs
  title: ''
  type: APIReference
  url: https://leeway.tech/api-doc/general
- group: company
  title: ''
  type: Blog
  url: https://leeway.tech/blog/overview
- group: commercial
  title: ''
  type: Pricing
  url: https://leeway.tech/payment/plans
- group: commercial
  title: ''
  type: TermsOfService
  url: https://leeway.tech/agb
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://leeway.tech/datenschutz
- group: operate
  title: ''
  type: Support
  url: https://leeway.tech/kontakt
created: '2026-11-15'
description: Leeway provides AI‑driven stock analysis and market research tools. Their platform offers fundamental analysis, stock ranking, comparative metrics, and AI‑generated market insights for investors and institutions. It includes a data API for financial and price data, MCP integration for AI agents, and various research services, aiming to democratize sophisticated investment analysis through machine learning.
image: https://leeway.tech/assets/titletechimage-min.avif
layout: provider
modified: '2026-11-15'
name: Leeway
nav: Providers
network: true
overview: 'Leeway publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Public API. Tagged areas include Company, Artificial Intelligence, Finance, Stock Analysis, and Market Research.


  The Leeway catalog on APIs.io includes 1 Spectral governance ruleset.


  Leeway''s developer surface includes authentication, documentation, API reference, engineering blog, pricing, support, and 15 more developer resources.'
plans:
- name: Leeway Plans Pricing
  plan_count: 10
  slug: leeway-tech-plans-pricing
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 72
  extends:
  - spectral:oas
  name: Leeway API Rules
  rule_count: 31
  severity_counts:
    error: 27
    hint: 0
    info: 1
    warn: 3
  slug: leeway-tech-rules
score:
  band: developing
  composite: 41.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 40.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.3
  coverage:
    artifact_dirs: 19
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 47.8
    developer_ergonomics: 34.9
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/leeway-tech/leeway-tech-2026-12-08T224251.png
security:
- kind: authentication
  name: Leeway Authentication
  slug: leeway-tech-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Leeway Domain Security
  slug: leeway-tech-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: leeway-tech
tags:
- Company
- Artificial Intelligence
- Finance
- Stock Analysis
- Market Research
website: https://leeway.tech/
---
