---
access_model:
  confidence: low
  gated: private
  gated_source:
  - tag:No Public API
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
- baseURL: https://superpower.com
  baseurl_source: spec
  description: Annual comprehensive blood testing across 100+ biomarkers in 21 categories (hormones, longevity, immune, inflammation, nutrients, toxins) collected via Quest Diagnostics locations or at-home phlebotom
  name: Superpower Biomarker Testing
  provenance: unpublished
  slug: superpower-health-biomarker-testing
- baseURL: https://superpower.com
  baseurl_source: spec
  description: Result interpretation surfaced as 17 health scores plus a biological age calculation derived from measured biomarkers and computed ratios/indices. Exposed only inside the member app; no documented pub
  name: Superpower Results & Health Scores
  provenance: unpublished
  slug: superpower-health-results-scores
- baseURL: https://superpower.com
  baseurl_source: spec
  description: SuperpowerAI chat assistant that lets members explore their lab data and protocols with clinical context. A consumer feature only; no public chat or completion API is documented.
  name: Superpower AI Health Chat
  provenance: unpublished
  slug: superpower-health-ai-chat
- baseURL: https://superpower.com
  baseurl_source: spec
  description: Personalized diet, lifestyle, and supplement action plans generated from a member's biomarkers and goals. In-app only; no documented public API for retrieving or managing plans.
  name: Superpower Action Plans
  provenance: unpublished
  slug: superpower-health-action-plans
- baseURL: https://superpower.com
  baseurl_source: spec
  description: Inbound sync of wearable and health-app data (Oura, Whoop, Apple Health) plus uploaded past lab results and medical records. Superpower is reported to use the third-party Vital aggregator to ingest th
  name: Superpower Wearable & Records Sync
  provenance: unpublished
  slug: superpower-health-wearable-sync
artifact_total: 10
collections:
- collection_type: open
  name: Superpower
  slug: open-superpower-health
common:
- group: commercial
  href: https://artifacts.apis.io/superpower-health/plans/superpower-health-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/superpower-health-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/superpower-health/rate-limits/superpower-health-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/superpower-health-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/superpower-health/finops/superpower-health-finops.yml
  title: ''
  type: FinOps
  url: finops/superpower-health-finops.yml
- group: company
  title: ''
  type: Website
  url: https://superpower.com
- group: auth
  href: https://artifacts.apis.io/superpower-health/security/superpower-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/superpower-health-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://www.superpower.com/blog
created: '2026-06-20'
description: Superpower is a consumer preventive-health and longevity membership that provides an annual comprehensive blood draw across 100+ biomarkers, AI-driven result interpretation, biological age scoring, personalized action plans, and a care team, delivered through web and mobile apps. As of the catalog date Superpower does not publish a public or partner developer API; this catalog documents the product surface honestly rather than fabricating endpoints.
finops:
- has_sources: true
  method: generated
  name: Superpower Finops
  primary_unit: ''
  service_category: Healthcare
  slug: superpower-health-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/superpower-health.png
layout: provider
modified: '2026-09-16'
name: Superpower
nav: Providers
network: true
overview: 'Superpower publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Biomarker Testing, Results & Health Scores, and AI Health Chat. Tagged areas include Health, Longevity, Lab Testing, Biomarkers, and Preventive Health.


  Superpower''s developer surface includes engineering blog and 5 more developer resources.'
plans:
- name: Superpower Plans Pricing
  plan_count: 2
  slug: superpower-health-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 2
  name: Superpower Rate Limits
  slug: superpower-health-rate-limits
score:
  band: emerging
  composite: 17.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.54
      facet: regulatory
      mean: 12.1
      score: 1.8
      weight: 0.15
    base: 19.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.64
  coverage:
    artifact_dirs: 11
    catalog_earned: 36.0
    catalog_earned_first_party: 0.0
    catalog_gap: 79.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 35.8
    developer_ergonomics: 11.6
    discoverability: 64.3
    operational_transparency: 4.8
  previous_composite: 17.6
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
screenshot: https://apis.io/screenshots/superpower-health/superpower-health-2026-06-20T194727.png
security:
- kind: domain-security
  name: Superpower Domain Security
  slug: superpower-health-domain-security
  summary_line: TLSv1.3 · DMARC
slug: superpower-health
tags:
- Health
- Longevity
- Lab Testing
- Biomarkers
- Preventive Health
- Consumer Health
website: https://superpower.com
---
