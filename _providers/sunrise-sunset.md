---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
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
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 48.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Sunrise Sunset Agentic Access
  operation_count: 1
  slug: sunrise-sunset-agentic-access
  summary_line: 1 operation
api_count: 2
apis:
- baseURL: https://api.sunrise-sunset.org
  baseurl_source: declared
  description: The Sunrise Sunset.org API API from Sunrise Sunset, for sunrise sunset.org api.
  name: Sunrise Sunset Sunrise Sunset.org API
  slug: sunrise-sunset-sunrise-sunset-org-api-api
- baseURL: https://api.sunrise-sunset.org
  baseurl_source: declared
  conformant_ops: 0
  description: The Json API from Sunrise Sunset — 1 operation(s) for json.
  name: Sunrise Sunset JSON API
  slug: sunrise-sunset-json-api
artifact_total: 19
collections:
- collection_type: open
  name: Sunrise Sunset Json API
  slug: open-sunrise-sunset-json-api
common:
- group: agent
  href: https://artifacts.apis.io/sunrise-sunset/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/sunrise-sunset/finops/sunrise-sunset-finops.yml
  title: ''
  type: FinOps
  url: finops/sunrise-sunset-finops.yml
- group: operate
  href: https://artifacts.apis.io/sunrise-sunset/rate-limits/sunrise-sunset-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sunrise-sunset-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sunrise-sunset/plans/sunrise-sunset-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sunrise-sunset-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/sunrise-sunset/rules/sunrise-sunset-rules.yml
  title: ''
  type: Spectral
  url: rules/sunrise-sunset-rules.yml
- group: design
  href: https://artifacts.apis.io/sunrise-sunset/rules/sunrise-sunset-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/sunrise-sunset-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/sunrise-sunset/json-ld/sunrise-sunset-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sunrise-sunset-context.jsonld
- group: design
  href: https://artifacts.apis.io/sunrise-sunset/vocabulary/sunrise-sunset-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sunrise-sunset-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/sunrise-sunset/data-model/sunrise-sunset-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sunrise-sunset-data-model.yml
- group: operate
  href: https://artifacts.apis.io/sunrise-sunset/changelog/sunrise-sunset-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/sunrise-sunset-changelog.yml
- group: design
  href: https://artifacts.apis.io/sunrise-sunset/errors/sunrise-sunset-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sunrise-sunset-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sunrise-sunset/conformance/sunrise-sunset-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sunrise-sunset-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sunrise-sunset/llms/sunrise-sunset-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sunrise-sunset-llms.txt
- group: build
  href: https://artifacts.apis.io/sunrise-sunset/mcp/sunrise-sunset-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/sunrise-sunset-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/sunrise-sunset/mcp/sunrise-sunset-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/sunrise-sunset-mcp.yml
- group: other
  href: https://artifacts.apis.io/sunrise-sunset/hosts/sunrise-sunset-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sunrise-sunset-hosts.yml
- group: build
  href: https://artifacts.apis.io/sunrise-sunset/integrations/sunrise-sunset-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/sunrise-sunset-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/sunrise-sunset/vendors/sunrise-sunset-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sunrise-sunset-vendors.yml
- group: agent
  href: https://artifacts.apis.io/sunrise-sunset/agentic-access/sunrise-sunset-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sunrise-sunset-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/sunrise-sunset/security/sunrise-sunset-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sunrise-sunset-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sunrise-sunset.org/
- group: docs
  title: ''
  type: Documentation
  url: https://sunrise-sunset.org/api
- group: operate
  title: ''
  type: StatusPage
  url: https://apistatus.sunrise-sunset.org/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sunrise-sunset.org/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sunrise-sunset.org/privacy
- group: operate
  title: ''
  type: Contact
  url: https://sunrise-sunset.org/contact
- group: commercial
  href: https://artifacts.apis.io/sunrise-sunset/terms/sunrise-sunset-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sunrise-sunset-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sunrise-sunset/privacy/sunrise-sunset-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sunrise-sunset-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sunrise-sunset/eligibility/sunrise-sunset-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sunrise-sunset-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/sunrise-sunset/ai-preferences/sunrise-sunset-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/sunrise-sunset-ai-preferences.yml
- group: docs
  title: ''
  type: APIReference
  url: https://sunrise-sunset.org/api
- group: start
  title: ''
  type: GettingStarted
  url: https://sunrise-sunset.org/about
- group: operate
  title: ''
  type: Support
  url: https://sunrise-sunset.org/contact
- group: company
  title: ''
  type: Blog
  url: https://sunrise-sunset.org/articles
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/api-evangelist
- group: operate
  title: ''
  type: Roadmap
  url: https://apistatus.sunrise-sunset.org/
- group: commercial
  title: ''
  type: Pricing
  url: https://sunrise-sunset.org/
- group: start
  title: ''
  type: SignUp
  url: https://sunrise-sunset.org/api
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/api-evangelist/workspace/sunrise-sunset
created: '2026-06-13'
description: Sunrise Sunset offers a free, public REST API that returns sunrise, sunset, solar noon, day length, and various twilight times (civil, nautical, astronomical) for any geographic location and date. No authentication or API key is required; users simply provide latitude, longitude, and optionally a date to the endpoint https://api.sunrise-sunset.org/json. The service is intended for developers, hobbyists, and anyone needing reliable solar timing data for applications such as weather dashboards, photography planning, or astronomical calculations. Attribution to sunrise-sunset.org is required per the terms of service.
examples:
- key_count: 4
  name: Get Solar Times Formatted
  slug: get-solar-times-formatted
- key_count: 4
  name: Get Solar Times Iso8601
  slug: get-solar-times-iso8601
finops:
- has_sources: false
  method: generated
  name: Sunrise Sunset Finops
  primary_unit: ''
  service_category: ''
  slug: sunrise-sunset-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sunrise-sunset.png
json_schemas:
- name: SolarTimesResponse
  property_count: 3
  slug: solar-times-response
- name: V1Response
  property_count: 3
  slug: sunrise-sunset-v1-response
- name: V2Day
  property_count: 27
  slug: sunrise-sunset-v2-day
- name: V2Range
  property_count: 4
  slug: sunrise-sunset-v2-range
jsonld:
- class_count: 2
  name: Sunrise Sunset Context
  property_count: 16
  slug: sunrise-sunset-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.sunrise-sunset.org over HTTP; 2 tools listed.
  name: Sunrise Sunset MCP Server
  slug: sunrise-sunset
modified: '2026-06-13'
name: Sunrise Sunset
nav: Providers
network: true
overview: 'Sunrise Sunset publishes 2 API contracts indexed on the [APIs.io](https://apis.io/) network: Sunrise Sunset.org API and JSON API. Tagged areas include Sunrise, Sunset, Solar, Astronomy, and Twilight.


  The Sunrise Sunset catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Sunrise Sunset''s developer surface includes changelog, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 32 more developer resources.'
plans:
- name: Sunrise Sunset Plans Pricing
  plan_count: 1
  slug: sunrise-sunset-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 1
  name: Sunrise Sunset Rate Limits
  slug: sunrise-sunset-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Sunrise Sunset — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: sunrise-sunset-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Sunrise Sunset API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: sunrise-sunset-rules
score:
  band: strong
  composite: 54.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 55.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.76
  coverage:
    artifact_dirs: 34
    catalog_earned: 67.0
    catalog_earned_first_party: 0.0
    catalog_gap: 48.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 31.8
    contract_quality: 74.4
    developer_ergonomics: 41.3
    discoverability: 81.7
    operational_transparency: 42.9
  previous_composite: 54.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 2
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/sunrise-sunset/sunrise-sunset-2026-06-20T194659.png
security:
- kind: domain-security
  name: Sunrise Sunset Domain Security
  slug: sunrise-sunset-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: get-sun-times
  slug: sunrise-sunset-get-sun-times
  url: https://artifacts.apis.io/sunrise-sunset/skills/sunrise-sunset-get-sun-times.md
slug: sunrise-sunset
tags:
- Sunrise
- Sunset
- Solar
- Astronomy
- Twilight
- Weather
- Geolocation
- Free
- Public APIs
website: https://sunrise-sunset.org/
---
