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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Desenmascara.me Agentic Access
  operation_count: 6
  slug: desenmascara-me-agentic-access
  summary_line: 6 operations · 1 acting
api_count: 1
apis:
- baseURL: https://desenmascara.me
  baseurl_source: declared
  description: On-demand fraud analysis of any domain.
  name: Desenmascara.me Domain Check API
  slug: desenmascara-me-domain-check-api
- baseURL: https://desenmascara.me
  baseurl_source: declared
  description: Pull-based incremental feed of newly recorded verdicts (Startup+).
  name: Desenmascara.me Fraud Feed API
  slug: desenmascara-me-fraud-feed-api
- baseURL: https://desenmascara.me
  baseurl_source: declared
  conformant_ops: 1
  description: Public, unauthenticated endpoints.
  name: Desenmascara.me Public API
  slug: desenmascara-me-public-api
- baseURL: https://desenmascara.me
  baseurl_source: declared
  description: Query the analyzed-domain corpus.
  name: Desenmascara.me Search API
  slug: desenmascara-me-search-api
- baseURL: https://desenmascara.me
  baseurl_source: declared
  description: Actor clustering across shared infrastructure (Startup+).
  name: Desenmascara.me Threat Intel API
  slug: desenmascara-me-threat-intel-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/desenmascara-me/capabilities/desenmascara-me-capability-edges.yml
  title: Desenmascara.me Business Capability Map
  type: CapabilityMap
  url: capabilities/desenmascara-me-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/desenmascara-me/agentic-access/desenmascara-me-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/desenmascara-me-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/desenmascara-me/plans/desenmascara-me-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/desenmascara-me-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/desenmascara-me/rules/desenmascara-me-rules.yml
  title: ''
  type: Spectral
  url: rules/desenmascara-me-rules.yml
- group: design
  href: https://artifacts.apis.io/desenmascara-me/json-ld/desenmascara-me-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/desenmascara-me-context.jsonld
- group: design
  href: https://artifacts.apis.io/desenmascara-me/vocabulary/desenmascara-me-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/desenmascara-me-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/desenmascara-me/data-model/desenmascara-me-data-model.yml
  title: ''
  type: DataModel
  url: data-model/desenmascara-me-data-model.yml
- group: design
  href: https://artifacts.apis.io/desenmascara-me/errors/desenmascara-me-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/desenmascara-me-problem-types.yml
- group: design
  href: https://artifacts.apis.io/desenmascara-me/conformance/desenmascara-me-conformance.yml
  title: ''
  type: Conformance
  url: conformance/desenmascara-me-conformance.yml
- group: agent
  href: https://artifacts.apis.io/desenmascara-me/llms/desenmascara-me-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/desenmascara-me-llms.txt
- group: other
  href: https://artifacts.apis.io/desenmascara-me/hosts/desenmascara-me-hosts.yml
  title: ''
  type: Hosts
  url: hosts/desenmascara-me-hosts.yml
- group: other
  href: https://artifacts.apis.io/desenmascara-me/vendors/desenmascara-me-vendors.yml
  title: ''
  type: Vendors
  url: vendors/desenmascara-me-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://desenmascara.me/media/deception-observatory/
- group: auth
  href: https://artifacts.apis.io/desenmascara-me/authentication/desenmascara-me-authentication.yml
  title: ''
  type: Authentication
  url: authentication/desenmascara-me-authentication.yml
- group: auth
  href: https://artifacts.apis.io/desenmascara-me/security/desenmascara-me-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/desenmascara-me-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://desenmascara.me/
- group: docs
  title: ''
  type: Documentation
  url: https://desenmascara.me/api-feed
- group: docs
  title: ''
  type: APIReference
  url: https://desenmascara.me/api-feed
- group: commercial
  title: ''
  type: Pricing
  url: https://desenmascara.me/pro
- group: operate
  title: ''
  type: Support
  url: https://desenmascara.me/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://desenmascara.me/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://desenmascara.me/privacy
- group: start
  title: ''
  type: SignUp
  url: https://desenmascara.me/login
- group: commercial
  href: https://artifacts.apis.io/desenmascara-me/terms/desenmascara-me-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/desenmascara-me-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/desenmascara-me/privacy/desenmascara-me-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/desenmascara-me-privacy-policy.yml
- group: docs
  href: https://artifacts.apis.io/desenmascara-me/ai-preferences/desenmascara-me-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/desenmascara-me-ai-preferences.yml
created: '2026-11-06'
description: Desenmascara.me provides real‑time fraud detection and scam analysis for any website. Users can paste a link to receive risk signals, AI‑generated evidence, and detailed reports. It offers a free tier for quick checks and paid plans with API access, bulk feeds, and advanced intelligence for businesses. It aims to protect consumers and organizations from phishing, impersonation, and fraudulent domains.
image: https://desenmascara.me/favicon.ico
json_schemas:
- name: AnalysisResult
  property_count: 10
  slug: desenmascara-me-analysis-result
jsonld:
- class_count: 1
  name: Desenmascara Me Context
  property_count: 9
  slug: desenmascara-me-context
layout: provider
modified: '2026-11-06'
name: Desenmascara.me
nav: Providers
network: true
overview: 'Desenmascara.me publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Domain Check API, Fraud Feed API, Public API, and 2 more. Tagged areas include Fraud Prevention, Scam Prevention, Security, and Risk Intelligence.


  The Desenmascara.me catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Desenmascara.me''s developer surface includes authentication, documentation, API reference, pricing, support, signup flow, and 20 more developer resources.'
plans:
- name: Desenmascara.me Plans Pricing
  plan_count: 4
  slug: desenmascara-me-plans-pricing
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Desenmascara.me API Rules
  rule_count: 59
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 1
  slug: desenmascara-me-rules
score:
  band: developing
  composite: 46.1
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
    base: 46.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.06
  coverage:
    artifact_dirs: 25
    catalog_earned: 60.2
    catalog_earned_first_party: 12.0
    catalog_gap: 54.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 22.0
    contract_quality: 64.0
    developer_ergonomics: 32.6
    discoverability: 66.1
    operational_transparency: 0.0
  previous_composite: 46.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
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
security:
- kind: authentication
  name: Desenmascara.me Authentication
  slug: desenmascara-me-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Desenmascara.me Domain Security
  slug: desenmascara-me-domain-security
  summary_line: TLSv1.3 · DMARC
slug: desenmascara-me
tags:
- Fraud Prevention
- Scam Prevention
- Security
- Risk Intelligence
website: https://desenmascara.me/
---
