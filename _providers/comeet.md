---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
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
  score: 21.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Comeet Agentic Access
  operation_count: 2
  slug: comeet-agentic-access
  summary_line: 2 operations
api_count: 1
apis:
- description: The Recruiting API is a partner-scoped REST API for building on top of Spark Hire Recruit (Comeet). It supports listing companies, positions, candidates, and pipeline events, and is the underlying int
  name: Comeet Recruiting API
  slug: comeet-recruiting-api
- description: The Hires API captures new-hire data from Comeet and pushes employee profile information into downstream HRIS, onboarding, and provisioning systems. It is typically used to trigger an onboarding workf
  name: Comeet Hires API
  slug: comeet-hires-api
- baseURL: https://www.comeet.co/careers-api/2.0
  baseurl_source: declared
  description: Published positions for a company.
  name: Comeet Positions API
  slug: comeet-positions-api
artifact_total: 15
collections:
- collection_type: open
  name: Comeet Careers API
  slug: open-comeet-careers-api
- collection_type: open
  name: Comeet Careers Positions API
  slug: open-comeet-positions-api
common:
- group: commercial
  href: https://artifacts.apis.io/comeet/plans/comeet-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/comeet-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/comeet/rate-limits/comeet-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/comeet-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/comeet/finops/comeet-finops.yml
  title: ''
  type: FinOps
  url: finops/comeet-finops.yml
- group: other
  href: https://artifacts.apis.io/comeet/capabilities/comeet-capability-edges.yml
  title: Comeet Business Capability Map
  type: CapabilityMap
  url: capabilities/comeet-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/comeet/agentic-access/comeet-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/comeet-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/comeet/security/comeet-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/comeet-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/comeet/authentication/comeet-authentication.yml
  title: ''
  type: Authentication
  url: authentication/comeet-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ComeetCo
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/comeet-hire-better-together
- group: company
  title: ''
  type: Website
  url: https://www.comeet.com/
- group: start
  title: ''
  type: Portal
  url: https://developers.comeet.com/
- group: operate
  title: ''
  type: HelpCenter
  url: https://recruit-support.sparkhire.com/hc/en-us
- group: other
  title: ''
  type: ParentCompany
  url: https://www.sparkhire.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.comeet.com/privacy-policy/
- group: design
  href: https://artifacts.apis.io/comeet/json-ld/comeet-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/comeet-context.jsonld
- group: docs
  href: https://artifacts.apis.io/comeet/json-schema/comeet-position-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/comeet-position-schema.json
- group: design
  href: https://artifacts.apis.io/comeet/rules/comeet-rules.yml
  title: ''
  type: Spectral
  url: rules/comeet-rules.yml
- group: agent
  title: ''
  type: LlmsText
  url: https://developers.comeet.com/llms.txt
created: '2025-01-07'
description: Comeet (now Spark Hire Recruit, after Spark Hire's acquisition of Comeet) is a collaborative talent acquisition platform that helps companies post jobs, source and screen candidates, schedule interviews, and coordinate hiring teams. Comeet exposes a public Careers API (used to embed published positions on a custom careers website), a Recruiting API (used by integration partners to manage candidates and pipeline events), and a Hires API (used to push new-hire data into HRIS/onboarding systems).
finops:
- has_sources: true
  method: generated
  name: Comeet Finops
  primary_unit: ''
  service_category: HR Software
  slug: comeet-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/comeet.png
json_schemas:
- name: Comeet Position
  property_count: 9
  slug: comeet-position
jsonld:
- class_count: 0
  name: Comeet Context
  property_count: 3
  slug: comeet-context
layout: provider
modified: '2026-05-19'
name: Comeet
nav: Providers
network: true
overview: 'Comeet publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Positions API, and 2 more. Tagged areas include Applicant Tracking, Candidates, Careers, Interviews, and Job.


  The Comeet catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Comeet''s developer surface includes authentication, developer portal, and 16 more developer resources.'
plans:
- name: Comeet Plans Pricing
  plan_count: 3
  slug: comeet-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 1
  name: Comeet Rate Limits
  slug: comeet-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Comeet — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: comeet-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: Comeet API Rules
  rule_count: 8
  severity_counts:
    error: 3
    hint: 0
    info: 1
    warn: 4
  slug: comeet-rules
score:
  band: thin
  composite: 32.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.24
      facet: regulatory
      mean: 15.1
      score: 13.5
      weight: 0.15
    base: 32.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.24
  coverage:
    artifact_dirs: 18
    catalog_earned: 46.5
    catalog_earned_first_party: 0.0
    catalog_gap: 68.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 59.7
    developer_ergonomics: 34.9
    discoverability: 64.3
    operational_transparency: 9.5
  previous_composite: 32.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/comeet/comeet-2026-06-20T174801.png
security:
- kind: authentication
  name: Comeet Authentication
  slug: comeet-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Comeet Domain Security
  slug: comeet-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: comeet
tags:
- Applicant Tracking
- Candidates
- Careers
- Interviews
- Job
- Recruiting
- Talent Acquisition
website: https://www.comeet.com/
---
