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
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: most
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Fluentd Agentic Access
  operation_count: 2
  slug: fluentd-agentic-access
  summary_line: 2 operations · 2 acting
api_count: 1
apis:
- description: The Fluentd Plugin API allows developers to write custom input, output, filter, parser, formatter, and buffer plugins in Ruby. Plugins are distributed as RubyGems and integrate with Fluentd's plugin m
  name: Fluentd Plugin API
  slug: fluentd-plugin-api
- description: The Fluentd Forward Protocol is a binary protocol used to transport event streams between Fluentd nodes and compatible agents over TCP. It supports multiple transport modes including Message, Forward,
  name: Fluentd Forward Protocol
  slug: fluentd-forward-protocol
- baseURL: http://localhost:8888
  baseurl_source: spec
  description: Operations for posting log events and records to Fluentd via HTTP.
  name: Fluentd Events API
  slug: fluentd-events-api
artifact_total: 15
asyncapis:
- description: The Fluentd Forward Protocol is a binary MessagePack-based protocol used to transport event streams between Fluentd nodes, Fluent Bit agents, and compatible forwarders over TCP or TLS. It supports mul
  name: Fluentd Forward Protocol
  slug: fluentd-forward-protocol-asyncapi
collections:
- collection_type: open
  name: Fluentd HTTP Input Events API
  slug: open-fluentd-events-api
- collection_type: open
  name: Fluentd HTTP Input API
  slug: open-fluentd-http-input
common:
- group: commercial
  href: https://artifacts.apis.io/fluentd/plans/fluentd-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fluentd-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/fluentd/rate-limits/fluentd-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fluentd-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/fluentd/finops/fluentd-finops.yml
  title: ''
  type: FinOps
  url: finops/fluentd-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/fluent/fluentd/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/fluent/fluentd/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/fluent/fluentd/blob/master/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/fluent/fluentd/blob/master/code-of-conduct.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/fluent/fluentd/blob/master/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/fluent/fluentd/blob/master/LICENSE
- group: agent
  href: https://artifacts.apis.io/fluentd/agentic-access/fluentd-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fluentd-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/fluentd/security/fluentd-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fluentd-domain-security.yml
- group: docs
  href: https://artifacts.apis.io/fluentd/json-schema/fluentd-log-event-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/fluentd-log-event-schema.json
- group: design
  href: https://artifacts.apis.io/fluentd/json-ld/fluentd-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fluentd-context.jsonld
- group: company
  title: ''
  type: Website
  url: https://www.fluentd.org/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.fluentd.org/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.fluentd.org/quickstart
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/fluent
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/fluent/fluentd
- group: company
  title: ''
  type: Blog
  url: https://www.fluentd.org/blog/
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/fluent/fluentd/blob/master/CHANGELOG.md
- group: operate
  title: ''
  type: Community
  url: https://www.fluentd.org/community/
- group: operate
  title: ''
  type: Support
  url: https://docs.fluentd.org/quickstart/support
- group: operate
  title: ''
  type: Slack
  url: https://slack.fluentd.org/
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.fluentd.org/llms.txt
- group: commercial
  href: https://artifacts.apis.io/fluentd/terms/fluentd-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/fluentd-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/fluentd/data-license/fluentd-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/fluentd-data-license.yml
created: '2025-01-01'
description: Open source data collector for unified logging layer that allows you to unify data collection and consumption for better use and understanding of data.
finops:
- has_sources: false
  method: generated
  name: Fluentd Finops
  primary_unit: request
  service_category: API
  slug: fluentd-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fluentd.png
json_schemas:
- name: Fluentd Log Event
  property_count: 3
  slug: fluentd-log-event
jsonld:
- class_count: 0
  name: Fluentd Context
  property_count: 7
  slug: fluentd-context
layout: provider
modified: '2026-05-19'
name: Fluentd
nav: Providers
network: true
overview: 'Fluentd publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Forward Protocol, Events API, and 1 more. Tagged areas include Data Collection, Logging, and Open Source.


  The Fluentd catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Fluentd''s developer surface includes documentation, getting-started guide, engineering blog, changelog, support, and 21 more developer resources.'
plans:
- name: Fluentd Plans Pricing
  plan_count: 3
  slug: fluentd-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 5
  name: Fluentd Rate Limits
  slug: fluentd-rate-limits
rules:
- authorship: generated
  effective_rule_count: 32
  extends:
  - spectral:asyncapi
  name: Fluentd — asyncapi rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 0
    warn: 5
  slug: fluentd-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Fluentd — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: fluentd-jsonschema-spectral-rules
score:
  band: developing
  composite: 39.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    - against: base
      contribution: 5.78
      facet: open_source
      score: 92.8
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.46
  coverage:
    artifact_dirs: 21
    catalog_earned: 37.5
    catalog_earned_first_party: 0.0
    catalog_gap: 77.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 12.8
    contract_governance: 13.6
    contract_quality: 58.0
    developer_ergonomics: 34.9
    discoverability: 46.4
    operational_transparency: 35.7
  open_source:
    applies: true
    score: 92.8
  previous_composite: 39.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 1
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/fluentd/fluentd-2026-06-20T181334.png
security:
- kind: domain-security
  name: Fluentd Domain Security
  slug: fluentd-domain-security
  summary_line: TLSv1.3 · HSTS
slug: fluentd
tags:
- Data Collection
- Logging
- Open Source
website: https://www.fluentd.org/
---
