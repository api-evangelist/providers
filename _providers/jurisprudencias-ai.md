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
  band: agent-native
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
    error_semantics: verified
    event_surface_described: false
    idempotency: na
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
    pagination_ratio: partial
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
  score: 47.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Jurisprudências.ai Agentic Access
  operation_count: 3
  slug: jurisprudencias-ai-agentic-access
  summary_line: 3 operations
api_count: 1
apis:
- baseURL: https://jurisprudencias.ai
  baseurl_source: declared
  description: The Courts API from Jurisprudências.ai — 3 operation(s) for courts.
  name: Jurisprudências.ai Courts API
  slug: jurisprudencias-ai-courts-api
artifact_total: 8
common:
- group: other
  href: https://artifacts.apis.io/jurisprudencias-ai/capabilities/jurisprudencias-ai-capability-edges.yml
  title: Jurisprudências.ai Business Capability Map
  type: CapabilityMap
  url: capabilities/jurisprudencias-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/jurisprudencias-ai/agentic-access/jurisprudencias-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/jurisprudencias-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/jurisprudencias-ai/rules/jurisprudencias-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/jurisprudencias-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/jurisprudencias-ai/json-ld/jurisprudencias-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/jurisprudencias-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/jurisprudencias-ai/vocabulary/jurisprudencias-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/jurisprudencias-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/jurisprudencias-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/jurisprudencias-ai/data-model/jurisprudencias-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/jurisprudencias-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/jurisprudencias-ai/errors/jurisprudencias-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/jurisprudencias-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/jurisprudencias-ai/conformance/jurisprudencias-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/jurisprudencias-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/jurisprudencias-ai/llms/jurisprudencias-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jurisprudencias-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/jurisprudencias-ai/well-known/jurisprudencias-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/jurisprudencias-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/jurisprudencias-ai/hosts/jurisprudencias-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/jurisprudencias-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/jurisprudencias-ai/vendors/jurisprudencias-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/jurisprudencias-ai-vendors.yml
- group: docs
  title: ''
  type: APIReference
  url: https://jurisprudencias.ai/llms.txt
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/jurisprudencias
- group: auth
  href: https://artifacts.apis.io/jurisprudencias-ai/authentication/jurisprudencias-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/jurisprudencias-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/jurisprudencias-ai/security/jurisprudencias-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jurisprudencias-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://jurisprudencias.ai/
- group: company
  title: ''
  type: Blog
  url: https://jurisprudencias.ai/blog
- group: docs
  title: ''
  type: Documentation
  url: https://jurisprudencias.ai/docs/mcp
- group: start
  title: ''
  type: Login
  url: https://jurisprudencias.ai/sign-in
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://jurisprudencias.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://jurisprudencias.ai/terms
created: '2026-11-13'
description: Jurisprudências.ai provides reliable Brazilian jurisprudence data via an API, aggregating official court sources such as STJ, STF, TJSP and others. Users can query case law in seconds, with up-to-date information, supporting legal research, compliance, and AI applications. The service emphasizes accuracy, official sourcing, and fast response times, catering to developers, law firms, and public institutions.
image: https://jurisprudencias.ai/android-chrome-512x512.png
json_schemas:
- name: DecisionFull
  property_count: 9
  slug: jurisprudencias-ai-decision-full
- name: DecisionSummary
  property_count: 8
  slug: jurisprudencias-ai-decision-summary
jsonld:
- class_count: 3
  name: Jurisprudencias Ai Context
  property_count: 11
  slug: jurisprudencias-ai-context
layout: provider
modified: '2026-11-13'
name: Jurisprudências.ai
nav: Providers
network: true
overview: 'Jurisprudências.ai publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Courts API. Tagged areas include Company.


  The Jurisprudências.ai catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Jurisprudências.ai''s developer surface includes API reference, authentication, engineering blog, documentation, and 19 more developer resources.'
random_paper: 34
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Jurisprudências.ai API Rules
  rule_count: 48
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 1
  slug: jurisprudencias-ai-rules
score:
  band: developing
  composite: 41.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 40.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.05
  coverage:
    artifact_dirs: 23
    catalog_earned: 54.8
    catalog_earned_first_party: 0.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 70.6
    developer_ergonomics: 36.5
    discoverability: 64.3
    operational_transparency: 4.8
  previous_composite: 41.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/jurisprudencias-ai/jurisprudencias-ai-2026-12-08T222144.png
security:
- kind: authentication
  name: Jurisprudências.ai Authentication
  slug: jurisprudencias-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Jurisprudências.ai Domain Security
  slug: jurisprudencias-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: jurisprudencias-ai
tags:
- Company
website: https://jurisprudencias.ai/
---
