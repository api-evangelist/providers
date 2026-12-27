---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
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
    operation_distinctiveness: distinct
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
  score: 40.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 1
  name: Jaxon Agentic Access
  operation_count: 26
  slug: jaxon-ai-agentic-access
  summary_line: 26 operations · 14 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://agents.jaxon.ai
  baseurl_source: declared
  description: The check API from Jaxon — 1 operation(s) for check.
  name: Jaxon Check API
  slug: jaxon-ai-check-api
- baseURL: https://agents.jaxon.ai
  baseurl_source: declared
  description: The extraction API from Jaxon — 2 operation(s) for extraction.
  name: Jaxon Extraction API
  slug: jaxon-ai-extraction-api
- baseURL: https://agents.jaxon.ai
  baseurl_source: declared
  description: The operations API from Jaxon — 7 operation(s) for operations.
  name: Jaxon Operations API
  slug: jaxon-ai-operations-api
- baseURL: https://agents.jaxon.ai
  baseurl_source: declared
  description: The ruleset API from Jaxon — 4 operation(s) for ruleset.
  name: Jaxon Ruleset API
  slug: jaxon-ai-ruleset-api
- baseURL: https://agents.jaxon.ai
  baseurl_source: declared
  description: The teams API from Jaxon — 8 operation(s) for teams.
  name: Jaxon Teams API
  slug: jaxon-ai-teams-api
- baseURL: https://agents.jaxon.ai
  baseurl_source: declared
  description: The units API from Jaxon — 3 operation(s) for units.
  name: Jaxon Units API
  slug: jaxon-ai-units-api
artifact_total: 17
common:
- group: agent
  href: https://artifacts.apis.io/jaxon-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/jaxon-ai/agentic-access/jaxon-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/jaxon-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/jaxon-ai/rules/jaxon-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/jaxon-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/jaxon-ai/json-ld/jaxon-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/jaxon-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/jaxon-ai/vocabulary/jaxon-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/jaxon-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/jaxon-ai/data-model/jaxon-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/jaxon-ai-data-model.yml
- group: auth
  href: https://artifacts.apis.io/jaxon-ai/authentication/jaxon-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/jaxon-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/jaxon-ai/errors/jaxon-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/jaxon-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/jaxon-ai/conformance/jaxon-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/jaxon-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/jaxon-ai/llms/jaxon-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jaxon-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/jaxon-ai/well-known/jaxon-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/jaxon-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/jaxon-ai/hosts/jaxon-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/jaxon-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/jaxon-ai/vendors/jaxon-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/jaxon-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://jaxon.ai/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://jaxon.ai/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://jaxon.ai/news/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.jaxon.ai/release-notes/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.agents.jaxon.ai/quickstart/claude-ai.html
- group: docs
  title: ''
  type: APIReference
  url: https://jaxon.ai/developers/
- group: auth
  href: https://artifacts.apis.io/jaxon-ai/security/jaxon-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jaxon-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://jaxon.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.jaxon.ai/
- group: company
  title: ''
  type: Blog
  url: https://jaxon.ai/blog/
- group: company
  title: ''
  type: AboutUs
  url: https://jaxon.ai/about-us/
created: '2026-11-12'
description: Jaxon builds verifiable AI solutions that enforce enterprise rules on LLM outputs. Founded by former DoD engineers, it offers the DSAIL neurosymbolic engine, DEEM model validation, and custom agents. Products serve defense, finance, insurance, life‑sciences, and legal sectors, providing audit‑ready verdicts and compliance guarantees.
image: https://jaxon.ai/wp-content/uploads/2026/10/Jaxon_SEAD4_Demo_Thumbnail-1-scaled.png
json_schemas:
- name: AddConverterRequest
  property_count: 5
  slug: jaxon-ai-add-converter-request
- name: ApprovalRequest
  property_count: 5
  slug: jaxon-ai-approval-request
- name: CheckRequest
  property_count: 4
  slug: jaxon-ai-check-request
- name: CompileRequest
  property_count: 4
  slug: jaxon-ai-compile-request
- name: CopyRulesetRequest
  property_count: 3
  slug: jaxon-ai-copy-ruleset-request
- name: SaveRulesetRequest
  property_count: 4
  slug: jaxon-ai-save-ruleset-request
jsonld:
- class_count: 13
  name: Jaxon Ai Context
  property_count: 20
  slug: jaxon-ai-context
layout: provider
modified: '2026-11-12'
name: Jaxon
nav: Providers
network: true
overview: 'Jaxon publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Check API, Extraction API, Operations API, and 3 more. Tagged areas include Artificial Intelligence, Compliance, Defense, Finance, and Insurance.


  The Jaxon catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Jaxon''s developer surface includes authentication, changelog, getting-started guide, API reference, documentation, engineering blog, and 18 more developer resources.'
random_paper: 31
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: Jaxon API Rules
  rule_count: 37
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 2
  slug: jaxon-ai-rules
score:
  band: thin
  composite: 38.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 16.6
      score: 15.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.72
  coverage:
    artifact_dirs: 23
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 58.1
    developer_ergonomics: 48.1
    discoverability: 75.0
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 38.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 15.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/jaxon-ai/jaxon-ai-2026-12-08T221641.png
security:
- kind: authentication
  name: Jaxon Authentication
  slug: jaxon-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Jaxon Domain Security
  slug: jaxon-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: jaxon-ai
tags:
- Artificial Intelligence
- Compliance
- Defense
- Finance
- Insurance
website: https://jaxon.ai/
---
