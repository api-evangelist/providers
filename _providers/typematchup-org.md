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
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 45.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: TypeMatchup Agentic Access
  operation_count: 3
  slug: typematchup-org-agentic-access
  summary_line: 3 operations · 2 acting
api_count: 1
apis:
- baseURL: https://www.typematchup.org
  baseurl_source: declared
  description: Pokemon directory search
  name: TypeMatchup Directory API
  slug: typematchup-org-directory-api
- baseURL: https://www.typematchup.org
  baseurl_source: declared
  description: Model Context Protocol JSON-RPC endpoint
  name: TypeMatchup MCP API
  slug: typematchup-org-mcp-api
artifact_total: 5
common:
- group: other
  href: https://artifacts.apis.io/typematchup-org/capabilities/typematchup-org-capability-edges.yml
  title: TypeMatchup Business Capability Map
  type: CapabilityMap
  url: capabilities/typematchup-org-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/typematchup-org/agentic-access/typematchup-org-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/typematchup-org-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/typematchup-org/rules/typematchup-org-rules.yml
  title: ''
  type: Spectral
  url: rules/typematchup-org-rules.yml
- group: design
  href: https://artifacts.apis.io/typematchup-org/vocabulary/typematchup-org-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/typematchup-org-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/typematchup-org/conformance/typematchup-org-conformance.yml
  title: ''
  type: Conformance
  url: conformance/typematchup-org-conformance.yml
- group: agent
  href: https://artifacts.apis.io/typematchup-org/llms/typematchup-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/typematchup-org-llms.txt
- group: other
  href: https://artifacts.apis.io/typematchup-org/a2a/typematchup-org-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/typematchup-org-a2a.yml
- group: agent
  href: https://artifacts.apis.io/typematchup-org/well-known/typematchup-org-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/typematchup-org-well-known.yml
- group: other
  href: https://artifacts.apis.io/typematchup-org/hosts/typematchup-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/typematchup-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/typematchup-org/vendors/typematchup-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/typematchup-org-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.typematchup.org/terms
- group: operate
  title: ''
  type: Support
  url: https://www.typematchup.org/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.typematchup.org/privacy
- group: company
  title: ''
  type: Blog
  url: https://www.typematchup.org/blog
- group: auth
  href: https://artifacts.apis.io/typematchup-org/security/typematchup-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/typematchup-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.typematchup.org
- group: docs
  title: ''
  type: Documentation
  url: https://www.typematchup.org/openapi.json
created: '2026-12-08'
description: TypeMatchup is an independent, fan‑made Pokémon type matchup reference offering calculators, charts, Pokémon pages, and strategy guides. It provides tools such as a dual‑type calculator, team coverage analyzer, and battle simulator to help players understand weaknesses, resistances, and immunities across the modern 18‑type chart. The site is unaffiliated with Nintendo, Game Freak, Creatures Inc., or The Pokémon Company, and operates as a community‑driven resource.
image: https://www.typematchup.org/og-image.svg
layout: provider
modified: '2026-12-08'
name: TypeMatchup
nav: Providers
network: true
overview: 'TypeMatchup publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Directory API and MCP API. Tagged areas include Pokemon, Type Calculator, Battle Simulator, Team Builder, and AI Assistant.


  The TypeMatchup catalog on APIs.io includes 1 Spectral governance ruleset.


  TypeMatchup''s developer surface includes support, engineering blog, documentation, and 14 more developer resources.'
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: TypeMatchup API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: typematchup-org-rules
score:
  band: thin
  composite: 29.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.29
      facet: regulatory
      mean: 17.9
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.44
  coverage:
    artifact_dirs: 17
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 48.7
    developer_ergonomics: 16.3
    discoverability: 83.9
    operational_transparency: 0.0
  previous_composite: 29.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: TypeMatchup Domain Security
  slug: typematchup-org-domain-security
  summary_line: TLSv1.3 · DNSSEC
slug: typematchup-org
tags:
- Pokemon
- Type Calculator
- Battle Simulator
- Team Builder
- AI Assistant
website: https://www.typematchup.org
---
