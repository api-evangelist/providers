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
    openapi_examples: documented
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
  score: 1.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: The Smithy Interface Definition Language (IDL) is a specification for defining API models using shapes and traits. Models can be written in the Smithy IDL syntax or the JSON AST representation. Smithy
  name: Smithy IDL
  slug: smithy-idl
- description: The Smithy CLI is a command-line tool for building, validating, diffing, and transforming Smithy models. It can generate JSON AST representations, run model validation, perform backwards-compatibility
  name: Smithy CLI
  slug: smithy-cli
artifact_total: 13
common:
- group: commercial
  href: https://artifacts.apis.io/smithy/plans/smithy-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/smithy-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/smithy/rate-limits/smithy-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/smithy-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/smithy/finops/smithy-finops.yml
  title: ''
  type: FinOps
  url: finops/smithy-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/smithy-lang/smithy/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/smithy-lang/smithy/releases
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/smithy-lang/smithy/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/smithy-lang/smithy/blob/main/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/smithy-lang/smithy/blob/main/LICENSE
- group: auth
  href: https://artifacts.apis.io/smithy/security/smithy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/smithy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://smithy.io
- group: docs
  title: ''
  type: Documentation
  url: https://smithy.io/2.0/
- group: docs
  title: ''
  type: Specification
  url: https://smithy.io/2.0/spec/
- group: start
  title: ''
  type: GettingStarted
  url: https://smithy.io/2.0/quickstart.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/smithy-lang
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/smithy-lang/smithy
- group: build
  title: ''
  type: Examples
  url: https://github.com/smithy-lang/smithy-examples
- group: other
  title: ''
  type: Awesome List
  url: https://github.com/smithy-lang/awesome-smithy
- group: other
  title: ''
  type: AWS API Models
  url: https://github.com/aws/api-models-aws
- group: company
  title: ''
  type: Blog
  url: https://aws.amazon.com/blogs/developer/tag/smithy/
- group: commercial
  href: https://artifacts.apis.io/smithy/terms/smithy-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/smithy-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/smithy/data-license/smithy-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/smithy-data-license.yml
created: '2026-03-25'
description: Smithy is an open source, protocol-agnostic interface definition language (IDL) and toolchain developed at AWS for defining, validating, and generating API clients, servers, and documentation for any programming language. It powers the AWS SDK code generation pipeline and supports protocol-agnostic API modeling with traits, validators, and code generators. Smithy IDL 2.0 is the current stable version.
examples:
- key_count: 4
  name: Smithy Simple Service Example
  slug: smithy-simple-service-example
finops:
- has_sources: false
  method: generated
  name: Smithy Finops
  primary_unit: request
  service_category: API
  slug: smithy-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/smithy.png
json_schemas:
- name: Smithy Model (JSON AST)
  property_count: 3
  slug: smithy-model
- name: Smithy Shape
  property_count: 12
  slug: smithy-shape
json_structures:
- name: Smithy Model Structure
  property_count: 0
  slug: smithy-model-structure
jsonld:
- class_count: 26
  name: Smithy Context
  property_count: 0
  slug: smithy-context
layout: provider
modified: '2026-05-02'
name: Smithy
nav: Providers
network: true
overview: 'Smithy is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Amazon Web Services, Code Generation, IDL, SDK, and API Design.


  The Smithy catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Smithy''s developer surface includes documentation, getting-started guide, code examples, engineering blog, and 17 more developer resources.'
plans:
- name: Smithy Plans Pricing
  plan_count: 3
  slug: smithy-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 5
  name: Smithy Rate Limits
  slug: smithy-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Smithy — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: smithy-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 46
  extends:
  - spectral:oas
  name: Smithy API Rules
  rule_count: 5
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 3
  slug: smithy-rules
score:
  band: emerging
  composite: 25.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.58
      facet: regulatory
      mean: 15.1
      score: 4.6
      weight: 0.15
    - against: base
      contribution: 4.19
      facet: open_source
      score: 65.0
      weight: 0.1
    base: 23.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.71
  coverage:
    artifact_dirs: 16
    catalog_earned: 50.5
    catalog_earned_first_party: 0.0
    catalog_gap: 64.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 13.6
    contract_quality: 20.5
    developer_ergonomics: 23.3
    discoverability: 57.1
    operational_transparency: 26.2
  open_source:
    applies: true
    score: 65.0
  previous_composite: 25.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/smithy/smithy-2026-06-20T194054.png
security:
- kind: domain-security
  name: Smithy Domain Security
  slug: smithy-domain-security
  summary_line: TLSv1.3
slug: smithy
tags:
- Amazon Web Services
- Code Generation
- IDL
- SDK
- API Design
- Interface Definition Language
- Toolchain
website: https://smithy.io
---
