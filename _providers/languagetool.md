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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: LanguageTool Agentic Access
  operation_count: 5
  slug: languagetool-agentic-access
  summary_line: 5 operations · 3 acting
api_count: 1
apis:
- baseURL: https://api.languagetool.org/v2
  baseurl_source: declared
  description: The Check API from LanguageTool — 1 operation(s) for check.
  name: LanguageTool Check API
  slug: languagetool-check-api
- baseURL: https://api.languagetool.org/v2
  baseurl_source: declared
  conformant_ops: 1
  description: The Languages API from LanguageTool — 1 operation(s) for languages.
  name: LanguageTool Languages API
  slug: languagetool-languages-api
- baseURL: https://api.languagetool.org/v2
  baseurl_source: declared
  description: The Words API from LanguageTool — 3 operation(s) for words.
  name: LanguageTool Words API
  slug: languagetool-words-api
artifact_total: 17
collections:
- collection_type: open
  name: LanguageTool HTTP Check API
  slug: open-languagetool-check-api
- collection_type: open
  name: LanguageTool HTTP Check Languages API
  slug: open-languagetool-languages-api
- collection_type: open
  name: LanguageTool HTTP Check Words API
  slug: open-languagetool-words-api
- collection_type: open
  name: LanguageTool HTTP API
  slug: open-languagetool
common:
- group: design
  href: https://artifacts.apis.io/languagetool/rules/languagetool-rules.yml
  title: ''
  type: Spectral
  url: rules/languagetool-rules.yml
- group: design
  href: https://artifacts.apis.io/languagetool/rules/languagetool-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/languagetool-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/languagetool/json-ld/languagetool-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/languagetool-context.jsonld
- group: design
  href: https://artifacts.apis.io/languagetool/vocabulary/languagetool-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/languagetool-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/languagetool/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/languagetool/data-model/languagetool-data-model.yml
  title: ''
  type: DataModel
  url: data-model/languagetool-data-model.yml
- group: design
  href: https://artifacts.apis.io/languagetool/errors/languagetool-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/languagetool-problem-types.yml
- group: design
  href: https://artifacts.apis.io/languagetool/conformance/languagetool-conformance.yml
  title: ''
  type: Conformance
  url: conformance/languagetool-conformance.yml
- group: agent
  href: https://artifacts.apis.io/languagetool/well-known/languagetool-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/languagetool-well-known.yml
- group: other
  href: https://artifacts.apis.io/languagetool/hosts/languagetool-hosts.yml
  title: ''
  type: Hosts
  url: hosts/languagetool-hosts.yml
- group: build
  href: https://artifacts.apis.io/languagetool/integrations/languagetool-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/languagetool-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/languagetool/vendors/languagetool-vendors.yml
  title: ''
  type: Vendors
  url: vendors/languagetool-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://help.languagetool.org
- group: start
  title: ''
  type: SignUp
  url: https://languagetool.org/register
- group: commercial
  href: https://artifacts.apis.io/languagetool/plans/languagetool-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/languagetool-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/languagetool/rate-limits/languagetool-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/languagetool-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/languagetool/finops/languagetool-finops.yml
  title: ''
  type: FinOps
  url: finops/languagetool-finops.yml
- group: agent
  href: https://artifacts.apis.io/languagetool/agentic-access/languagetool-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/languagetool-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/languagetool/security/languagetool-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/languagetool-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/languagetool
- group: company
  title: ''
  type: Website
  url: https://languagetool.org
- group: docs
  title: ''
  type: Documentation
  url: https://languagetool.org/http-api/
- group: other
  title: ''
  type: Developer
  url: https://dev.languagetool.org/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/languagetool-org/languagetool
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://languagetool.org/legal/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://languagetool.org/legal/terms
- group: commercial
  href: https://artifacts.apis.io/languagetool/terms/languagetool-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/languagetool-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/languagetool/privacy/languagetool-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/languagetool-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/languagetool/eligibility/languagetool-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/languagetool-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/languagetool/ai-preferences/languagetool-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/languagetool-ai-preferences.yml
coverage:
  checked: '2026-12-09'
  detail: The API documentation page https://languagetool.org/http-api/ loads a JavaScript Swagger UI and does not expose a machine‑readable OpenAPI document.
  evidence:
  - status: 200
    url: https://languagetool.org/http-api/
  reason: js-rendered-docs
  state: unreadable
created: '2025-02-08'
description: LanguageTool is an open-source proofreading and grammar checking platform that supports over 25 languages, offering both a free web editor and a commercial hosted API. The HTTP API allows developers to programmatically check texts for grammar, style, and spelling issues, retrieve supported language lists, and manage personal dictionaries for custom words. It provides endpoints for checking text, detecting language, and retrieving suggestions, enabling integration into applications, editors, and services to improve writing quality.
finops:
- has_sources: false
  method: generated
  name: LanguageTool Finops
  primary_unit: request
  service_category: API
  slug: languagetool-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/languagetool.png
json_schemas:
- name: LanguageTool Match
  property_count: 8
  slug: languagetool-match
jsonld:
- class_count: 8
  name: Languagetool Context
  property_count: 31
  slug: languagetool-context
layout: provider
modified: '2026-05-19'
name: LanguageTool
nav: Providers
network: true
overview: 'LanguageTool publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Check API, Languages API, and Words API. Tagged areas include Grammar, Language, Proofreading, Spell Check, and Style Check.


  The LanguageTool catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  LanguageTool''s developer surface includes support, signup flow, documentation, GitHub presence, and 26 more developer resources.'
plans:
- name: LanguageTool Plans Pricing
  plan_count: 3
  slug: languagetool-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 5
  name: LanguageTool Rate Limits
  slug: languagetool-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: LanguageTool — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: languagetool-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: LanguageTool API Rules
  rule_count: 52
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 1
  slug: languagetool-rules
score:
  band: developing
  composite: 39.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.88
  coverage:
    artifact_dirs: 31
    catalog_earned: 65.2
    catalog_earned_first_party: 0.0
    catalog_gap: 49.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 22.0
    contract_quality: 67.0
    developer_ergonomics: 15.7
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 39.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/languagetool/languagetool-2026-06-20T184310.png
security:
- kind: domain-security
  name: LanguageTool Domain Security
  slug: languagetool-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: languagetool-manage-words
  slug: languagetool-manage-words
  url: https://artifacts.apis.io/languagetool/skills/languagetool-manage-words.md
slug: languagetool
tags:
- Grammar
- Language
- Proofreading
- Spell Check
- Style Check
- Text Analysis
website: https://languagetool.org
---
