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
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 22.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Kessen Maschinenbau Agentic Access
  operation_count: 4
  slug: kessen-maschinenbau-de-agentic-access
  summary_line: 4 operations · 1 acting
api_count: 1
apis:
- baseURL: https://www.kessen-maschinenbau.de
  baseurl_source: declared
  description: The Anfrage API from Kessen Maschinenbau — 1 operation(s) for anfrage.
  name: Kessen Maschinenbau Anfrage API
  slug: kessen-maschinenbau-de-anfrage-api
- baseURL: https://www.kessen-maschinenbau.de
  baseurl_source: declared
  description: The Maschinen API from Kessen Maschinenbau — 1 operation(s) for maschinen.
  name: Kessen Maschinenbau Maschinen API
  slug: kessen-maschinenbau-de-maschinen-api
- baseURL: https://www.kessen-maschinenbau.de
  baseurl_source: declared
  description: The Profil API from Kessen Maschinenbau — 1 operation(s) for profil.
  name: Kessen Maschinenbau Profil API
  slug: kessen-maschinenbau-de-profil-api
- baseURL: https://www.kessen-maschinenbau.de
  baseurl_source: declared
  description: The Status API from Kessen Maschinenbau — 1 operation(s) for status.
  name: Kessen Maschinenbau Status API
  slug: kessen-maschinenbau-de-status-api
artifact_total: 7
common:
- group: agent
  href: https://artifacts.apis.io/kessen-maschinenbau-de/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/kessen-maschinenbau-de/agentic-access/kessen-maschinenbau-de-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/kessen-maschinenbau-de-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/kessen-maschinenbau-de/rules/kessen-maschinenbau-de-rules.yml
  title: ''
  type: Spectral
  url: rules/kessen-maschinenbau-de-rules.yml
- group: design
  href: https://artifacts.apis.io/kessen-maschinenbau-de/errors/kessen-maschinenbau-de-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/kessen-maschinenbau-de-problem-types.yml
- group: design
  href: https://artifacts.apis.io/kessen-maschinenbau-de/conformance/kessen-maschinenbau-de-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kessen-maschinenbau-de-conformance.yml
- group: agent
  href: https://artifacts.apis.io/kessen-maschinenbau-de/llms/kessen-maschinenbau-de-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kessen-maschinenbau-de-llms.txt
- group: agent
  href: https://artifacts.apis.io/kessen-maschinenbau-de/well-known/kessen-maschinenbau-de-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kessen-maschinenbau-de-well-known.yml
- group: other
  href: https://artifacts.apis.io/kessen-maschinenbau-de/hosts/kessen-maschinenbau-de-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kessen-maschinenbau-de-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.kessen-maschinenbau.de/de/datenschutzerklaerung.html
- group: auth
  href: https://artifacts.apis.io/kessen-maschinenbau-de/security/kessen-maschinenbau-de-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kessen-maschinenbau-de-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kessen-maschinenbau.de/
- group: docs
  title: ''
  type: Documentation
  url: https://www.kessen-maschinenbau.de/en/start.html
- group: docs
  title: ''
  type: APIReference
  url: https://www.kessen-maschinenbau.de/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://www.kessen-maschinenbau.de/en/start.html
- group: agent
  title: ''
  type: llms.txt
  url: https://www.kessen-maschinenbau.de/llms.txt
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://kessen-maschinenbau.de/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.kessen-maschinenbau.de/.well-known/agent-skills/index.json
created: '2026-11-13'
description: Kessen Maschinenbau specializes in designing and manufacturing custom machines and conveyor technology for the food industry. The company creates individual solutions for various applications and work areas, focusing on specialized equipment for food processing. It offers tailored engineering, production, and support for industrial machinery needs.
layout: provider
modified: '2026-11-13'
name: Kessen Maschinenbau
nav: Providers
network: true
overview: 'Kessen Maschinenbau publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Anfrage API, Maschinen API, Profil API, and 1 more. Tagged areas include Manufacturing, Food Industry, Machinery, Engineering, and Custom Solutions.


  The Kessen Maschinenbau catalog on APIs.io includes 1 Spectral governance ruleset.


  Kessen Maschinenbau''s developer surface includes documentation, API reference, getting-started guide, and 14 more developer resources.'
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: Kessen Maschinenbau API Rules
  rule_count: 37
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 1
  slug: kessen-maschinenbau-de-rules
score:
  band: thin
  composite: 30.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.68
      facet: regulatory
      mean: 15.1
      score: 10.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.31
  coverage:
    artifact_dirs: 17
    catalog_earned: 39.5
    catalog_earned_first_party: 0.0
    catalog_gap: 75.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 18.2
    contract_quality: 51.7
    developer_ergonomics: 34.2
    discoverability: 80.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/kessen-maschinenbau-de/kessen-maschinenbau-de-2026-12-08T222642.png
security:
- kind: domain-security
  name: Kessen Maschinenbau Domain Security
  slug: kessen-maschinenbau-de-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: kessen-maschinenbau-de
tags:
- Manufacturing
- Food Industry
- Machinery
- Engineering
- Custom Solutions
website: https://kessen-maschinenbau.de/
---
