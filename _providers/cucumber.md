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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 5
apis:
- description: Java/JVM implementation of Cucumber supporting Java, Kotlin, Scala, and other JVM languages. Distributed via Maven Central under the io.cucumber group.
  name: Cucumber JVM
  slug: cucumber-jvm
- description: JavaScript/Node.js implementation of Cucumber for running BDD tests in Node and the browser. Distributed as @cucumber/cucumber on npm.
  name: Cucumber.js
  slug: cucumber-js
- description: Ruby implementation of Cucumber, the original Cucumber project. Distributed as the cucumber gem on RubyGems.
  name: Cucumber Ruby
  slug: cucumber-ruby
- description: Gherkin is the language used to write Cucumber feature files. Parsers are published per language and emit Cucumber Messages that downstream tools consume.
  name: Gherkin
  slug: gherkin
- description: Protocol-buffer / JSON Schema specification of the messages exchanged between Cucumber components (parsers, runners, formatters). Implemented across all language ports for consistent reporting.
  name: Cucumber Messages
  slug: cucumber-messages
artifact_total: 12
common:
- group: commercial
  href: https://artifacts.apis.io/cucumber/plans/cucumber-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cucumber-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cucumber/rate-limits/cucumber-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cucumber-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cucumber/finops/cucumber-finops.yml
  title: ''
  type: FinOps
  url: finops/cucumber-finops.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://cucumber.io/blog/rss.xml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/cucumber/cucumber-jvm/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/cucumber/cucumber-jvm/releases
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/cucumber/.github/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/cucumber/cucumber-jvm/blob/main/CONTRIBUTING.md
- group: commercial
  title: MIT
  type: License
  url: https://github.com/cucumber/cucumber-jvm/blob/main/LICENSE
- group: auth
  href: https://artifacts.apis.io/cucumber/security/cucumber-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cucumber-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cucumber.io
- group: docs
  title: ''
  type: Documentation
  url: https://cucumber.io/docs
- group: docs
  title: ''
  type: Reference
  url: https://cucumber.io/docs/gherkin/reference/
- group: other
  title: ''
  type: School
  url: https://school.cucumber.io
- group: build
  title: ''
  type: Tools
  url: https://cucumber.io/tools
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cucumber
- group: other
  title: ''
  type: X
  url: https://twitter.com/cucumberbdd
- group: operate
  title: ''
  type: Slack
  url: https://cucumber.io/community#slack
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UCVhQ7ulinkFAkUx3eNvzoEg
- group: docs
  href: https://artifacts.apis.io/cucumber/json-schema/cucumber-message-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/cucumber-message-schema.json
- group: design
  href: https://artifacts.apis.io/cucumber/json-ld/cucumber-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/cucumber-context.jsonld
- group: design
  href: https://artifacts.apis.io/cucumber/vocabulary/cucumber-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cucumber-vocabulary.yml
- group: company
  title: ''
  type: Blog
  url: https://cucumber.io/blog/atom.xml
created: '2024-01-01'
description: Cucumber is an open-source Behavior Driven Development (BDD) tool for running automated tests written in plain language using the Gherkin syntax. It enables collaboration between technical and non-technical team members by expressing executable specifications as Given/When/Then scenarios. Cucumber has implementations for many languages (JVM, JavaScript, Ruby, .NET, Python, Go, Rust) and a shared message protocol that connects parsers, runners, and reporters.
finops:
- has_sources: false
  method: generated
  name: Cucumber Finops
  primary_unit: request
  service_category: API
  slug: cucumber-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cucumber.png
json_schemas:
- name: CucumberMessage
  property_count: 11
  slug: cucumber-message
jsonld:
- class_count: 23
  name: Cucumber Context
  property_count: 2
  slug: cucumber-context
layout: provider
modified: '2026-10-06'
name: Cucumber
nav: Providers
network: true
overview: 'Cucumber is listed with 5 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Automation, BDD, Behavior-Driven Development, Gherkin, and Open Source.


  The Cucumber catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Cucumber''s developer surface includes documentation, tooling, YouTube channel, engineering blog, and 19 more developer resources.'
plans:
- name: Cucumber Plans Pricing
  plan_count: 3
  slug: cucumber-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 5
  name: Cucumber Rate Limits
  slug: cucumber-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Cucumber — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: cucumber-jsonschema-spectral-rules
score:
  band: thin
  composite: 26.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 15.1
      score: 5.7
      weight: 0.15
    - against: base
      contribution: 4.13
      facet: open_source
      score: 65.0
      weight: 0.1
    base: 23.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.46
  coverage:
    artifact_dirs: 13
    catalog_earned: 62.2
    catalog_earned_first_party: 0.0
    catalog_gap: 52.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 23.5
    contract_quality: 21.3
    developer_ergonomics: 23.3
    discoverability: 62.5
    operational_transparency: 26.2
  open_source:
    applies: true
    score: 65.0
  previous_composite: 26.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cucumber/cucumber-2026-06-20T175327.png
security:
- kind: domain-security
  name: Cucumber Domain Security
  slug: cucumber-domain-security
  summary_line: TLSv1.3 · DMARC
slug: cucumber
tags:
- Automation
- BDD
- Behavior-Driven Development
- Gherkin
- Open Source
- Quality Assurance
- Test Framework
- Testing
website: https://cucumber.io
---
