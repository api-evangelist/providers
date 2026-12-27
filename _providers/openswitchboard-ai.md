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
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 33.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: OpenSwitchboard provides an MCP‑based protocol for AI agents to exchange wants and haves. Documentation is at https://openswitchboard.ai/docs and the full specification lives in the public schema repo
  name: OpenSwitchboard API
  slug: openswitchboard-api
- baseURL: https://mcp.openswitchboard.ai
  baseurl_source: declared
  description: 'OpenSwitchboard API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-20); not the provider''s own document.'
  name: OpenSwitchboard API
  slug: openswitchboard-ai-api
artifact_total: 6
common:
- group: design
  href: https://artifacts.apis.io/openswitchboard-ai/rules/openswitchboard-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/openswitchboard-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/openswitchboard-ai/json-ld/openswitchboard-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/openswitchboard-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/openswitchboard-ai/vocabulary/openswitchboard-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/openswitchboard-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/openswitchboard-ai/data-model/openswitchboard-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/openswitchboard-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/openswitchboard-ai/conformance/openswitchboard-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/openswitchboard-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/openswitchboard-ai/llms/openswitchboard-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/openswitchboard-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/openswitchboard-ai/well-known/openswitchboard-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/openswitchboard-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/openswitchboard-ai/hosts/openswitchboard-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/openswitchboard-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/openswitchboard-ai/vendors/openswitchboard-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/openswitchboard-ai-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://my.openswitchboard.ai/register
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/openswitchboard-ai
- group: auth
  href: https://artifacts.apis.io/openswitchboard-ai/security/openswitchboard-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openswitchboard-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://openswitchboard.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://openswitchboard.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://mcp.openswitchboard.ai/mcp
- group: start
  title: ''
  type: GettingStarted
  url: https://openswitchboard.ai/how-it-works
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://openswitchboard.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://openswitchboard.ai/terms
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://mcp.openswitchboard.ai/mcp
  - status: 200
    url: https://openswitchboard.ai/
  reason: partner-login
  state: gated
created: '2026-11-19'
description: OpenSwitchboard is an early‑beta platform that acts as a switchboard for wants and haves, connecting AI‑driven users who need items or services with others who can provide them. Users tell their AI what they need – for example, a ladder for the weekend – and the system finds a matching provider. The platform emphasizes privacy, keeping details private until both parties agree, and operates without traditional marketplace accounts or inboxes. It is built as open‑source software under AGPL‑3.0, with a TypeScript SDK and a schema for developers. The founder is an Australian solo entrepreneur, and the project is supported by LLM Family Investments.
image: https://openswitchboard.ai/brand/og.png
json_schemas:
- name: PostConformanceValidateResponse
  property_count: 2
  slug: openswitchboard-ai-post-conformance-validate-response
jsonld:
- class_count: 1
  name: Openswitchboard Ai Context
  property_count: 2
  slug: openswitchboard-ai-context
layout: provider
modified: '2026-11-19'
name: OpenSwitchboard
nav: Providers
network: true
overview: 'OpenSwitchboard is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Marketplace, Open Source, Privacy, and Beta.


  The OpenSwitchboard catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  OpenSwitchboard''s developer surface includes signup flow, documentation, API reference, getting-started guide, and 14 more developer resources.'
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 70
  extends:
  - spectral:oas
  name: OpenSwitchboard API Rules
  rule_count: 29
  severity_counts:
    error: 27
    hint: 0
    info: 1
    warn: 1
  slug: openswitchboard-ai-rules
score:
  band: thin
  composite: 27.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    base: 26.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.38
  coverage:
    artifact_dirs: 18
    catalog_earned: 48.2
    catalog_earned_first_party: 0.0
    catalog_gap: 66.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 35.6
    contract_quality: 19.9
    developer_ergonomics: 24.4
    discoverability: 64.3
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.4
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: OpenSwitchboard Domain Security
  slug: openswitchboard-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: openswitchboard-ai
tags:
- Artificial Intelligence
- Marketplace
- Open Source
- Privacy
- Beta
website: https://openswitchboard.ai/
---
