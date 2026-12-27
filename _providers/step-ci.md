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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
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
  score: 3.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Step CI is an open source API Quality Assurance framework that is language-agnostic and configured using YAML, JSON, or JavaScript. It supports REST, GraphQL, gRPC, tRPC, and SOAP, enabling tests acro
  name: Step CI
  slug: step-ci
artifact_total: 11
common:
- group: design
  href: https://artifacts.apis.io/step-ci/rules/step-ci-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/step-ci-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/step-ci/json-ld/step-ci-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/step-ci-context.jsonld
- group: design
  href: https://artifacts.apis.io/step-ci/vocabulary/step-ci-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/step-ci-vocabulary.yml
- group: auth
  href: https://artifacts.apis.io/step-ci/authentication/step-ci-authentication.yml
  title: ''
  type: Authentication
  url: authentication/step-ci-authentication.yml
- group: other
  href: https://artifacts.apis.io/step-ci/hosts/step-ci-hosts.yml
  title: ''
  type: Hosts
  url: hosts/step-ci-hosts.yml
- group: other
  href: https://artifacts.apis.io/step-ci/vendors/step-ci-vendors.yml
  title: ''
  type: Vendors
  url: vendors/step-ci-vendors.yml
- group: build
  href: https://artifacts.apis.io/step-ci/packages/step-ci-packages.yml
  title: ''
  type: SDKs
  url: packages/step-ci-packages.yml
- group: build
  href: https://artifacts.apis.io/step-ci/packages/step-ci-packages.yml
  title: ''
  type: Packages
  url: packages/step-ci-packages.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://docs.stepci.com/legal/privacy.html
- group: docs
  title: ''
  type: APIReference
  url: https://docs.stepci.com/reference/cli.html
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.stepci.com/guides/getting-started.html
- group: commercial
  href: https://artifacts.apis.io/step-ci/plans/step-ci-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/step-ci-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/step-ci/rate-limits/step-ci-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/step-ci-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/step-ci/finops/step-ci-finops.yml
  title: ''
  type: FinOps
  url: finops/step-ci-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/stepci/stepci/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/stepci/stepci/releases
- group: commercial
  title: MPL-2.0
  type: License
  url: https://github.com/stepci/stepci/blob/main/LICENSE
- group: auth
  href: https://artifacts.apis.io/step-ci/security/step-ci-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/step-ci-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://stepci.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.stepci.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/stepci
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/KqJJzJ3BTu
- group: build
  title: ''
  type: npm
  url: https://www.npmjs.com/package/stepci
coverage:
  checked: '2026-12-11'
  detail: Documentation is rendered via JavaScript and no machine‑readable OpenAPI spec was found.
  evidence:
  - status: 200
    url: https://stepci.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-03-25'
description: Step CI is an open‑source, self‑hosted API testing and monitoring framework that enables developers to define automated test workflows using simple YAML, JSON, or JavaScript configurations. It supports a wide range of protocols including REST, GraphQL, gRPC, tRPC, and SOAP, and provides built‑in features for load testing, security validation, contract testing against OpenAPI schemas, and performance monitoring. Step CI integrates with major CI/CD platforms such as GitHub Actions, GitLab CI, CircleCI, Jenkins, Azure Pipelines and AWS CodeBuild, allowing continuous API quality assurance throughout the development lifecycle. The project is licensed under MPL‑2.0 and maintained by an active open‑source community.
examples:
- key_count: 4
  name: Step CI Rest Workflow Example
  slug: step-ci-rest-workflow-example
finops:
- has_sources: false
  method: generated
  name: Step CI Finops
  primary_unit: request
  service_category: API
  slug: step-ci-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/step-ci.png
json_schemas:
- name: Step CI Workflow
  property_count: 8
  slug: step-ci-workflow
json_structures:
- name: Step CI Workflow Structure
  property_count: 0
  slug: step-ci-workflow-structure
jsonld:
- class_count: 18
  name: Step Ci Context
  property_count: 3
  slug: step-ci-context
layout: provider
modified: '2026-05-02'
name: Step CI
nav: Providers
network: true
overview: 'Step CI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include API Testing, Functional Testing, Testing, CI/CD, and Quality Assurance.


  The Step CI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Step CI''s developer surface includes authentication, API reference, getting-started guide, documentation, and 19 more developer resources.'
plans:
- name: Step CI Plans Pricing
  plan_count: 3
  slug: step-ci-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 5
  name: Step CI Rate Limits
  slug: step-ci-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Step CI — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: step-ci-jsonschema-spectral-rules
score:
  band: thin
  composite: 28.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 15.1
      score: 18.1
      weight: 0.15
    - against: base
      contribution: -0.33
      facet: open_source
      score: 25.0
      weight: 0.1
    base: 28.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.45
  coverage:
    artifact_dirs: 21
    catalog_earned: 53.8
    catalog_earned_first_party: 0.0
    catalog_gap: 61.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 14.9
    contract_governance: 23.5
    contract_quality: 12.7
    developer_ergonomics: 51.2
    discoverability: 57.1
    operational_transparency: 26.2
  open_source:
    applies: true
    score: 25.0
  previous_composite: 28.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/step-ci/step-ci-2026-06-20T194539.png
security:
- kind: authentication
  name: Step CI Authentication
  slug: step-ci-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Step CI Domain Security
  slug: step-ci-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: step-ci
tags:
- API Testing
- Functional Testing
- Testing
- CI/CD
- Quality Assurance
- Automation
- Open Source
website: https://stepci.com
---
