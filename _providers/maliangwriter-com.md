---
access_model:
  confidence: low
  label: Freemium (free trial)
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: true
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Maliang Writer De-AI API Agentic Access
  operation_count: 2
  slug: maliangwriter-com-agentic-access
  summary_line: 2 operations
api_count: 1
apis:
- description: Programmatic Chinese prose de‑AI rewrite service exposing an OpenAPI 3.0 API.
  name: Maliang Writer De-AI API
  slug: maliang-writer-de-ai-api
- baseURL: https://maliangwriter.com/api/v1/external/v1
  baseurl_source: declared
  description: The Account API from Maliang Writer De-AI API, for account.
  name: Maliang Writer De-AI API Account API
  slug: maliangwriter-com-account-api
- baseURL: https://maliangwriter.com/api/v1/external/v1
  baseurl_source: declared
  description: The De-AI API from Maliang Writer De-AI API, for de-ai.
  name: Maliang Writer De-AI API De AI API
  slug: maliangwriter-com-de-ai-api
artifact_total: 8
common:
- group: design
  href: https://artifacts.apis.io/maliangwriter-com/data-model/maliangwriter-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/maliangwriter-com-data-model.yml
- group: agent
  href: https://artifacts.apis.io/maliangwriter-com/agentic-access/maliangwriter-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/maliangwriter-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/maliangwriter-com/plans/maliangwriter-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/maliangwriter-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/maliangwriter-com/rules/maliangwriter-com-rules.yml
  title: ''
  type: Spectral
  url: rules/maliangwriter-com-rules.yml
- group: design
  href: https://artifacts.apis.io/maliangwriter-com/vocabulary/maliangwriter-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/maliangwriter-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/maliangwriter-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/maliangwriter-com/errors/maliangwriter-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/maliangwriter-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/maliangwriter-com/conformance/maliangwriter-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/maliangwriter-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/maliangwriter-com/llms/maliangwriter-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/maliangwriter-com-llms.txt
- group: other
  href: https://artifacts.apis.io/maliangwriter-com/hosts/maliangwriter-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/maliangwriter-com-hosts.yml
- group: start
  title: ''
  type: Login
  url: https://maliangwriter.com/login
- group: start
  title: ''
  type: GettingStarted
  url: https://maliangwriter.com/docs/getting-started/
- group: auth
  href: https://artifacts.apis.io/maliangwriter-com/security/maliangwriter-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/maliangwriter-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://maliangwriter.com/en/
- group: docs
  title: ''
  type: Documentation
  url: https://maliangwriter.com/en/developers/de-ai/
- group: company
  title: ''
  type: Blog
  url: https://maliangwriter.com/en/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://maliangwriter.com/subscription?source=nav_bar
- group: commercial
  title: ''
  type: TermsOfService
  url: https://maliangwriter.com/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://maliangwriter.com/en/privacy
- group: operate
  title: ''
  type: Support
  url: https://maliangwriter.com/en/contact
created: '2026-12-19'
description: Maliang Writer provides a Chinese prose de‑AI rewrite service, exposing an OpenAPI 3.0 API that lets developers programmatically submit text and receive AI‑enhanced, de‑AI‑processed output. The platform targets long‑form fiction authors, offering tools for story import, character building, outline generation, and multi‑agent assistance. Documentation, pricing, and a free‑credit signup are publicly available, and the service runs on Gemini 4 and Claude models without requiring separate API keys.
image: https://maliangwriter.com/og-image.png
layout: provider
modified: '2026-12-19'
name: Maliang Writer De-AI API
nav: Providers
network: true
overview: 'Maliang Writer De-AI API publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Account API, De AI API, and 1 more. Tagged areas include Artificial Intelligence, Writing, De-AI, Long-form, and Fiction.


  The Maliang Writer De-AI API catalog on APIs.io includes 1 Spectral governance ruleset.


  Maliang Writer De-AI API''s developer surface includes getting-started guide, documentation, engineering blog, pricing, support, and 15 more developer resources.'
plans:
- name: Maliang Writer De-AI API Plans Pricing
  plan_count: 14
  slug: maliangwriter-com-plans-pricing
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Maliang Writer De-AI API API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: maliangwriter-com-rules
score:
  band: developing
  composite: 40.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.15
  coverage:
    artifact_dirs: 18
    catalog_earned: 54.8
    catalog_earned_first_party: 12.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 45.0
    developer_ergonomics: 29.7
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Maliang Writer De-AI API Domain Security
  slug: maliangwriter-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: deai
  slug: maliangwriter-com-deai
  url: https://artifacts.apis.io/maliangwriter-com/skills/maliangwriter-com-deai.md
slug: maliangwriter-com
tags:
- Artificial Intelligence
- Writing
- De-AI
- Long-form
- Fiction
website: https://maliangwriter.com/en/
---
