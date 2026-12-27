---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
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
  score: 18.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: WordsAPI provides word definitions, synonyms, antonyms, rhymes, and other linguistic data via a RESTful API hosted on RapidAPI.
  name: WordsAPI
  slug: wordsapi
- baseURL: https://wordsapiv1.p.mashape.com
  baseurl_source: declared
  description: WordsAPI API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-15); not the provider's own document.
  name: WordsAPI API
  slug: wordsapi-com-api
artifact_total: 7
common:
- group: agent
  href: https://artifacts.apis.io/wordsapi-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/wordsapi-com/rules/wordsapi-com-rules.yml
  title: ''
  type: Spectral
  url: rules/wordsapi-com-rules.yml
- group: design
  href: https://artifacts.apis.io/wordsapi-com/json-ld/wordsapi-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/wordsapi-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/wordsapi-com/vocabulary/wordsapi-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/wordsapi-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/wordsapi-com/data-model/wordsapi-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/wordsapi-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/wordsapi-com/conformance/wordsapi-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wordsapi-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/wordsapi-com/hosts/wordsapi-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/wordsapi-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/wordsapi-com/vendors/wordsapi-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/wordsapi-com-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/wordsapi
- group: docs
  title: ''
  type: Documentation
  url: https://www.wordsapi.com/docs
- group: company
  title: ''
  type: Blog
  url: https://blog.wordsapi.com
- group: auth
  href: https://artifacts.apis.io/wordsapi-com/security/wordsapi-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wordsapi-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.wordsapi.com/
coverage:
  checked: '2026-12-15'
  detail: Docs page renders via JavaScript and provides only code snippets; no machine‑readable OpenAPI spec is available.
  evidence:
  - status: 200
    url: https://www.wordsapi.com/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-15'
description: WordsAPI provides a simple RESTful API for retrieving definitions, synonyms, rhymes, and other linguistic data about English words. Developers can query word meanings, parts of speech, examples, and related words to enhance applications such as language learning tools, writing assistants, and search engines. The service offers endpoints for definitions, synonyms, antonyms, rhymes, and more, with JSON responses and straightforward HTTP GET requests.
json_schemas:
- name: GetWordsLovelySynonymsResponse
  property_count: 1
  slug: wordsapi-com-get-words-lovely-synonyms-response
- name: GetWordsResponse
  property_count: 2
  slug: wordsapi-com-get-words-response
jsonld:
- class_count: 2
  name: Wordsapi Com Context
  property_count: 3
  slug: wordsapi-com-context
layout: provider
modified: '2026-12-15'
name: WordsAPI
nav: Providers
network: true
overview: 'WordsAPI is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Language, Dictionaries, Vocabulary, and Developers.


  The WordsAPI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  WordsAPI''s developer surface includes documentation, engineering blog, and 11 more developer resources.'
random_paper: 37
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: WordsAPI API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: wordsapi-com-rules
score:
  band: emerging
  composite: 16.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.37
      facet: regulatory
      mean: 15.1
      score: 6.0
      weight: 0.15
    base: 18.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.81
  coverage:
    artifact_dirs: 15
    catalog_earned: 49.8
    catalog_earned_first_party: 0.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 23.9
    developer_ergonomics: 17.9
    discoverability: 53.6
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.8
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: WordsAPI Domain Security
  slug: wordsapi-com-domain-security
  summary_line: TLSv1.3
slug: wordsapi-com
tags:
- Language
- Dictionaries
- Vocabulary
- Developers
website: https://www.wordsapi.com/
---
