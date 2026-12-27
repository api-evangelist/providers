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
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 45.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: OutilsIA Agentic Access
  operation_count: 3
  slug: outilsia-fr-agentic-access
  summary_line: 3 operations
api_count: 1
apis:
- description: The Favicon.ico API from OutilsIA — 1 operation(s) for favicon.ico.
  name: OutilsIA Favicon.ico API
  slug: outilsia-fr-favicon-ico-api
- description: The Health API from OutilsIA — 2 operation(s) for health.
  name: OutilsIA Health API
  slug: outilsia-fr-health-api
artifact_total: 7
common:
- group: agent
  href: https://artifacts.apis.io/outilsia-fr/agentic-access/outilsia-fr-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/outilsia-fr-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/outilsia-fr/rules/outilsia-fr-rules.yml
  title: ''
  type: Spectral
  url: rules/outilsia-fr-rules.yml
- group: agent
  href: https://artifacts.apis.io/outilsia-fr/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/outilsia-fr/conformance/outilsia-fr-conformance.yml
  title: ''
  type: Conformance
  url: conformance/outilsia-fr-conformance.yml
- group: agent
  href: https://artifacts.apis.io/outilsia-fr/llms/outilsia-fr-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/outilsia-fr-llms.txt
- group: agent
  href: https://artifacts.apis.io/outilsia-fr/mcp/outilsia-fr-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/outilsia-fr-mcp.yml
- group: agent
  href: https://artifacts.apis.io/outilsia-fr/well-known/outilsia-fr-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/outilsia-fr-well-known.yml
- group: other
  href: https://artifacts.apis.io/outilsia-fr/hosts/outilsia-fr-hosts.yml
  title: ''
  type: Hosts
  url: hosts/outilsia-fr-hosts.yml
- group: other
  href: https://artifacts.apis.io/outilsia-fr/vendors/outilsia-fr-vendors.yml
  title: ''
  type: Vendors
  url: vendors/outilsia-fr-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://outilsia.fr/mentions-legales
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://outilsia.fr/confidentialite-plugin-outilsia
- group: start
  title: ''
  type: Login
  url: https://outilsia.fr/login
- group: auth
  href: https://artifacts.apis.io/outilsia-fr/security/outilsia-fr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/outilsia-fr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://outilsia.fr/
- group: company
  title: ''
  type: Blog
  url: https://outilsia.fr/blog
- group: company
  title: ''
  type: About
  url: https://outilsia.fr/about
created: '2026-11-20'
description: OutilsIA est un éditeur français de logiciels d'IA locale, proposant des applications Rust telles que Local Cockpit, Maestro, SiliconCote, Cadence, ScoreBot, MemoryForge, PromptForge et Vintage AI Studio. Fondée le 2 avril 2026, l'entreprise se concentre sur des mesures datées et des solutions indépendantes, offrant des guides et des outils pour exploiter l'intelligence artificielle directement sur le PC. Elle opère sous la marque ScoreZenith et vise à démocratiser l'IA locale en France.
image: https://outilsia.fr/static/og-home.png
layout: provider
mcp_servers:
- description: Remote MCP server at outilsia.fr.
  name: OutilsIA MCP Server
  slug: outilsia-fr-mcp-yml
modified: '2026-11-20'
name: OutilsIA
nav: Providers
network: true
overview: 'OutilsIA publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Favicon.ico API and Health API. Tagged areas include Artificial Intelligence, Rust, Local-IA, French, and Software.


  The OutilsIA catalog on APIs.io includes 1 Spectral governance ruleset.


  OutilsIA''s developer surface includes engineering blog and 15 more developer resources.'
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 58
  extends:
  - spectral:oas
  name: OutilsIA API Rules
  rule_count: 17
  severity_counts:
    error: 15
    hint: 0
    info: 1
    warn: 1
  slug: outilsia-fr-rules
score:
  band: emerging
  composite: 25.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.44
      facet: regulatory
      mean: 15.1
      score: 12.2
      weight: 0.15
    base: 26.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.87
  coverage:
    artifact_dirs: 14
    catalog_earned: 36.5
    catalog_earned_first_party: 0.0
    catalog_gap: 63.5
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.8
    contract_governance: 18.2
    contract_quality: 38.7
    developer_ergonomics: 4.1
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: OutilsIA Domain Security
  slug: outilsia-fr-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 1
skills:
- name: getting-started
  slug: outilsia-fr-getting_started
  url: https://artifacts.apis.io/outilsia-fr/skills/outilsia-fr-getting_started.md
slug: outilsia-fr
tags:
- Artificial Intelligence
- Rust
- Local-IA
- French
- Software
website: https://outilsia.fr/
---
