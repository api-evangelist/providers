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
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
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
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 7.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: NumerTel Agentic Access
  operation_count: 3
  slug: numertel-pl-agentic-access
  summary_line: 3 operations
api_count: 1
apis:
- description: Sprawdzanie polskich numerów telefonów, domen oszustów (Lista Ostrzeżeń CERT) i wskaźników nadużyć w Polsce.
  name: NumerTel API
  slug: numertel-api
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/numertel-pl/agentic-access/numertel-pl-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/numertel-pl-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/numertel-pl/rules/numertel-pl-rules.yml
  title: ''
  type: Spectral
  url: rules/numertel-pl-rules.yml
- group: design
  href: https://artifacts.apis.io/numertel-pl/errors/numertel-pl-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/numertel-pl-problem-types.yml
- group: design
  href: https://artifacts.apis.io/numertel-pl/conformance/numertel-pl-conformance.yml
  title: ''
  type: Conformance
  url: conformance/numertel-pl-conformance.yml
- group: agent
  href: https://artifacts.apis.io/numertel-pl/llms/numertel-pl-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/numertel-pl-llms.txt
- group: agent
  href: https://artifacts.apis.io/numertel-pl/mcp/numertel-pl-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/numertel-pl-mcp.yml
- group: other
  href: https://artifacts.apis.io/numertel-pl/hosts/numertel-pl-hosts.yml
  title: ''
  type: Hosts
  url: hosts/numertel-pl-hosts.yml
- group: other
  href: https://artifacts.apis.io/numertel-pl/vendors/numertel-pl-vendors.yml
  title: ''
  type: Vendors
  url: vendors/numertel-pl-vendors.yml
- group: company
  title: ''
  type: Blog
  url: https://numertel.pl/blog
- group: auth
  href: https://artifacts.apis.io/numertel-pl/security/numertel-pl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/numertel-pl-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://numertel.pl/
- group: docs
  title: ''
  type: Documentation
  url: https://numertel.pl/dla-deweloperow
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://numertel.pl/polityka-prywatnosci
- group: commercial
  title: ''
  type: TermsOfService
  url: https://numertel.pl/regulamin
created: '2026-11-19'
description: NumerTel.pl provides a free service for Polish users to look up phone numbers, identify callers, and detect spam, telemarketing, or fraudulent calls. The platform aggregates a database of over 130 million numbers across all operators and MVNOs, offering search, SMS scanner, fraud warnings, white‑list, and detailed number information sourced from public regulator data (UKE). It aims to help users avoid unwanted calls and scams by providing opinions, ratings, and verification tools.
image: https://numertel.pl/icon.svg
layout: provider
mcp_servers:
- description: Remote MCP server at numertel.pl.
  name: NumerTel MCP Server
  slug: numertel-pl-mcp-yml
modified: '2026-11-19'
name: NumerTel
nav: Providers
network: true
overview: 'NumerTel is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Telecommunications, Phone Lookup, Spam Detection, and Poland.


  The NumerTel catalog on APIs.io includes 1 Spectral governance ruleset.


  NumerTel''s developer surface includes engineering blog, documentation, and 12 more developer resources.'
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 75
  extends:
  - spectral:oas
  name: NumerTel API Rules
  rule_count: 34
  severity_counts:
    error: 32
    hint: 0
    info: 1
    warn: 1
  slug: numertel-pl-rules
score:
  band: emerging
  composite: 13.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 20.4
      score: 12.2
      weight: 0.15
    base: 14.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.34
  coverage:
    artifact_dirs: 14
    catalog_earned: 36.5
    catalog_earned_first_party: 0.0
    catalog_gap: 78.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 66.7
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - poland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - cee
    - europe
  previous_composite: 13.3
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: NumerTel Domain Security
  slug: numertel-pl-domain-security
  summary_line: TLSv1.3 · HSTS
slug: numertel-pl
tags:
- Telecommunications
- Phone Lookup
- Spam Detection
- Poland
website: https://numertel.pl/
---
