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
    pagination_ratio: na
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
  score: 19.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: CAT Agentic Access
  operation_count: 6
  slug: cat-agentic-access
  summary_line: 6 operations
api_count: 1
apis:
- baseURL: https://services.cat.com/telematics/iso15143
  baseurl_source: spec
  description: The CAT Caterpillar Telematics API API from CAT — 1 operation(s) for cat caterpillar telematics api.
  name: CAT Caterpillar Telematics API
  slug: cat-cat-caterpillar-telematics-api-api
- baseURL: https://services.cat.com/telematics/iso15143
  baseurl_source: spec
  description: The Equipment API from CAT — 5 operation(s) for equipment.
  name: CAT Equipment API
  slug: cat-equipment-api
artifact_total: 29
collections:
- collection_type: open
  name: CAT Caterpillar Telematics CAT Caterpillar Telematics API API
  slug: open-cat-cat-caterpillar-telematics-api-api
- collection_type: open
  name: CAT Caterpillar Telematics CAT Caterpillar Telematics API Equipment API
  slug: open-cat-equipment-api
- collection_type: open
  name: CAT Caterpillar Telematics API
  slug: open-cat
common:
- group: other
  href: https://artifacts.apis.io/cat/capabilities/cat-capability-edges.yml
  title: CAT Business Capability Map
  type: CapabilityMap
  url: capabilities/cat-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/cat/plans/cat-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cat-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cat/rate-limits/cat-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cat-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cat/finops/cat-finops.yml
  title: ''
  type: FinOps
  url: finops/cat-finops.yml
- group: agent
  href: https://artifacts.apis.io/cat/agentic-access/cat-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cat-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/cat/security/cat-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cat-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/caterpillar-inc
- group: start
  title: ''
  type: Portal
  url: https://digital.cat.com/
- group: company
  title: ''
  type: Website
  url: https://www.cat.com/
- group: start
  title: ''
  type: Login
  url: https://digital.cat.com/
- group: other
  title: ''
  type: Applications
  url: https://digital.cat.com/applications
- group: operate
  title: ''
  type: FAQ
  url: https://digital.cat.com/knowledge-hub/faq
- group: company
  title: ''
  type: News
  url: https://digital.cat.com/news-announcements-list
- group: operate
  title: ''
  type: ChangeLog
  url: https://digital.cat.com/release-notes-manager
- group: commercial
  title: ''
  type: TermsOfService
  url: https://digital.cat.com/legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://digital.cat.com/privacy
- group: company
  title: ''
  type: InvestorRelations
  url: https://www.caterpillar.com/en/investors.html
- group: operate
  title: ''
  type: PressReleases
  url: https://www.caterpillar.com/en/news.html
- group: company
  title: ''
  type: Careers
  url: https://www.caterpillar.com/en/careers.html
- group: commercial
  href: https://artifacts.apis.io/cat/terms/cat-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cat-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cat/privacy/cat-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cat-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cat/eligibility/cat-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cat-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cat/ai-preferences/cat-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cat-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cat/data-license/cat-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cat-data-license.yml
created: '2025-01-07'
description: 'CAT is the brand name and ticker symbol for Caterpillar Inc. (NYSE: CAT), the world''s leading manufacturer of construction and mining equipment, off-highway diesel and natural gas engines, industrial gas turbines, and diesel-electric locomotives. Cat Digital publishes a public API catalog at digital.cat.com that exposes fleet, asset, telematics, and fuel data APIs built on the Cat Connect and VisionLink platforms.'
features:
- name: Fleet Management
- name: Asset Telematics
- name: VisionLink
- name: Cat Connect
- name: Fuel Data
- name: Utilization
- name: Hours and Odometer
- name: Location and Geofencing
- name: Equipment Health
- name: Service and Maintenance
- name: Parts Catalog
- name: Dealer Integrations
finops:
- has_sources: false
  method: generated
  name: CAT Finops
  primary_unit: request
  service_category: API
  slug: cat-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cat.png
layout: provider
modified: '2026-09-16'
name: CAT
nav: Providers
network: true
overview: 'CAT publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Caterpillar Telematics API and Equipment API. Tagged areas include Construction, Engines, Equipment, Heavy Equipment, and Locomotives.


  The CAT catalog on APIs.io includes 1 Spectral governance ruleset.


  CAT''s developer surface includes developer portal, FAQ, product news, changelog, and 20 more developer resources.'
plans:
- name: CAT Plans Pricing
  plan_count: 3
  slug: cat-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 5
  name: CAT Rate Limits
  slug: cat-rate-limits
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: CAT API Rules
  rule_count: 36
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 1
  slug: cat-rules
score:
  band: thin
  composite: 35.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 35.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.98
  coverage:
    artifact_dirs: 19
    catalog_earned: 42.5
    catalog_earned_first_party: 0.0
    catalog_gap: 72.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 13.6
    contract_quality: 48.0
    developer_ergonomics: 18.6
    discoverability: 58.9
    operational_transparency: 21.4
  previous_composite: 35.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/cat/cat-2026-06-20T174039.png
security:
- kind: domain-security
  name: CAT Domain Security
  slug: cat-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cat
tags:
- Construction
- Engines
- Equipment
- Heavy Equipment
- Locomotives
- Manufacturing
- Mining
- Telematics
use_cases:
- name: Construction Site Fleet Tracking
- name: Mining Fleet Optimization
- name: Fuel Consumption Analytics
- name: Predictive Maintenance
- name: Dealer Parts Ordering
- name: Telematics Integration
website: https://www.cat.com/
---
