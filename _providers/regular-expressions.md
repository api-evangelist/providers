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
    openapi_examples: documented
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
  score: 1.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 6
common:
- group: auth
  href: https://artifacts.apis.io/regular-expressions/security/regular-expressions-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/regular-expressions-domain-security.yml
- group: company
  title: Regular-Expressions.info
  type: Website
  url: https://www.regular-expressions.info/
- group: company
  title: Regex101 - Online Regex Tester and Debugger
  type: Website
  url: https://regex101.com/
- group: docs
  title: Python re Module Documentation
  type: Documentation
  url: https://docs.python.org/3/library/re.html
- group: docs
  title: MDN JavaScript Regular Expressions Guide
  type: Documentation
  url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Regular_expressions
- group: docs
  title: PCRE - Perl Compatible Regular Expressions
  type: Documentation
  url: https://www.pcre.org/
- group: build
  title: Awesome Regex - Curated Regex Resources
  type: GitHubOrg
  url: https://github.com/nicowillis/awesome-regex
- group: docs
  title: Regular Expression Library - Community Pattern Repository
  type: Documentation
  url: https://regexlib.com/
- group: docs
  title: Regular Expression - Wikipedia
  type: Documentation
  url: https://en.wikipedia.org/wiki/Regular_expression
- group: docs
  title: Regular Expression Pattern JSON Schema
  type: JSONSchema
  url: https://raw.githubusercontent.com/api-evangelist/regular-expressions/refs/heads/main/json-schema/regular-expressions-pattern-schema.json
- group: design
  title: Regular Expression Pattern JSON Structure
  type: JSONStructure
  url: https://raw.githubusercontent.com/api-evangelist/regular-expressions/refs/heads/main/json-structure/regular-expressions-pattern-structure.json
- group: design
  title: Regular Expressions JSON-LD Context
  type: JSONLD
  url: https://raw.githubusercontent.com/api-evangelist/regular-expressions/refs/heads/main/json-ld/regular-expressions-context.jsonld
- group: design
  title: Regular Expressions Vocabulary
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/regular-expressions/refs/heads/main/vocabulary/regular-expressions-vocabulary.yml
- group: build
  title: Email Pattern Example
  type: Examples
  url: https://raw.githubusercontent.com/api-evangelist/regular-expressions/refs/heads/main/examples/regular-expressions-email-pattern-example.json
created: '2025-01-01'
description: A sequence of characters that define a search pattern, commonly used for string matching, validation, and text manipulation across programming languages and data processing pipelines. Regular expressions are supported natively in virtually every programming language and are foundational to text processing, log analysis, data validation, and search tooling.
examples:
- key_count: 13
  name: Regular Expressions Email Pattern Example
  slug: regular-expressions-email-pattern-example
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/regular-expressions.png
json_schemas:
- name: Regular Expression Pattern
  property_count: 13
  slug: regular-expressions-pattern
json_structures:
- name: Regular Expressions Pattern Structure
  property_count: 0
  slug: regular-expressions-pattern-structure
jsonld:
- class_count: 5
  name: Regular Expressions Context
  property_count: 9
  slug: regular-expressions-context
layout: provider
modified: '2026-05-02'
name: Regular Expressions
nav: Providers
network: true
overview: 'Regular Expressions is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Pattern Matching, Programming, String Manipulation, Text Processing, and Validation.


  The Regular Expressions catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Regular Expressions'' developer surface includes documentation, code examples, and 12 more developer resources.'
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Regular Expressions — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: regular-expressions-jsonschema-spectral-rules
score:
  band: emerging
  composite: 12.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    base: 13.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.38
  coverage:
    artifact_dirs: 10
    catalog_earned: 38.3
    catalog_earned_first_party: 0.0
    catalog_gap: 76.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 9.8
    contract_quality: 20.5
    developer_ergonomics: 9.3
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 12.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/regular-expressions/regular-expressions-2026-06-20T192758.png
security:
- kind: domain-security
  name: Regular Expressions Domain Security
  slug: regular-expressions-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: regular-expressions
tags:
- Pattern Matching
- Programming
- String Manipulation
- Text Processing
- Validation
- Search
- Parsing
website: https://www.regular-expressions.info/
---
