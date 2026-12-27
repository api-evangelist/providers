---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 13.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://www.levelshealth.com
  baseurl_source: spec
  description: Member-facing data export of glucose/CGM, activity, zones, and nutrition logs as CSV downloads from the Levels member portal. This is a UI download only; no programmatic/public API endpoint is documen
  name: Levels Data Export
  slug: levels-data-export
- baseURL: https://www.levelshealth.com
  baseurl_source: spec
  description: Inbound connectivity that lets members link Apple Health and wearable data and upload prior labs, DEXA scans, and health records into the Levels app. These are in-app integrations, not an outbound pub
  name: Levels Health Data Integrations
  slug: levels-health-data-integrations
- baseURL: https://www.levelshealth.com
  baseurl_source: spec
  description: A "Partner With Us" program for clinics and partners surfaced in the Levels site footer. No partner-facing developer API, OAuth flow, or documented endpoints are published; engagement is via a contact
  name: Levels Partner Program
  slug: levels-partner-program
artifact_total: 8
collections:
- collection_type: open
  name: Levels
  slug: open-levels-health
common:
- group: auth
  href: https://artifacts.apis.io/levels-health/security/levels-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/levels-health-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/levels-health
- group: company
  title: ''
  type: Website
  url: https://www.levelshealth.com
- group: docs
  title: ''
  type: Documentation
  url: https://support.levels.com
- group: commercial
  href: https://artifacts.apis.io/levels-health/plans/levels-health-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/levels-health-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/levels-health/rate-limits/levels-health-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/levels-health-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/levels-health/finops/levels-health-finops.yml
  title: ''
  type: FinOps
  url: finops/levels-health-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.levelshealth.com/rss/
created: '2026-06-20'
description: Levels is a continuous glucose monitoring (CGM) metabolic-health app that pairs glucose sensors with lab testing and personalized guidance. The platform is a consumer product delivered through iOS, Android, and a member web portal; it consumes health data (Apple Health, wearables, uploaded labs) but does not publish a documented public or partner developer API as of this catalog date.
finops:
- has_sources: true
  method: generated
  name: Levels Finops
  primary_unit: ''
  service_category: Health and Wellness
  slug: levels-health-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/levels-health.png
layout: provider
modified: '2026-06-20'
name: Levels
nav: Providers
network: true
overview: 'Levels publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Data Export, Health Data Integrations, and Partner Program. Tagged areas include Metabolic Health, CGM, Continuous Glucose Monitoring, Health, and Wellness.


  Levels'' developer surface includes documentation, engineering blog, and 6 more developer resources.'
plans:
- name: Levels Plans Pricing
  plan_count: 4
  slug: levels-health-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 2
  name: Levels Rate Limits
  slug: levels-health-rate-limits
score:
  band: emerging
  composite: 18.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.54
      facet: regulatory
      mean: 12.1
      score: 1.8
      weight: 0.15
    base: 19.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.24
  coverage:
    artifact_dirs: 11
    catalog_earned: 42.0
    catalog_earned_first_party: 0.0
    catalog_gap: 73.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 35.8
    developer_ergonomics: 11.6
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 18.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/levels-health/levels-health-2026-06-20T184436.png
security:
- kind: domain-security
  name: Levels Domain Security
  slug: levels-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: levels-health
tags:
- Metabolic Health
- CGM
- Continuous Glucose Monitoring
- Health
- Wellness
website: https://www.levelshealth.com
---
