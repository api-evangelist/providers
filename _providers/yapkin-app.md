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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 41.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Yapkin Agentic Access
  operation_count: 7
  slug: yapkin-app-agentic-access
  summary_line: 7 operations · 3 acting
api_count: 1
apis:
- baseURL: https://api.yapkin.app/v1
  baseurl_source: declared
  description: The Account API from Yapkin, for account.
  name: Yapkin Account API
  slug: yapkin-app-account-api
- baseURL: https://api.yapkin.app/v1
  baseurl_source: declared
  description: The Flashcards API from Yapkin, for flashcards.
  name: Yapkin Flashcards API
  slug: yapkin-app-flashcards-api
- baseURL: https://api.yapkin.app/v1
  baseurl_source: declared
  description: The Meanings API from Yapkin, for meanings.
  name: Yapkin Meanings API
  slug: yapkin-app-meanings-api
- baseURL: https://api.yapkin.app/v1
  baseurl_source: declared
  description: The Practice API from Yapkin, for practice.
  name: Yapkin Practice API
  slug: yapkin-app-practice-api
artifact_total: 12
common:
- group: agent
  href: https://artifacts.apis.io/yapkin-app/agentic-access/yapkin-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/yapkin-app-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/yapkin-app/rules/yapkin-app-rules.yml
  title: ''
  type: Spectral
  url: rules/yapkin-app-rules.yml
- group: design
  href: https://artifacts.apis.io/yapkin-app/json-ld/yapkin-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/yapkin-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/yapkin-app/vocabulary/yapkin-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/yapkin-app-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/yapkin-app/data-model/yapkin-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/yapkin-app-data-model.yml
- group: design
  href: https://artifacts.apis.io/yapkin-app/errors/yapkin-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/yapkin-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/yapkin-app/conformance/yapkin-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/yapkin-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/yapkin-app/llms/yapkin-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/yapkin-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/yapkin-app/well-known/yapkin-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/yapkin-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/yapkin-app/hosts/yapkin-app-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/yapkin-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/yapkin-app/vendors/yapkin-app-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/yapkin-app-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://yapkin.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://yapkin.app/privacy
- group: auth
  href: https://artifacts.apis.io/yapkin-app/authentication/yapkin-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/yapkin-app-authentication.yml
- group: auth
  href: https://artifacts.apis.io/yapkin-app/security/yapkin-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/yapkin-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://yapkin.app
- group: docs
  title: ''
  type: Documentation
  url: https://yapkin.app/developers
created: '2026-12-21'
description: Yapkin is an AI-powered language tutoring app that helps users learn Spanish, French, Portuguese, German, Italian, and Japanese through spoken lessons. Users can interact via text or call, receiving personalized feedback and practice. The service offers hundreds of lessons per language, leveraging AI to simulate real conversations and improve pronunciation and fluency.
image: https://yapkin.app/assets/og-image.png
json_schemas:
- name: Course
  property_count: 3
  slug: yapkin-app-course
- name: Flashcard
  property_count: 10
  slug: yapkin-app-flashcard
- name: SavedFlashcard
  property_count: 2
  slug: yapkin-app-saved-flashcard
jsonld:
- class_count: 4
  name: Yapkin App Context
  property_count: 16
  slug: yapkin-app-context
layout: provider
modified: '2026-12-21'
name: Yapkin
nav: Providers
network: true
overview: 'Yapkin publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Account API, Flashcards API, Meanings API, and 1 more. Tagged areas include Education, Artificial Intelligence, Language Learning, Flashcards, and Mobile App.


  The Yapkin catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Yapkin''s developer surface includes authentication, documentation, and 15 more developer resources.'
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Yapkin API Rules
  rule_count: 57
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 1
  slug: yapkin-app-rules
score:
  band: developing
  composite: 41.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.0
      facet: regulatory
      mean: 18.4
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 37.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.08
  coverage:
    artifact_dirs: 20
    catalog_earned: 59.8
    catalog_earned_first_party: 0.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 35.6
    contract_quality: 70.6
    developer_ergonomics: 20.9
    discoverability: 83.9
    operational_transparency: 0.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 38.9
security:
- kind: authentication
  name: Yapkin Authentication
  slug: yapkin-app-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Yapkin Domain Security
  slug: yapkin-app-domain-security
  summary_line: TLSv1.3 · DMARC
slug: yapkin-app
tags:
- Education
- Artificial Intelligence
- Language Learning
- Flashcards
- Mobile App
website: https://yapkin.app
---
