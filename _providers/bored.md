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
    agent_skills: false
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
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Bored API Agentic Access
  operation_count: 14
  slug: bored-agentic-access
  summary_line: 14 operations · 1 acting
api_count: 2
apis:
- baseURL: https://bored-api.appbrewery.com
  baseurl_source: declared
  conformant_ops: 4
  description: Random and filtered activity suggestions.
  name: Bored API Activities API
  slug: bored-activities-api
- baseURL: https://www.boredapi.com
  baseurl_source: spec
  conformant_ops: 2
  description: Random or keyed factual snippets (v2 only).
  name: Bored API Facts API
  slug: bored-facts-api
- baseURL: https://www.boredapi.com
  baseurl_source: spec
  conformant_ops: 2
  description: Random or keyed riddles with difficulty filter (v2 only).
  name: Bored API Riddles API
  slug: bored-riddles-api
- baseURL: https://www.boredapi.com
  baseurl_source: spec
  description: Community-submitted content suggestions for review (v2 only).
  name: Bored API Suggestions API
  slug: bored-suggestions-api
- baseURL: https://www.boredapi.com
  baseurl_source: spec
  conformant_ops: 2
  description: Random or keyed website recommendations (v2 only).
  name: Bored API Websites API
  slug: bored-websites-api
artifact_total: 52
collections:
- collection_type: open
  name: Bored Activities API
  slug: open-bored-activities-api
- collection_type: open
  name: Bored API
  slug: open-bored-api
- collection_type: open
  name: Bored API (App Brewery Fork)
  slug: open-bored-appbrewery
- collection_type: open
  name: Bored Activities Facts API
  slug: open-bored-facts-api
- collection_type: open
  name: Bored Activities Riddles API
  slug: open-bored-riddles-api
- collection_type: open
  name: Bored Activities Suggestions API
  slug: open-bored-suggestions-api
- collection_type: open
  name: Bored Activities Websites API
  slug: open-bored-websites-api
common:
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/drewthoennes/Bored-API/issues
- group: agent
  href: https://artifacts.apis.io/bored/agentic-access/bored-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bored-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/bored/security/bored-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bored-domain-security.yml
- group: company
  title: Bored API Website (Historic)
  type: Website
  url: https://www.boredapi.com/
- group: start
  title: App Brewery Hosted Mirror
  type: Portal
  url: https://bored-api.appbrewery.com/
- group: build
  title: Canonical GitHub Repository
  type: GitHub
  url: https://github.com/drewthoennes/Bored-API
- group: build
  title: Drew Thoennes Bored-API Source
  type: SourceCode
  url: https://github.com/drewthoennes/Bored-API
- group: docs
  title: README Documentation
  type: Documentation
  url: https://github.com/drewthoennes/Bored-API#readme
- group: commercial
  title: MIT License
  type: License
  url: https://github.com/drewthoennes/Bored-API/blob/master/license
- group: other
  title: Listed in public-apis/public-apis
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
- group: build
  title: Python wrapper (bored on PyPI)
  type: SDKs
  url: https://pypi.org/project/bored/
- group: build
  title: Alternate Python wrapper (bored-api on PyPI)
  type: SDKs
  url: https://pypi.org/project/bored-api/
- group: build
  title: Kotlin wrapper
  type: SDKs
  url: https://gitlab.com/CMDR_Tvis/bored-api
- group: design
  href: https://artifacts.apis.io/bored/json-ld/bored-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/bored-context.jsonld
- group: design
  href: https://artifacts.apis.io/bored/rules/bored-rules.yml
  title: ''
  type: Spectral
  url: rules/bored-rules.yml
- group: design
  href: https://artifacts.apis.io/bored/vocabulary/bored-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/bored-vocabulary.yml
- group: commercial
  href: https://artifacts.apis.io/bored/terms/bored-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bored-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/bored/data-license/bored-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bored-data-license.yml
created: '2026-05-28'
description: The Bored API is a free, open-source, no-authentication public API that serves suggestions for things to do when you are bored. The canonical reference implementation is an MEVN (MongoDB / Express / Vue / Node) project maintained by Drew Thoennes at github.com/drewthoennes/Bored-API (MIT licensed). The historically hosted instance at https://www.boredapi.com/ has been intermittently or fully unreachable since June 2024 (originally hosted on Heroku); a community fork maintained by The App Brewery at https://bored-api.appbrewery.com remains actively available for students and consumers. This profile documents the v1 surface (legacy activities-only), the v2 surface (activities + facts + riddles + websites + suggestions), and the App Brewery community mirror, so the API contract is preserved as a historical, self-hostable artifact.
examples:
- key_count: 2
  name: Bored API Api Get Activity By Key V2 Example
  slug: bored-api-get-activity-by-key-v2-example
- key_count: 2
  name: Bored API Api Get Random Activity V1 Example
  slug: bored-api-get-random-activity-v1-example
- key_count: 2
  name: Bored API Api Get Random Activity V1 Filtered Example
  slug: bored-api-get-random-activity-v1-filtered-example
- key_count: 2
  name: Bored API Api Get Random Activity V2 Example
  slug: bored-api-get-random-activity-v2-example
- key_count: 2
  name: Bored API Api Get Random Fact Example
  slug: bored-api-get-random-fact-example
- key_count: 2
  name: Bored API Api Get Random Riddle Example
  slug: bored-api-get-random-riddle-example
- key_count: 2
  name: Bored API Api Get Random Website Example
  slug: bored-api-get-random-website-example
- key_count: 2
  name: Bored API Api Submit Suggestion Example
  slug: bored-api-submit-suggestion-example
- key_count: 2
  name: Bored API Appbrewery Filter Example
  slug: bored-appbrewery-filter-example
- key_count: 2
  name: Bored API Appbrewery Get Random Example
  slug: bored-appbrewery-get-random-example
features:
- description: No API key, no auth, no signup required.
  name: Free and open
- description: Activities can be filtered by type, participants, price, and accessibility — including min/max ranges.
  name: Multi-dimensional filtering
- description: V1 (legacy) and v2 (extended with facts, riddles, websites, suggestions) coexist.
  name: Versioned surface
- description: MIT-licensed MEVN stack — clone, npm install, run against a local MongoDB.
  name: Self-hostable
- description: V2 suggestions endpoint accepts new activity, fact, riddle, and website submissions for moderator review.
  name: Community-extensible
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bored.png
integrations:
- description: I'm Bored Alexa skill consuming the Bored API for spoken suggestions.
  name: Amazon Alexa
- description: bored and bored-api Python wrappers on PyPI.
  name: Python (PyPI)
- description: CMDR_Tvis Kotlin wrapper on GitLab.
  name: Kotlin
- description: Bored — Find What to Do iOS app.
  name: iOS App Store
- description: Used as the canonical fetch/axios teaching API in The App Brewery's web-development course.
  name: The App Brewery
json_schemas:
- name: BoredActivityV1
  property_count: 7
  slug: bored-activity-v1
- name: BoredActivityV2
  property_count: 9
  slug: bored-activity-v2
- name: BoredFact
  property_count: 3
  slug: bored-fact
- name: BoredRiddle
  property_count: 5
  slug: bored-riddle
- name: BoredSuggestion
  property_count: 4
  slug: bored-suggestion
- name: BoredWebsite
  property_count: 3
  slug: bored-website
json_structures:
- name: Bored API Activity V1 Structure
  property_count: 7
  slug: bored-activity-v1-structure
- name: Bored API Activity V2 Structure
  property_count: 9
  slug: bored-activity-v2-structure
- name: Bored API Fact Structure
  property_count: 3
  slug: bored-fact-structure
- name: Bored API Riddle Structure
  property_count: 5
  slug: bored-riddle-structure
- name: Bored API Website Structure
  property_count: 3
  slug: bored-website-structure
jsonld:
- class_count: 0
  name: Bored Context
  property_count: 5
  slug: bored-context
layout: provider
modified: '2026-05-30'
name: Bored API
nav: Providers
network: true
overview: 'Bored API publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Activities API, Facts API, Riddles API, and 2 more. Tagged areas include Activities, Boredom, Community, Development, and Discovery.


  The Bored API catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Bored API''s developer surface includes developer portal, GitHub presence, documentation, and 15 more developer resources.'
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Bored API — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: bored-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: Bored API API Rules
  rule_count: 12
  severity_counts:
    error: 8
    hint: 0
    info: 0
    warn: 4
  slug: bored-rules
score:
  band: thin
  composite: 31.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.9
      facet: regulatory
      mean: 18.4
      score: 5.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.23
  coverage:
    artifact_dirs: 16
    catalog_earned: 55.0
    catalog_earned_first_party: 0.0
    catalog_gap: 60.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 27.3
    contract_quality: 63.9
    developer_ergonomics: 34.9
    discoverability: 57.1
    operational_transparency: 4.8
  previous_composite: 31.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/bored/bored-2026-06-20T173607.png
security:
- kind: domain-security
  name: Bored API Domain Security
  slug: bored-domain-security
  summary_line: TLSv1.3
slug: bored
tags:
- Activities
- Boredom
- Community
- Development
- Discovery
- Education
- Facts
- Free
- MEVN
- No Auth
- Open Source
- Public APIs
- Recreation
- Riddles
- Suggestions
- Websites
use_cases:
- description: I'm Bored Alexa skill, Discord bots, browser extensions for spontaneous activity ideas.
  name: Boredom busters
- description: Sample API used in many web-development bootcamps (notably The App Brewery course) for fetch/axios/HTTP exercises.
  name: Teaching API
- description: iOS and Android apps that surface random activities to users.
  name: Mobile apps
- description: Helper tools that recommend low-cost, low-participant activities when users can't decide what to do.
  name: Decision support
website: https://www.boredapi.com/
---
