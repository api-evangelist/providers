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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-11-28'
api_count: 1
apis:
- description: Step CI is an open source API Quality Assurance framework that is language-agnostic and configured using YAML, JSON, or JavaScript. It supports REST, GraphQL, gRPC, tRPC, and SOAP, enabling tests acro
  name: Step CI
  slug: step-ci
artifact_total: 10
common:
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
  title: ''
  type: License
  url: https://github.com/stepci/stepci/blob/main/LICENSE
- group: auth
  href: https://artifacts.apis.io/step-ci/security/step-ci-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/step-ci-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/step-ci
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
created: '2026-03-25'
description: Step CI is an open source API testing and monitoring framework that uses YAML-based workflows to define and run automated API test scenarios. It supports REST, GraphQL, gRPC, tRPC, and SOAP protocols in a single unified testing framework. Step CI is language-agnostic, self-hosted, and integrates with all major CI/CD platforms.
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


  Step CI''s developer surface includes documentation and 12 more developer resources.'
plans:
- name: Step CI Plans Pricing
  plan_count: 3
  slug: step-ci-plans-pricing
random_paper: 17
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
  band: emerging
  composite: 16.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.53
      facet: regulatory
      mean: 15.1
      score: 4.9
      weight: 0.15
    - against: base
      contribution: 0.74
      facet: open_source
      score: 25.0
      weight: 0.1
    base: 17.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.82
  coverage:
    artifact_dirs: 13
    catalog_earned: 49.3
    catalog_earned_first_party: 0.0
    catalog_gap: 65.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 9.8
    contract_quality: 12.7
    developer_ergonomics: 14.3
    discoverability: 57.1
    operational_transparency: 26.2
  open_source:
    applies: true
    score: 25.0
  previous_composite: 16.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.9
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/step-ci/step-ci-2026-06-20T194539.png
security:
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
