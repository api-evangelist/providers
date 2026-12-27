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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: quarter
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: documented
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'REST API (formerly Applanga) for mobile app and software string localization, supporting upload/download of source and translated entries, tags, screenshots, projects, branches, orders, and webhooks, '
  name: GlobalLink Strings API
  slug: globallink-strings
- description: Open-source PHP Drupal module exposing GlobalLink translation submission and retrieval inside Drupal sites, with sub-modules for blocks, entities, menus, taxonomy, and webforms, configured via GlobalL
  name: GlobalLink Drupal Connector
  slug: globallink-drupal
artifact_total: 7
common:
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/applanga/applanga-cli/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/applanga/applanga-cli/releases
- group: auth
  href: https://artifacts.apis.io/transperfect/security/transperfect-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/transperfect-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.transperfect.com/
- group: other
  title: ''
  type: GlobalLinkSuite
  url: https://globallink.transperfect.com/
- group: other
  title: ''
  type: Products
  url: https://globallink.transperfect.com/products
- group: company
  title: ''
  type: Blog
  url: https://www.transperfect.com/blog
- group: company
  title: ''
  type: News
  url: https://www.transperfect.com/news
- group: other
  title: ''
  type: Leadership
  url: https://www.transperfect.com/about/leadership
- group: company
  title: ''
  type: About
  url: https://www.transperfect.com/about
- group: operate
  title: ''
  type: ContactSales
  url: https://www.transperfect.com/contact-us
- group: company
  title: ''
  type: Careers
  url: https://www.transperfect.com/careers
- group: build
  title: ''
  type: GitHub
  url: https://github.com/TransPerfect
- group: build
  title: ''
  type: AppsGitHub
  url: https://github.com/applanga
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/transperfect
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/transperfect
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/user/TransPerfectVideo
- group: design
  href: https://artifacts.apis.io/transperfect/vocabulary/transperfect-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/transperfect-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/transperfect/json-ld/transperfect-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/transperfect-context.jsonld
- group: docs
  href: https://artifacts.apis.io/transperfect/json-schema/transperfect-translation-entry-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/transperfect-translation-entry-schema.json
- group: design
  href: https://artifacts.apis.io/transperfect/json-structure/transperfect-translation-entry-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/transperfect-translation-entry-structure.json
created: '2026-05-23'
description: TransPerfect is the world's largest privately held provider of language and AI services, delivering translation, localization, interpretation, AI training data, and content technology through the GlobalLink platform suite, DataForce data services, and a global production network spanning 200+ languages and 160+ offices, with 2025 billed revenues of $1.32 billion serving over 6,000 organizations including 90% of the Fortune 500.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/transperfect.png
json_schemas:
- name: GlobalLink Translation Entry
  property_count: 14
  slug: transperfect-translation-entry
json_structures:
- name: TransPerfect Translation Entry Structure
  property_count: 0
  slug: transperfect-translation-entry-structure
jsonld:
- class_count: 62
  name: Transperfect Context
  property_count: 8
  slug: transperfect-context
layout: provider
modified: '2026-05-23'
name: TransPerfect
nav: Providers
network: true
overview: 'TransPerfect is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Translation, Localization, Language Services, Translation Management, and Machine Translation.


  The TransPerfect catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  TransPerfect''s developer surface includes engineering blog, product news, GitHub presence, YouTube channel, and 17 more developer resources.'
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: TransPerfect — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: transperfect-jsonschema-spectral-rules
score:
  band: emerging
  composite: 22.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.07
      facet: regulatory
      mean: 15.1
      score: 8.0
      weight: 0.15
    base: 23.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.14
  coverage:
    artifact_dirs: 11
    catalog_earned: 44.8
    catalog_earned_first_party: 0.0
    catalog_gap: 70.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 23.5
    contract_quality: 10.4
    developer_ergonomics: 44.2
    discoverability: 55.4
    operational_transparency: 26.2
  previous_composite: 22.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/transperfect/transperfect-2026-06-20T195557.png
security:
- kind: domain-security
  name: TransPerfect Domain Security
  slug: transperfect-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: transperfect
tags:
- Translation
- Localization
- Language Services
- Translation Management
- Machine Translation
- AI Translation
- Interpretation
- Content Localization
- Mobile App Localization
- Globalization
- Multilingual
website: https://www.transperfect.com/
---
