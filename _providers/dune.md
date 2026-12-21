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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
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
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.5
  scored_at: '2026-12-20'
agentic_access:
- acting_count: 35
  human_in_the_loop: 0
  name: Dune Agentic Access
  operation_count: 61
  slug: dune-agentic-access
  summary_line: 61 operations · 35 acting
api_count: 1
apis:
- baseURL: https://api.dune.com/api
  baseurl_source: declared
  description: A simple API which provides you with book, character, movie and quotes JSON data
  name: Dune
  slug: dune
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/dune/agentic-access/dune-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dune-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/dune/rules/dune-rules.yml
  title: ''
  type: Spectral
  url: rules/dune-rules.yml
- group: design
  href: https://artifacts.apis.io/dune/json-ld/dune-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/dune-context.jsonld
- group: design
  href: https://artifacts.apis.io/dune/vocabulary/dune-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/dune-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/dune/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/dune/data-model/dune-data-model.yml
  title: ''
  type: DataModel
  url: data-model/dune-data-model.yml
- group: design
  href: https://artifacts.apis.io/dune/errors/dune-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/dune-problem-types.yml
- group: design
  href: https://artifacts.apis.io/dune/conformance/dune-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dune-conformance.yml
- group: other
  href: https://artifacts.apis.io/dune/hosts/dune-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/dune-hosts.yml
- group: other
  href: https://artifacts.apis.io/dune/vendors/dune-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/dune-vendors.yml
- group: auth
  href: https://artifacts.apis.io/dune/security/dune-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dune-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://github.com/ywalia01/dune-api
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
created: '2026-05-28'
description: The Dune API offers a public, no‑auth JSON service delivering data from Frank Herbert's Dune universe. It provides endpoints for random or specific quotes, books, characters, and movies, returning structured arrays with fields such as id, title, year, author, and wiki links. Hosted on Heroku, the API is intended for developers building sci‑fi themed applications, educational tools, or fan sites, and includes example responses for each resource.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/dune.png
jsonld:
- class_count: 120
  name: Dune Context
  property_count: 203
  slug: dune-context
layout: provider
modified: '2026-05-28'
name: Dune
nav: Providers
network: true
overview: 'Dune is listed with 1 API on the [APIs.io](https://apis.io/) network: Dune. Tagged areas include Video, Public APIs, Sci-Fi, Books, and Quotes.


  The Dune catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.'
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Dune API Rules
  rule_count: 46
  severity_counts:
    error: 37
    hint: 0
    info: 2
    warn: 7
  slug: dune-rules
score:
  band: thin
  composite: 29.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.9
      facet: regulatory
      mean: 15.1
      score: 9.1
      weight: 0.15
    - against: peer mean
      contribution: 6.51
      facet: upsert
      mean: 7.06
      score: 72.2
      weight: 0.1
    base: 24.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.75
  coverage:
    artifact_dirs: 18
    catalog_earned: 53.8
    catalog_earned_first_party: 0.0
    catalog_gap: 61.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 25.5
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 47.9
    developer_ergonomics: 11.0
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 4.2
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.1
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: rising
  upsert:
    applies: true
    score: 72.2
screenshot: https://apis.io/screenshots/dune/dune-2026-06-20T180322.png
security:
- kind: domain-security
  name: Dune Domain Security
  slug: dune-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: dune-create-dashboard-with-schedule
  slug: dune-create-dashboard-with-schedule
slug: dune
tags:
- Video
- Public APIs
- Sci-Fi
- Books
- Quotes
---
