---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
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
    oss_license_coverage: na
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
  score: 32.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: HHAeXchange Agentic Access
  operation_count: 8
  slug: hhaexchange-agentic-access
  summary_line: 8 operations · 3 acting
api_count: 1
apis:
- baseURL: https://api.hhaexchange.com
  baseurl_source: declared
  description: The Configuration API from HHAeXchange — 1 operation(s) for configuration.
  name: HHAeXchange Configuration API
  slug: hhaexchange-configuration-api
- baseURL: https://api.hhaexchange.com
  baseurl_source: declared
  description: The Internal API from HHAeXchange — 3 operation(s) for internal.
  name: HHAeXchange Internal API
  slug: hhaexchange-internal-api
- baseURL: https://api.hhaexchange.com
  baseurl_source: declared
  description: The Onboarding API from HHAeXchange — 3 operation(s) for onboarding.
  name: HHAeXchange Onboarding API
  slug: hhaexchange-onboarding-api
artifact_total: 17
collections:
- collection_type: open
  name: HHAeXchange FHIR Configuration API
  slug: open-hhaexchange-configuration-api
- collection_type: open
  name: HHAeXchange FHIR Configuration Internal API
  slug: open-hhaexchange-internal-api
- collection_type: open
  name: HHAeXchange FHIR Configuration Onboarding API
  slug: open-hhaexchange-onboarding-api
common:
- group: company
  title: ''
  type: Website
  url: https://www.hhaexchange.com/
- group: agent
  href: https://artifacts.apis.io/hhaexchange/agentic-access/hhaexchange-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hhaexchange-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/hhaexchange/security/hhaexchange-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hhaexchange-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/hhaexchange/authentication/hhaexchange-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hhaexchange-authentication.yml
- group: auth
  href: https://artifacts.apis.io/hhaexchange/scopes/hhaexchange-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/hhaexchange-scopes.yml
- group: commercial
  href: https://artifacts.apis.io/hhaexchange/plans/hhaexchange-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hhaexchange-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/hhaexchange/rate-limits/hhaexchange-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hhaexchange-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/hhaexchange/finops/hhaexchange-finops.yml
  title: ''
  type: FinOps
  url: finops/hhaexchange-finops.yml
- group: other
  title: ''
  type: KnowledgeBase
  url: https://knowledge.hhaexchange.com/
- group: operate
  title: ''
  type: Status
  url: https://hhaexchange.statuspage.io/
- group: operate
  title: ''
  type: Support
  url: https://www.hhaexchange.com/knowledge-base
- group: company
  title: ''
  type: Blog
  url: https://www.hhaexchange.com/feed/
created: 2026-06-13
description: Homecare management platform with a REST API for scheduling aide visits, verifying care delivery via telephony and mobile, managing authorizations, and processing Medicaid billing. Provides EVV (Electronic Visit Verification) APIs for third-party integration with state Medicaid systems.
examples:
- key_count: 1
  name: HHAeXchange Fhir Examples
  slug: hhaexchange-fhir-examples
finops:
- has_sources: false
  method: generated
  name: HHAeXchange Finops
  primary_unit: ''
  service_category: ''
  slug: hhaexchange-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/hhaexchange.png
json_schemas:
- name: HHAeXchange FHIR API Schemas
  property_count: 0
  slug: hhaexchange-fhir
jsonld:
- class_count: 4
  name: Hhaexchange Context
  property_count: 43
  slug: hhaexchange-context
layout: provider
modified: '2026-06-13'
name: HHAeXchange
nav: Providers
network: true
overview: 'HHAeXchange publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Configuration API, Internal API, and Onboarding API. Tagged areas include Home Care, Electronic Visit Verification, Medicaid, Scheduling, and Caregiver.


  The HHAeXchange catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  HHAeXchange''s developer surface includes authentication, status page, support, engineering blog, and 8 more developer resources.'
plans:
- name: HHAeXchange Plans Pricing
  plan_count: 2
  slug: hhaexchange-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 3
  name: HHAeXchange Rate Limits
  slug: hhaexchange-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: HHAeXchange — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: hhaexchange-jsonschema-spectral-rules
scopes:
- name: HHAeXchange Scopes
  scope_count: 1
  slug: hhaexchange-scopes
  summary_line: 1 scope · clientCredentials
score:
  band: thin
  composite: 36.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.81
      facet: regulatory
      mean: 12.1
      score: 17.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.18
  coverage:
    artifact_dirs: 19
    catalog_earned: 53.3
    catalog_earned_first_party: 0.0
    catalog_gap: 61.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 9.8
    contract_quality: 71.6
    developer_ergonomics: 39.5
    discoverability: 73.2
    operational_transparency: 7.1
  previous_composite: 36.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 3
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 17.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/hhaexchange/hhaexchange-2026-06-20T182722.png
security:
- kind: authentication
  name: HHAeXchange Authentication
  slug: hhaexchange-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: HHAeXchange Domain Security
  slug: hhaexchange-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hhaexchange
tags:
- Home Care
- Electronic Visit Verification
- Medicaid
- Scheduling
- Caregiver
- Healthcare
website: https://www.hhaexchange.com/
---
