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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Unlikely AI Agentic Access
  operation_count: 1
  slug: unlikely-ai-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 1
apis:
- baseURL: https://api.platform.unlikely.ai/v1
  baseurl_source: declared
  description: The capabilities API from Unlikely AI, for capabilities.
  name: Unlikely AI Capabilities API
  slug: unlikely-ai-capabilities-api
artifact_total: 8
common:
- group: agent
  href: https://artifacts.apis.io/unlikely-ai/agentic-access/unlikely-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/unlikely-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/unlikely-ai/rules/unlikely-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/unlikely-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/unlikely-ai/json-ld/unlikely-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/unlikely-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/unlikely-ai/vocabulary/unlikely-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/unlikely-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/unlikely-ai/data-model/unlikely-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/unlikely-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/unlikely-ai/errors/unlikely-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/unlikely-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/unlikely-ai/conformance/unlikely-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/unlikely-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/unlikely-ai/llms/unlikely-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/unlikely-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/unlikely-ai/hosts/unlikely-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/unlikely-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/unlikely-ai/vendors/unlikely-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/unlikely-ai-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.platform.unlikely.ai/
- group: auth
  href: https://artifacts.apis.io/unlikely-ai/authentication/unlikely-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/unlikely-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/unlikely-ai/security/unlikely-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/unlikely-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://unlikely.ai
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://unlikely.ai/privacy-policy
- group: other
  title: ''
  type: Leadership
  url: https://unlikely.ai/leadership
- group: company
  title: ''
  type: Newsroom
  url: https://unlikely.ai/newsroom
- group: other
  title: ''
  type: Image
  url: https://framerusercontent.com/images/9UGkzEA7GRIFVbBkqoeMhaHwQmo.png
- group: company
  title: ''
  type: Website
  url: https://unlikely.ai
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://unlikely.ai/privacy-policy
created: '2026-12-24'
description: UnlikelyAI provides an explainable AI decision layer for critical deterministic decisions. It transforms written policies into logic, delivering consistent, transparent outcomes for enterprise applications. The platform emphasizes accountability, data privacy, and integrates with existing workflows to ensure trustworthy AI-driven decisions across industries.
image: https://framerusercontent.com/images/9UGkzEA7GRIFVbBkqoeMhaHwQmo.png
json_schemas:
- name: EvaluateCapabilityRequest
  property_count: 1
  slug: unlikely-ai-evaluate-capability-request
- name: EvaluatedCapabilityResponse
  property_count: 7
  slug: unlikely-ai-evaluated-capability-response
jsonld:
- class_count: 13
  name: Unlikely Ai Context
  property_count: 27
  slug: unlikely-ai-context
layout: provider
modified: '2026-12-24'
name: Unlikely AI
nav: Providers
network: true
overview: 'Unlikely AI publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Capabilities API. Tagged areas include Company, Artificial Intelligence, Explainable AI, Decision Layer, and Enterprise.


  The Unlikely AI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Unlikely AI''s developer surface includes documentation, authentication, and 18 more developer resources.'
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Unlikely AI API Rules
  rule_count: 50
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 1
  slug: unlikely-ai-rules
score:
  band: thin
  composite: 34.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.14
      facet: regulatory
      mean: 15.1
      score: 16.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.33
  coverage:
    artifact_dirs: 19
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 74.8
    developer_ergonomics: 20.9
    discoverability: 76.8
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Unlikely AI Authentication
  slug: unlikely-ai-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Unlikely AI Domain Security
  slug: unlikely-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: unlikely-ai
tags:
- Company
- Artificial Intelligence
- Explainable AI
- Decision Layer
- Enterprise
website: https://unlikely.ai
---
