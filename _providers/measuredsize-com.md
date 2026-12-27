---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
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
    auth_clarity: false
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
  score: 26.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Measured Size Agentic Access
  operation_count: 14
  slug: measuredsize-com-agentic-access
  summary_line: 14 operations · 2 acting
api_count: 2
apis:
- baseURL: https://api.measuredsize.com
  baseurl_source: declared
  description: The Brand Size API from Measured Size — 1 operation(s) for brand size.
  name: Measured Size Brand Size API
  slug: measuredsize-com-brand-size-api
- baseURL: https://api.measuredsize.com
  baseurl_source: declared
  description: The Brands API from Measured Size — 1 operation(s) for brands.
  name: Measured Size Brands API
  slug: measuredsize-com-brands-api
- baseURL: https://api.measuredsize.com
  baseurl_source: declared
  description: The Size API from Measured Size — 1 operation(s) for size.
  name: Measured Size Size API
  slug: measuredsize-com-size-api
- baseURL: https://api.measuredsize.com
  baseurl_source: declared
  description: The Translate API from Measured Size — 1 operation(s) for translate.
  name: Measured Size Translate API
  slug: measuredsize-com-translate-api
artifact_total: 9
common:
- group: agent
  href: https://artifacts.apis.io/measuredsize-com/agentic-access/measuredsize-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/measuredsize-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/measuredsize-com/rules/measuredsize-com-rules.yml
  title: ''
  type: Spectral
  url: rules/measuredsize-com-rules.yml
- group: design
  href: https://artifacts.apis.io/measuredsize-com/json-ld/measuredsize-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/measuredsize-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/measuredsize-com/vocabulary/measuredsize-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/measuredsize-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/measuredsize-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/measuredsize-com/data-model/measuredsize-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/measuredsize-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/measuredsize-com/errors/measuredsize-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/measuredsize-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/measuredsize-com/conformance/measuredsize-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/measuredsize-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/measuredsize-com/llms/measuredsize-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/measuredsize-com-llms.txt
- group: other
  href: https://artifacts.apis.io/measuredsize-com/hosts/measuredsize-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/measuredsize-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/measuredsize-com/vendors/measuredsize-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/measuredsize-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://measuredsize.com/terms.html
- group: operate
  title: ''
  type: Support
  url: https://measuredsize.com/help/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://measuredsize.com/privacy.html
- group: auth
  href: https://artifacts.apis.io/measuredsize-com/security/measuredsize-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/measuredsize-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://measuredsize.com/
created: '2026-11-18'
description: Measured Size is a free browser extension for Chrome, Microsoft Edge, Brave, and Firefox, plus a free iPhone and iPad app, that shows your bra size according to each store's own labeling system. It indicates stock availability and confidence levels, helping shoppers find the right fit across brands. All data stays on the user's device; nothing is sent to Measured Size servers, ensuring privacy. The service is free and open to use without registration.
jsonld:
- class_count: 2
  name: Measuredsize Com Context
  property_count: 13
  slug: measuredsize-com-context
layout: provider
modified: '2026-11-18'
name: Measured Size
nav: Providers
network: true
overview: 'Measured Size publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Brand Size API, Brands API, Size API, and 1 more. Tagged areas include Bra Size, E-Commerce, Privacy, Chrome Extension, and iOS App.


  The Measured Size catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Measured Size''s developer surface includes support and 15 more developer resources.'
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Measured Size API Rules
  rule_count: 59
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 1
  slug: measuredsize-com-rules
score:
  band: thin
  composite: 28.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.42
  coverage:
    artifact_dirs: 19
    catalog_earned: 48.8
    catalog_earned_first_party: 0.0
    catalog_gap: 66.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 60.6
    developer_ergonomics: 6.4
    discoverability: 69.6
    operational_transparency: 0.0
  previous_composite: 28.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/measuredsize-com/measuredsize-com-2026-12-08T230527.png
security:
- kind: domain-security
  name: Measured Size Domain Security
  slug: measuredsize-com-domain-security
  summary_line: TLSv1.3
skill_count: 1
skills:
- name: measuredsize-com-translate-size
  slug: measuredsize-com-translate-size
  url: https://artifacts.apis.io/measuredsize-com/skills/measuredsize-com-translate-size.md
slug: measuredsize-com
tags:
- Bra Size
- E-Commerce
- Privacy
- Chrome Extension
- iOS App
website: https://measuredsize.com/
---
