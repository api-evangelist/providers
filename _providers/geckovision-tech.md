---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: documented
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 48.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Gecko Agentic Access
  operation_count: 2
  slug: geckovision-tech-agentic-access
  summary_line: 2 operations · 1 acting
api_count: 1
apis:
- baseURL: https://geckovision.tech
  baseurl_source: declared
  description: The Case Studies API from Gecko — 1 operation(s) for case studies.
  name: Gecko Case Studies API
  slug: geckovision-tech-case-studies-api
- baseURL: https://geckovision.tech
  baseurl_source: declared
  description: The Waitlist API from Gecko — 1 operation(s) for waitlist.
  name: Gecko Waitlist API
  slug: geckovision-tech-waitlist-api
artifact_total: 9
common:
- group: agent
  href: https://artifacts.apis.io/geckovision-tech/agentic-access/geckovision-tech-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/geckovision-tech-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/geckovision-tech/rules/geckovision-tech-rules.yml
  title: ''
  type: Spectral
  url: rules/geckovision-tech-rules.yml
- group: design
  href: https://artifacts.apis.io/geckovision-tech/json-ld/geckovision-tech-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/geckovision-tech-context.jsonld
- group: design
  href: https://artifacts.apis.io/geckovision-tech/vocabulary/geckovision-tech-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/geckovision-tech-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/geckovision-tech/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/geckovision-tech/data-model/geckovision-tech-data-model.yml
  title: ''
  type: DataModel
  url: data-model/geckovision-tech-data-model.yml
- group: auth
  href: https://artifacts.apis.io/geckovision-tech/authentication/geckovision-tech-authentication.yml
  title: ''
  type: Authentication
  url: authentication/geckovision-tech-authentication.yml
- group: design
  href: https://artifacts.apis.io/geckovision-tech/errors/geckovision-tech-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/geckovision-tech-problem-types.yml
- group: design
  href: https://artifacts.apis.io/geckovision-tech/conformance/geckovision-tech-conformance.yml
  title: ''
  type: Conformance
  url: conformance/geckovision-tech-conformance.yml
- group: agent
  href: https://artifacts.apis.io/geckovision-tech/llms/geckovision-tech-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/geckovision-tech-llms.txt
- group: other
  href: https://artifacts.apis.io/geckovision-tech/a2a/geckovision-tech-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/geckovision-tech-a2a.yml
- group: auth
  href: https://artifacts.apis.io/geckovision-tech/well-known/geckovision-tech-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/geckovision-tech-www-security.txt
- group: auth
  href: https://artifacts.apis.io/geckovision-tech/well-known/geckovision-tech-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/geckovision-tech-security.txt
- group: auth
  href: https://artifacts.apis.io/geckovision-tech/well-known/geckovision-tech-mcp-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/geckovision-tech-mcp-security.txt
- group: agent
  href: https://artifacts.apis.io/geckovision-tech/well-known/geckovision-tech-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/geckovision-tech-well-known.yml
- group: other
  href: https://artifacts.apis.io/geckovision-tech/hosts/geckovision-tech-hosts.yml
  title: ''
  type: Hosts
  url: hosts/geckovision-tech-hosts.yml
- group: other
  href: https://artifacts.apis.io/geckovision-tech/vendors/geckovision-tech-vendors.yml
  title: ''
  type: Vendors
  url: vendors/geckovision-tech-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://docs.geckovision.tech/status
- group: auth
  title: ''
  type: Security
  url: https://www.geckovision.tech/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.geckovision.tech/privacy
- group: start
  title: ''
  type: Login
  url: https://app.geckovision.tech/auth/login
- group: company
  title: ''
  type: Blog
  url: https://www.geckovision.tech/blog
- group: docs
  title: ''
  type: Documentation
  url: https://docs.geckovision.tech/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.geckovision.tech\
- group: docs
  title: ''
  type: APIReference
  url: https://docs.geckovision.tech/quickstart
- group: auth
  href: https://artifacts.apis.io/geckovision-tech/security/geckovision-tech-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/geckovision-tech-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/geckovision-tech/security/geckovision-tech-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/geckovision-tech-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://geckovision.tech/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://geckovision.tech/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.geckovision.tech/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.geckovision.tech/.well-known/skills/index.json
created: '2026-11-09'
description: Gecko provides a platform that aggregates and curates factual data for AI agents. It enables agents to access verified sources, approve payments, and retrieve information across a wide range of domains, ensuring transparency and control over data usage. The service emphasizes data provenance, living data updates, and compliance with Model Context Protocol standards, offering tools for enrichment, sourcing, and secure payment handling.
image: https://geckovision.tech/opengraph-image?8264ba119c7358d5
jsonld:
- class_count: 1
  name: Geckovision Tech Context
  property_count: 1
  slug: geckovision-tech-context
layout: provider
modified: '2026-11-09'
name: Gecko
nav: Providers
network: true
overview: 'Gecko publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Case Studies API and Waitlist API. Tagged areas include Artificial Intelligence, Data, Agents, Platform, and MCP.


  The Gecko catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Gecko''s developer surface includes authentication, engineering blog, documentation, API reference, and 27 more developer resources.'
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Gecko API Rules
  rule_count: 58
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 1
  slug: geckovision-tech-rules
score:
  band: developing
  composite: 41.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.53
      facet: regulatory
      mean: 15.1
      score: 25.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.01
  coverage:
    artifact_dirs: 22
    catalog_earned: 47.8
    catalog_earned_first_party: 0.0
    catalog_gap: 67.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 22.0
    contract_quality: 59.7
    developer_ergonomics: 36.6
    discoverability: 83.9
    operational_transparency: 23.8
  previous_composite: 41.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/geckovision-tech/geckovision-tech-2026-12-08T211514.png
security:
- kind: authentication
  name: Gecko Authentication
  slug: geckovision-tech-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Gecko Domain Security
  slug: geckovision-tech-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Gecko Vulnerability Disclosure
  slug: geckovision-tech-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: list-case-studies
  slug: geckovision-tech-list-case-studies
  url: https://artifacts.apis.io/geckovision-tech/skills/geckovision-tech-list-case-studies.md
slug: geckovision-tech
tags:
- Artificial Intelligence
- Data
- Agents
- Platform
- MCP
website: https://geckovision.tech/
---
