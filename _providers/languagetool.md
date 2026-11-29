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
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.6
  scored_at: '2026-11-28'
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
artifact_total: 14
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
created: '2025-02-08'
description: LanguageTool is an open-source proofreading and grammar checking tool that supports more than 25 languages. The HTTP API enables developers to programmatically check texts for grammar and style issues, list supported languages, and manage personal dictionaries.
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
layout: provider
modified: '2026-05-19'
name: LanguageTool
nav: Providers
network: true
overview: 'LanguageTool publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Check API, Languages API, and Words API. Tagged areas include Grammar, Language, Proofreading, Spell Check, and Style Check.


  The LanguageTool catalog on APIs.io includes 1 Spectral governance ruleset.


  LanguageTool''s developer surface includes documentation, GitHub presence, and 14 more developer resources.'
plans:
- name: LanguageTool Plans Pricing
  plan_count: 3
  slug: languagetool-plans-pricing
random_paper: 8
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
score:
  band: thin
  composite: 31.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.12
  coverage:
    artifact_dirs: 19
    catalog_earned: 51.7
    catalog_earned_first_party: 0.0
    catalog_gap: 63.4
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 9.8
    contract_quality: 57.8
    developer_ergonomics: 9.5
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 31.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 3
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.30.0
  scored_at: '2026-11-28'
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
