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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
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
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: The Odds API Agentic Access
  operation_count: 10
  slug: the-odds-api-agentic-access
  summary_line: 10 operations
api_count: 1
apis:
- baseURL: https://api.the-odds-api.com/v4
  baseurl_source: declared
  description: Event listings without odds.
  name: The Odds API Events API
  slug: the-odds-api-events-api
- baseURL: https://api.the-odds-api.com/v4
  baseurl_source: declared
  description: Historical odds and event snapshots.
  name: The Odds API Historical API
  slug: the-odds-api-historical-api
- baseURL: https://api.the-odds-api.com/v4
  baseurl_source: declared
  description: Current odds from bookmakers.
  name: The Odds API Odds API
  slug: the-odds-api-odds-api
- baseURL: https://api.the-odds-api.com/v4
  baseurl_source: declared
  description: Teams and players in a sport.
  name: The Odds API Participants API
  slug: the-odds-api-participants-api
- baseURL: https://api.the-odds-api.com/v4
  baseurl_source: declared
  description: Live and recent game scores.
  name: The Odds API Scores API
  slug: the-odds-api-scores-api
- baseURL: https://api.the-odds-api.com/v4
  baseurl_source: declared
  description: Available sports and their keys.
  name: The Odds API Sports API
  slug: the-odds-api-sports-api
- baseURL: https://api.the-odds-api.com
  baseurl_source: declared
  description: Historical events and bookmaker odds as they appeared at a specified point in time. Historical snapshots for featured markets are available from June 2020, at 10 minute intervals until Sep 2022, and a
  name: The Odds API historical events API
  slug: the-odds-api-historical-events-api
artifact_total: 35
collections:
- collection_type: open
  name: The Odds Events API
  slug: open-the-odds-api-events-api
- collection_type: open
  name: The Odds Events Historical API
  slug: open-the-odds-api-historical-api
- collection_type: open
  name: The Events Odds API
  slug: open-the-odds-api-odds-api
- collection_type: open
  name: The Odds Events Participants API
  slug: open-the-odds-api-participants-api
- collection_type: open
  name: The Odds Events Scores API
  slug: open-the-odds-api-scores-api
- collection_type: open
  name: The Odds Events Sports API
  slug: open-the-odds-api-sports-api
- collection_type: open
  name: The Odds API
  slug: open-the-odds-api
common:
- group: agent
  href: https://artifacts.apis.io/the-odds-api/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/the-odds-api/rules/the-odds-api-rules.yml
  title: ''
  type: Spectral
  url: rules/the-odds-api-rules.yml
- group: design
  href: https://artifacts.apis.io/the-odds-api/rules/the-odds-api-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/the-odds-api-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/the-odds-api/json-ld/the-odds-api-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/the-odds-api-context.jsonld
- group: design
  href: https://artifacts.apis.io/the-odds-api/data-model/the-odds-api-data-model.yml
  title: ''
  type: DataModel
  url: data-model/the-odds-api-data-model.yml
- group: design
  href: https://artifacts.apis.io/the-odds-api/errors/the-odds-api-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/the-odds-api-problem-types.yml
- group: design
  href: https://artifacts.apis.io/the-odds-api/conformance/the-odds-api-conformance.yml
  title: ''
  type: Conformance
  url: conformance/the-odds-api-conformance.yml
- group: agent
  href: https://artifacts.apis.io/the-odds-api/llms/the-odds-api-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/the-odds-api-llms.txt
- group: other
  href: https://artifacts.apis.io/the-odds-api/hosts/the-odds-api-hosts.yml
  title: ''
  type: Hosts
  url: hosts/the-odds-api-hosts.yml
- group: build
  href: https://artifacts.apis.io/the-odds-api/integrations/the-odds-api-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/the-odds-api-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/the-odds-api/vendors/the-odds-api-vendors.yml
  title: ''
  type: Vendors
  url: vendors/the-odds-api-vendors.yml
- group: build
  href: https://artifacts.apis.io/the-odds-api/packages/the-odds-api-packages.yml
  title: ''
  type: SDKs
  url: packages/the-odds-api-packages.yml
- group: build
  href: https://artifacts.apis.io/the-odds-api/packages/the-odds-api-packages.yml
  title: ''
  type: Packages
  url: packages/the-odds-api-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://the-odds-api.com/terms-and-conditions.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://the-odds-api.com/privacy.html
- group: operate
  title: ''
  type: ChangeLog
  url: https://the-odds-api.com/releases/game-id.html
- group: docs
  title: ''
  type: APIReference
  url: https://the-odds-api.com/api-reference/v4/
- group: agent
  href: https://artifacts.apis.io/the-odds-api/agentic-access/the-odds-api-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/the-odds-api-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/the-odds-api/security/the-odds-api-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/the-odds-api-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/the-odds-api/authentication/the-odds-api-authentication.yml
  title: ''
  type: Authentication
  url: authentication/the-odds-api-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/the-odds-api
- group: company
  title: ''
  type: Website
  url: https://the-odds-api.com/
- group: docs
  title: ''
  type: Documentation
  url: https://the-odds-api.com/liveapi/guides/v4/
- group: start
  title: ''
  type: Signup
  url: https://the-odds-api.com/#get-access
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/the-odds-api
- group: operate
  title: ''
  type: StatusPage
  url: https://status.the-odds-api.com/
- group: commercial
  href: https://artifacts.apis.io/the-odds-api/plans/the-odds-api-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/the-odds-api-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/the-odds-api/rate-limits/the-odds-api-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/the-odds-api-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/the-odds-api/finops/the-odds-api-finops.yml
  title: ''
  type: FinOps
  url: finops/the-odds-api-finops.yml
- group: design
  href: https://artifacts.apis.io/the-odds-api/rules/the-odds-api-rules.yml
  title: ''
  type: SpectralRuleset
  url: rules/the-odds-api-rules.yml
- group: docs
  href: https://artifacts.apis.io/the-odds-api/json-schema/the-odds-api-event-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/the-odds-api-event-schema.json
- group: design
  href: https://artifacts.apis.io/the-odds-api/json-ld/the-odds-api-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/the-odds-api-context.jsonld
- group: design
  href: https://artifacts.apis.io/the-odds-api/vocabulary/the-odds-api-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/the-odds-api-vocabulary.yml
created: '2025-02-08'
description: The Odds API provides sports betting odds from over 40 major bookmakers worldwide. Access current and historical odds for head-to-head, spreads, totals, and outrights markets across 100+ sports. Endpoints cover live scores, event listings, participants, and historical odds snapshots dating back to June 2020. Quota is consumed per request based on the number of regions and markets requested. All requests require an API key.
examples:
- key_count: 3
  name: The Odds API Get Odds Example
  slug: the-odds-api-get-odds-example
finops:
- has_sources: false
  method: generated
  name: The Odds API Finops
  primary_unit: request
  service_category: API
  slug: the-odds-api-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/the-odds-api.png
json_schemas:
- name: AwayRotation
  property_count: 0
  slug: the-odds-api-away-rotation
- name: AwayTeam
  property_count: 0
  slug: the-odds-api-away-team
- name: CommenceTime
  property_count: 0
  slug: the-odds-api-commence-time
- name: The Odds API Event
  property_count: 7
  slug: the-odds-api-event
- name: HomeRotation
  property_count: 0
  slug: the-odds-api-home-rotation
- name: HomeTeam
  property_count: 0
  slug: the-odds-api-home-team
- name: Outcome
  property_count: 8
  slug: the-odds-api-outcome
- name: ScoreModel
  property_count: 2
  slug: the-odds-api-score-model
- name: SportTitle
  property_count: 0
  slug: the-odds-api-sport-title
json_structures:
- name: The Odds API Event Structure
  property_count: 0
  slug: the-odds-api-event-structure
jsonld:
- class_count: 24
  name: The Odds Api Context
  property_count: 5
  slug: the-odds-api-context
layout: provider
modified: '2026-05-25'
name: The Odds API
nav: Providers
network: true
overview: 'The Odds API publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Events API, Historical API, Odds API, and 4 more. Tagged areas include Betting, Odds, Sports, Scores, and Historical Data.


  The The Odds API catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  The Odds API''s developer surface includes changelog, API reference, authentication, documentation, signup flow, and 28 more developer resources.'
plans:
- name: The Odds API Plans Pricing
  plan_count: 3
  slug: the-odds-api-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 5
  name: The Odds API Rate Limits
  slug: the-odds-api-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: The Odds API — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: the-odds-api-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: The Odds API API Rules
  rule_count: 10
  severity_counts:
    error: 3
    hint: 1
    info: 0
    warn: 6
  slug: the-odds-api-rules
score:
  band: developing
  composite: 50.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.59
      facet: regulatory
      mean: 15.1
      score: 19.0
      weight: 0.15
    base: 50.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.77
  coverage:
    artifact_dirs: 31
    catalog_earned: 69.0
    catalog_earned_first_party: 0.0
    catalog_gap: 46.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 34.0
    contract_governance: 31.8
    contract_quality: 65.7
    developer_ergonomics: 52.8
    discoverability: 73.2
    operational_transparency: 40.5
  previous_composite: 50.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/the-odds-api/the-odds-api-2026-06-20T195231.png
security:
- kind: authentication
  name: The Odds API Authentication
  slug: the-odds-api-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: The Odds API Domain Security
  slug: the-odds-api-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: get-sports
  slug: the-odds-api-get-sports
  url: https://artifacts.apis.io/the-odds-api/skills/the-odds-api-get-sports.md
slug: the-odds-api
tags:
- Betting
- Odds
- Sports
- Scores
- Historical Data
website: https://the-odds-api.com/
---
