---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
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
  score: 32.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for Flowstep AI design platform, documented at the Flowstep docs site.
  name: Flowstep API
  slug: flowstep-api
- baseURL: https://api.flowstep.ai
  baseurl_source: declared
  description: 'Flowstep API as documented publicly: 2 operations. Contract generated from the documentation by API Evangelist (2026-11-08); not the provider''s own document.'
  name: Flowstep API
  slug: flowstep-ai-api
artifact_total: 10
common:
- group: other
  href: https://artifacts.apis.io/flowstep-ai/vendors/flowstep-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/flowstep-ai-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/flowstep-ai/plans/flowstep-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/flowstep-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/flowstep-ai/rules/flowstep-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/flowstep-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/flowstep-ai/json-ld/flowstep-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/flowstep-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/flowstep-ai/vocabulary/flowstep-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/flowstep-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/flowstep-ai/data-model/flowstep-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/flowstep-ai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/flowstep-ai/changelog/flowstep-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/flowstep-ai-changelog.yml
- group: auth
  href: https://artifacts.apis.io/flowstep-ai/security/flowstep-ai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/flowstep-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/flowstep-ai/authentication/flowstep-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/flowstep-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/flowstep-ai/conformance/flowstep-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/flowstep-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/flowstep-ai/llms/flowstep-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/flowstep-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/flowstep-ai/a2a/flowstep-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/flowstep-ai-a2a.yml
- group: auth
  href: https://artifacts.apis.io/flowstep-ai/well-known/flowstep-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/flowstep-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/flowstep-ai/well-known/flowstep-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/flowstep-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/flowstep-ai/hosts/flowstep-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/flowstep-ai-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://flowstep.ai/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://flowstep.ai/privacy-policy
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.flowstep.ai/changelog
- group: company
  title: ''
  type: Blog
  url: https://flowstep.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://flowstep.ai/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.flowstep.ai/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://docs.flowstep.ai/
- group: auth
  href: https://artifacts.apis.io/flowstep-ai/security/flowstep-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/flowstep-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/flowstep-ai/security/flowstep-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flowstep-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://flowstep.ai/
coverage:
  checked: '2026-11-08'
  detail: Docs are rendered via Mintlify, no machine‑readable OpenAPI spec discovered.
  evidence:
  - status: 404
    url: https://docs.flowstep.ai/api-docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-08'
description: Flowstep is an AI design tool that generates multi-screen UI from natural language prompts. It enables users to edit designs via chat or manually, copy outputs to Figma, export code, or integrate with IDEs through its MCP. The platform aims to democratize design for product teams, offering a free tier and paid plans, with a focus on data privacy and security.
image: https://flowstep.ai/og-image.png
json_schemas:
- name: PostMcpRequest
  property_count: 3
  slug: flowstep-ai-post-mcp-request
- name: PutResponse
  property_count: 5
  slug: flowstep-ai-put-response
jsonld:
- class_count: 2
  name: Flowstep Ai Context
  property_count: 7
  slug: flowstep-ai-context
layout: provider
modified: '2026-11-08'
name: Flowstep
nav: Providers
network: true
overview: 'Flowstep is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Design, UI, Collaboration, and Software-as-a-Service.


  The Flowstep catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Flowstep''s developer surface includes changelog, authentication, engineering blog, pricing, getting-started guide, documentation, and 19 more developer resources.'
plans:
- name: Flowstep Plans Pricing
  plan_count: 2
  slug: flowstep-ai-plans-pricing
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: Flowstep API Rules
  rule_count: 36
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 1
  slug: flowstep-ai-rules
score:
  band: thin
  composite: 36.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.06
      facet: regulatory
      mean: 15.1
      score: 28.8
      weight: 0.15
    base: 34.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.76
  coverage:
    artifact_dirs: 23
    catalog_earned: 59.8
    catalog_earned_first_party: 8.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 23.9
    developer_ergonomics: 34.9
    discoverability: 75.0
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.8
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/flowstep-ai/flowstep-ai-2026-12-08T210305.png
security:
- kind: authentication
  name: Flowstep Authentication
  slug: flowstep-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Flowstep Domain Security
  slug: flowstep-ai-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Flowstep Vulnerability Disclosure
  slug: flowstep-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: flowstep-ai
tags:
- Artificial Intelligence
- Design
- UI
- Collaboration
- Software-as-a-Service
website: https://flowstep.ai/
---
