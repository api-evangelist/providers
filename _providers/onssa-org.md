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
    agent_card: conformant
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
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Onça Agentic Access
  operation_count: 3
  slug: onssa-org-agentic-access
  summary_line: 3 operations · 2 acting
api_count: 1
apis:
- baseURL: https://onssa.org
  baseurl_source: declared
  description: The Agent API from Onça — 1 operation(s) for agent.
  name: Onça Agent API
  slug: onssa-org-agent-api
- baseURL: https://onssa.org
  baseurl_source: declared
  description: The Ask API from Onça — 1 operation(s) for ask.
  name: Onça Ask API
  slug: onssa-org-ask-api
- baseURL: https://onssa.org
  baseurl_source: declared
  description: The Feed API from Onça — 1 operation(s) for feed.
  name: Onça Feed API
  slug: onssa-org-feed-api
artifact_total: 9
common:
- group: other
  href: https://artifacts.apis.io/onssa-org/capabilities/onssa-org-capability-edges.yml
  title: Onça Business Capability Map
  type: CapabilityMap
  url: capabilities/onssa-org-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/onssa-org/agentic-access/onssa-org-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/onssa-org-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/onssa-org/plans/onssa-org-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/onssa-org-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/onssa-org/rules/onssa-org-rules.yml
  title: ''
  type: Spectral
  url: rules/onssa-org-rules.yml
- group: agent
  href: https://artifacts.apis.io/onssa-org/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/onssa-org/errors/onssa-org-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/onssa-org-problem-types.yml
- group: design
  href: https://artifacts.apis.io/onssa-org/conformance/onssa-org-conformance.yml
  title: ''
  type: Conformance
  url: conformance/onssa-org-conformance.yml
- group: agent
  href: https://artifacts.apis.io/onssa-org/llms/onssa-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/onssa-org-llms.txt
- group: other
  href: https://artifacts.apis.io/onssa-org/a2a/onssa-org-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/onssa-org-a2a.yml
- group: agent
  href: https://artifacts.apis.io/onssa-org/well-known/onssa-org-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/onssa-org-well-known.yml
- group: other
  href: https://artifacts.apis.io/onssa-org/hosts/onssa-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/onssa-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/onssa-org/vendors/onssa-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/onssa-org-vendors.yml
- group: docs
  title: ''
  type: APIReference
  url: https://onssa.org/llms.txt
- group: auth
  href: https://artifacts.apis.io/onssa-org/authentication/onssa-org-authentication.yml
  title: ''
  type: Authentication
  url: authentication/onssa-org-authentication.yml
- group: auth
  href: https://artifacts.apis.io/onssa-org/security/onssa-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/onssa-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://onssa.org/
- group: docs
  title: ''
  type: Documentation
  url: https://onssa.org/docs/
- group: commercial
  title: ''
  type: Pricing
  url: https://onssa.org/pricing.html
created: '2026-11-19'
description: Onça provides continuous competitive intelligence for Brazilian financial sector strategy teams. It offers sector‑specific SaaS modules covering banking, fintech, investment‑banking, insurance, asset‑management, wealth‑management, crypto, betting and more. Customers receive real‑time signals, source citations, and weekly email summaries, with a free 14‑day trial and tiered pricing per sector.
layout: provider
modified: '2026-11-19'
name: Onça
nav: Providers
network: true
overview: 'Onça publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Agent API, Ask API, and Feed API. Tagged areas include Finance, Software-as-a-Service, Competitive Intelligence, Brazil, and B2B.


  The Onça catalog on APIs.io includes 1 Spectral governance ruleset.


  Onça''s developer surface includes API reference, authentication, documentation, pricing, and 14 more developer resources.'
plans:
- name: Onça Plans Pricing
  plan_count: 8
  slug: onssa-org-plans-pricing
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Onça API Rules
  rule_count: 50
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 1
  slug: onssa-org-rules
score:
  band: thin
  composite: 36.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.46
  coverage:
    artifact_dirs: 19
    catalog_earned: 51.5
    catalog_earned_first_party: 12.0
    catalog_gap: 63.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 59.8
    developer_ergonomics: 34.2
    discoverability: 69.6
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Onça Authentication
  slug: onssa-org-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Onça Domain Security
  slug: onssa-org-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: ask
  slug: onssa-org-ask
  url: https://artifacts.apis.io/onssa-org/skills/onssa-org-ask.md
slug: onssa-org
tags:
- Finance
- Software-as-a-Service
- Competitive Intelligence
- Brazil
- B2B
website: https://onssa.org/
---
