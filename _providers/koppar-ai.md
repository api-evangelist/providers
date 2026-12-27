---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
  score: 20.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for Koppar AI platform, documented at the developer docs. No machine‑readable contract was found; the docs are served as Markdown via a JavaScript‑rendered site.
  name: Koppar AI REST API
  slug: rest
- baseURL: https://app.koppar.ai
  baseurl_source: declared
  description: 'Koppar AI API as documented publicly: 6 operations. Contract generated from the documentation by API Evangelist (2026-11-14); not the provider''s own document.'
  name: Koppar AI API
  slug: koppar-ai-api
artifact_total: 11
common:
- group: commercial
  href: https://artifacts.apis.io/koppar-ai/plans/koppar-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/koppar-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/koppar-ai/rules/koppar-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/koppar-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/koppar-ai/json-ld/koppar-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/koppar-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/koppar-ai/vocabulary/koppar-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/koppar-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/koppar-ai/data-model/koppar-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/koppar-ai-data-model.yml
- group: build
  href: https://artifacts.apis.io/koppar-ai/cli/koppar-ai-cli.yml
  title: ''
  type: CLI
  url: cli/koppar-ai-cli.yml
- group: auth
  href: https://artifacts.apis.io/koppar-ai/security/koppar-ai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/koppar-ai-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/koppar-ai/conformance/koppar-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/koppar-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/koppar-ai/llms/koppar-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/koppar-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/koppar-ai/a2a/koppar-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/koppar-ai-a2a.yml
- group: auth
  href: https://artifacts.apis.io/koppar-ai/well-known/koppar-ai-tools-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/koppar-ai-tools-security.txt
- group: auth
  href: https://artifacts.apis.io/koppar-ai/well-known/koppar-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/koppar-ai-security.txt
- group: auth
  href: https://artifacts.apis.io/koppar-ai/well-known/koppar-ai-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/koppar-ai-app-security.txt
- group: agent
  href: https://artifacts.apis.io/koppar-ai/well-known/koppar-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/koppar-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/koppar-ai/hosts/koppar-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/koppar-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/koppar-ai/vendors/koppar-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/koppar-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/koppar-ai/security/koppar-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/koppar-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/koppar-ai/security/koppar-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/koppar-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://koppar.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.koppar.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.koppar.ai/agents/rest.md
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.koppar.ai/quickstart.md
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.koppar.ai/plans.md
- group: company
  title: ''
  type: Blog
  url: https://koppar.ai/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://koppar.ai/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://koppar.ai/privacy/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.koppar.ai/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.koppar.ai/.well-known/skills/index.json
coverage:
  checked: '2026-11-14'
  detail: Documentation is served as JavaScript‑rendered Markdown, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://docs.koppar.ai/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-13'
description: Koppar AI provides an AI‑powered PCB design platform that transforms plain‑English circuit descriptions into complete KiCad schematics, routed PCBs, and a priced bill of materials ready for manufacturing. Users can generate designs for free initially, with paid plans for higher‑volume or team usage. The service includes a web studio, REST and CLI APIs, and integrates with popular tools like KiCad. Koppar AI aims to accelerate hardware development by automating schematic capture, placement, routing, and BOM generation.
image: https://koppar.ai/og.png
json_schemas:
- name: GetApiAgentToolsCreateDesignResponse
  property_count: 1
  slug: koppar-ai-get-api-agent-tools-create-design-response
- name: GetApiAgentToolsResponse
  property_count: 1
  slug: koppar-ai-get-api-agent-tools-response
- name: PostApiAgentToolsCreateDesignRequest
  property_count: 2
  slug: koppar-ai-post-api-agent-tools-create-design-request
- name: PostApiToolsAltiumBomRequest
  property_count: 1
  slug: koppar-ai-post-api-tools-altium-bom-request
jsonld:
- class_count: 4
  name: Koppar Ai Context
  property_count: 5
  slug: koppar-ai-context
layout: provider
modified: '2026-11-13'
name: Koppar AI
nav: Providers
network: true
overview: 'Koppar AI is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, PCB, Design, and Automation.


  The Koppar AI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Koppar AI''s developer surface includes CLI, documentation, API reference, getting-started guide, pricing, engineering blog, and 22 more developer resources.'
plans:
- name: Koppar AI Plans Pricing
  plan_count: 4
  slug: koppar-ai-plans-pricing
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Koppar AI API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: koppar-ai-rules
score:
  band: thin
  composite: 38.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.28
      facet: regulatory
      mean: 15.1
      score: 23.6
      weight: 0.15
    base: 36.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.0
  coverage:
    artifact_dirs: 23
    catalog_earned: 63.8
    catalog_earned_first_party: 12.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 23.9
    developer_ergonomics: 45.8
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 38.0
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
    score: 23.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/koppar-ai/koppar-ai-2026-12-08T223541.png
security:
- kind: domain-security
  name: Koppar AI Domain Security
  slug: koppar-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Koppar AI Vulnerability Disclosure
  slug: koppar-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: koppar-ai
tags:
- Company
- Artificial Intelligence
- PCB
- Design
- Automation
website: https://koppar.ai/
---
