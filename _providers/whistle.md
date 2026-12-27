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
api_count: 1
apis:
- description: Whistle is a cross-platform HTTP, HTTPS, HTTP/2, WebSocket, and TCP debugging proxy tool. It lets developers intercept, inspect, and modify network traffic using a rule-based configuration system. Fea
  name: Whistle
  slug: whistle
artifact_total: 11
common:
- group: commercial
  href: https://artifacts.apis.io/whistle/plans/whistle-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/whistle-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/whistle/rate-limits/whistle-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/whistle-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/whistle/finops/whistle-finops.yml
  title: ''
  type: FinOps
  url: finops/whistle-finops.yml
- group: auth
  href: https://artifacts.apis.io/whistle/security/whistle-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/whistle-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/whistle-labs
- group: company
  title: ''
  type: Website
  url: https://wproxy.org/whistle/
- group: docs
  title: ''
  type: Documentation
  url: https://wproxy.org/en/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://wproxy.org/en/docs/getting-started.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/avwo
- group: build
  title: ''
  type: GitHub
  url: https://github.com/avwo/whistle
- group: build
  title: ''
  type: NPM
  url: https://www.npmjs.com/package/whistle
- group: build
  title: ''
  type: DesktopClient
  url: https://github.com/avwo/whistle-client
- group: build
  title: ''
  type: ChromeExtension
  url: https://github.com/avwo/whistle-for-chrome
- group: build
  title: ''
  type: PluginScaffolding
  url: https://github.com/avwo/lack
created: '2026-03-27'
description: Whistle is a cross-platform HTTP, HTTPS, HTTP/2, WebSocket, and TCP debugging proxy built on Node.js. It enables developers to inspect, intercept, modify, and replay network traffic through a rule-based configuration system with a built-in web UI.
examples:
- key_count: 3
  name: Whistle Rule Example
  slug: whistle-rule-example
finops:
- has_sources: false
  method: generated
  name: Whistle Finops
  primary_unit: request
  service_category: API
  slug: whistle-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/whistle.png
json_schemas:
- name: Whistle Plugin
  property_count: 6
  slug: whistle-plugin
- name: Whistle Rule
  property_count: 4
  slug: whistle-rule
json_structures:
- name: Whistle Rule Structure
  property_count: 3
  slug: whistle-rule-structure
jsonld:
- class_count: 9
  name: Whistle Context
  property_count: 15
  slug: whistle-context
layout: provider
modified: '2026-05-03'
name: Whistle
nav: Providers
network: true
overview: 'Whistle is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Debugging Proxy, Proxy, Network Debugging, HTTP, and WebSocket.


  The Whistle catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Whistle''s developer surface includes documentation, getting-started guide, GitHub presence, and 11 more developer resources.'
plans:
- name: Whistle Plans Pricing
  plan_count: 3
  slug: whistle-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 5
  name: Whistle Rate Limits
  slug: whistle-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Whistle — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: whistle-jsonschema-spectral-rules
score:
  band: emerging
  composite: 22.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.58
      facet: regulatory
      mean: 15.1
      score: 4.6
      weight: 0.15
    base: 24.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.91
  coverage:
    artifact_dirs: 13
    catalog_earned: 61.3
    catalog_earned_first_party: 0.0
    catalog_gap: 53.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 9.8
    contract_quality: 39.5
    developer_ergonomics: 20.9
    discoverability: 64.3
    operational_transparency: 11.9
  previous_composite: 22.9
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
screenshot: https://apis.io/screenshots/whistle/whistle-2026-06-20T201441.png
security:
- kind: domain-security
  name: Whistle Domain Security
  slug: whistle-domain-security
  summary_line: TLSv1.3
slug: whistle
tags:
- Debugging Proxy
- Proxy
- Network Debugging
- HTTP
- WebSocket
- Developer Tools
website: https://wproxy.org/whistle/
---
