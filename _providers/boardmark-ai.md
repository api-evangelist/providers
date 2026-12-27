---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    event_surface_described: verified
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: BoardMark provides a SaaS issue board platform with AI agents. Documentation is available at the public docs site.
  name: BoardMark API
  slug: boardmark-api
- description: 'BoardMark API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-02); not the provider''s own document.'
  name: BoardMark API
  slug: boardmark-ai-api
artifact_total: 9
asyncapis:
- description: ''
  name: Boardmark Ai Webhooks
  slug: boardmark-ai-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/boardmark-ai/plans/boardmark-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/boardmark-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/boardmark-ai/rules/boardmark-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/boardmark-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/boardmark-ai/json-ld/boardmark-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/boardmark-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/boardmark-ai/vocabulary/boardmark-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/boardmark-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/boardmark-ai/asyncapi/boardmark-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/boardmark-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/boardmark-ai/data-model/boardmark-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/boardmark-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/boardmark-ai/conformance/boardmark-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/boardmark-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/boardmark-ai/llms/boardmark-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/boardmark-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/boardmark-ai/well-known/boardmark-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/boardmark-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/boardmark-ai/hosts/boardmark-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/boardmark-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/boardmark-ai/vendors/boardmark-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/boardmark-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.boardmark.ai/legal/terms
- group: start
  title: ''
  type: SignUp
  url: https://www.boardmark.ai/signup
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.boardmark.ai/legal/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.boardmark.ai/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://www.boardmark.ai/docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.boardmark.ai/docs/releases
- group: start
  title: ''
  type: GettingStarted
  url: https://www.boardmark.ai/docs/getting-started
- group: auth
  href: https://artifacts.apis.io/boardmark-ai/security/boardmark-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/boardmark-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.boardmark.ai/
- group: commercial
  href: https://artifacts.apis.io/boardmark-ai/terms/boardmark-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/boardmark-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/boardmark-ai/privacy/boardmark-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/boardmark-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/boardmark-ai/eligibility/boardmark-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/boardmark-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/boardmark-ai/ai-preferences/boardmark-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/boardmark-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/boardmark-ai/data-license/boardmark-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/boardmark-ai-data-license.yml
coverage:
  checked: '2026-11-02'
  detail: Documentation is public but no machine‑readable OpenAPI, GraphQL, AsyncAPI, gRPC or WSDL contracts were found.
  evidence:
  - status: 200
    url: https://www.boardmark.ai/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-02'
description: BoardMark is a SaaS issue board platform offering Scrum, Kanban, and delivery pipeline boards enhanced with AI agents. Operated by I C Develop Company Limited in Thailand, it provides markdown‑based issue tracking, AI‑driven automation, integrations with GitHub, GitLab, and webhooks, and supports billing via card, PromptPay, or bank transfer. The service runs on AWS in the Thailand region.
image: https://www.boardmark.ai/og.png
json_schemas:
- name: PostBoardmarkRequest
  property_count: 6
  slug: boardmark-ai-post-boardmark-request
- name: PostBoardmarkResponse
  property_count: 1
  slug: boardmark-ai-post-boardmark-response
jsonld:
- class_count: 2
  name: Boardmark Ai Context
  property_count: 7
  slug: boardmark-ai-context
layout: provider
modified: '2026-11-02'
name: BoardMark
nav: Providers
network: true
overview: 'BoardMark is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Software-as-a-Service, Project Management, Artificial Intelligence, and Collaboration.


  The BoardMark catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  BoardMark''s developer surface includes signup flow, pricing, documentation, changelog, getting-started guide, and 20 more developer resources.'
plans:
- name: BoardMark Plans Pricing
  plan_count: 3
  slug: boardmark-ai-plans-pricing
random_paper: 34
rules:
- authorship: generated
  effective_rule_count: 71
  extends:
  - spectral:oas
  name: BoardMark API Rules
  rule_count: 30
  severity_counts:
    error: 28
    hint: 0
    info: 1
    warn: 1
  slug: boardmark-ai-rules
score:
  band: developing
  composite: 40.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 39.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.13
  coverage:
    artifact_dirs: 23
    catalog_earned: 63.8
    catalog_earned_first_party: 12.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 35.6
    contract_quality: 27.2
    developer_ergonomics: 20.9
    discoverability: 64.3
    operational_transparency: 21.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 40.1
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: BoardMark Domain Security
  slug: boardmark-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: boardmark-ai
tags:
- Company
- Software-as-a-Service
- Project Management
- Artificial Intelligence
- Collaboration
website: https://www.boardmark.ai/
---
