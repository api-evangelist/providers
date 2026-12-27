---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source: []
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 7
common:
- group: other
  title: Lennar
  type: ParentCompany
  url: https://apis.io/providers/lennar/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/the-ryland-group
- group: company
  title: ''
  type: Website
  url: https://www.ryland-group.com
- group: company
  title: ''
  type: About
  url: https://en.wikipedia.org/wiki/Ryland_Group
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/ryland-group/refs/heads/main/vocabulary/ryland-group-vocabulary.yml
- group: design
  title: ''
  type: JSONLDContext
  url: https://raw.githubusercontent.com/api-evangelist/ryland-group/refs/heads/main/json-ld/ryland-group-context.jsonld
- group: docs
  title: ''
  type: JSONSchema
  url: https://raw.githubusercontent.com/api-evangelist/ryland-group/refs/heads/main/json-schema/ryland-home-schema.json
- group: docs
  title: ''
  type: JSONSchema
  url: https://raw.githubusercontent.com/api-evangelist/ryland-group/refs/heads/main/json-schema/ryland-mortgage-schema.json
created: '2026-03-24'
description: The Ryland Group was one of the largest U.S. homebuilders and a leading mortgage finance company before merging with Standard Pacific Corp in October 2015 to form CalAtlantic Group, Inc., which was subsequently acquired by Lennar in 2018. During its operation, Ryland Homes built homes across 17 states and provided financial services including consumer mortgage loans, title, and escrow services. The company's technology stack included Akamai, Amazon CloudFront, ASP.NET, Fiserv for financial services, and Microsoft Dynamics for CRM and ERP.
examples:
- key_count: 14
  name: Ryland Home Example
  slug: ryland-home-example
- key_count: 11
  name: Ryland Mortgage Example
  slug: ryland-mortgage-example
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ryland-group.png
json_schemas:
- name: Ryland Home
  property_count: 14
  slug: ryland-home
- name: Ryland Mortgage
  property_count: 11
  slug: ryland-mortgage
json_structures:
- name: Ryland Home Structure
  property_count: 0
  slug: ryland-home-structure
jsonld:
- class_count: 0
  name: Ryland Group Context
  property_count: 13
  slug: ryland-group-context
layout: provider
modified: '2026-05-02'
name: Ryland Group
nav: Providers
network: true
overview: 'Ryland Group is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Financial Services, Homebuilder, Mortgage, and Real Estate.


  The Ryland Group catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.'
press:
- date: ''
  title: The Ryland Group 2026 Company Profile
  url: https://pitchbook.com/profiles/company/40361-95
- date: ''
  title: Standard Pacific, Ryland Group to create 4th largest U.S. ...
  url: https://www.constructiondive.com/news/standard-pacific-ryland-group-to-create-4th-largest-us-homebuilder-with/400754/
- date: ''
  title: Ryland Group Inc.
  url: https://www.nytimes.com/topic/company/ryland-group-inc
- date: ''
  title: Ryland Group 'BBB-' Credit Rating Affirmed; Outlook Is Stable
  url: https://www.spglobal.com/ratings/en/regulatory/article/-/view/type/HTML/id/554035
- date: ''
  title: Ryland/Standard Pacific merger complete as trading ...
  url: https://www.constructiondive.com/news/rylandstandard-pacific-merger-complete-as-trading-begins-for-new-calatlant/406642/
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Ryland Group — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: ryland-group-jsonschema-spectral-rules
score:
  band: minimal
  composite: 8.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.53
      facet: regulatory
      mean: 15.1
      score: 4.9
      weight: 0.15
    base: 9.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.4
  coverage:
    artifact_dirs: 11
    catalog_earned: 37.8
    catalog_earned_first_party: 0.0
    catalog_gap: 77.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 23.5
    contract_quality: 12.7
    developer_ergonomics: 0.0
    discoverability: 39.3
    operational_transparency: 0.0
  previous_composite: 8.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
slug: ryland-group
tags:
- Financial Services
- Homebuilder
- Mortgage
- Real Estate
website: https://www.ryland-group.com
---
