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
    event_surface_described: false
    idempotency: false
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: HP Agentic Access
  operation_count: 6
  slug: hp-agentic-access
  summary_line: 6 operations · 2 acting
api_count: 2
apis:
- baseURL: https://daas.api.hp.com
  baseurl_source: declared
  description: Device analytics operations
  name: HP Analytics API
  slug: hp-analytics-api
- baseURL: https://printos.api.hp.com
  baseurl_source: contract
  description: Print device management operations
  name: HP Devices API
  slug: hp-devices-api
- baseURL: https://daas.api.hp.com
  baseurl_source: declared
  description: Incident management operations
  name: HP Incidents API
  slug: hp-incidents-api
artifact_total: 15
collections:
- collection_type: open
  name: HP PrintOS Device Analytics API
  slug: open-hp-analytics-api
- collection_type: open
  name: HP PrintOS Device Analytics Devices API
  slug: open-hp-devices-api
- collection_type: open
  name: HP PrintOS Device Analytics Incidents API
  slug: open-hp-incidents-api
- collection_type: open
  name: HP PrintOS Device API
  slug: open-hp-printos-device-api
- collection_type: open
  name: HP Workforce Solutions Analytics API
  slug: open-hp-workforce-solutions-analytics-api
common:
- group: commercial
  href: https://artifacts.apis.io/hp/plans/hp-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hp-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/hp/rate-limits/hp-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hp-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/hp/finops/hp-finops.yml
  title: ''
  type: FinOps
  url: finops/hp-finops.yml
- group: agent
  href: https://artifacts.apis.io/hp/agentic-access/hp-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hp-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/hp/security/hp-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/hp-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/hp/security/hp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hp-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/HPInc
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hp
- group: company
  title: HP Website
  type: Website
  url: https://www.hp.com/
- group: start
  title: HP Developer Portal
  type: DeveloperPortal
  url: https://developers.hp.com/
- group: commercial
  href: https://artifacts.apis.io/hp/terms/hp-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hp-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/hp/privacy/hp-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hp-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/hp/eligibility/hp-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/hp-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/hp/data-license/hp-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/hp-data-license.yml
created: '2026-03-21'
description: HP Inc. is a global technology company that provides personal computing devices, printers, 3D printing solutions, hyperscale computing solutions, and related supplies, services, and software.
finops:
- has_sources: true
  method: generated
  name: HP Finops
  primary_unit: ''
  service_category: Device Management & Industrial Printing
  slug: hp-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/hp.png
layout: provider
modified: '2026-05-19'
name: HP
nav: Providers
network: true
overview: 'HP publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Analytics API, Devices API, and Incidents API. Tagged areas include Computer Hardware, Device Management, Printing, Technology, and Fortune 100.


  The HP catalog on APIs.io includes 1 Spectral governance ruleset.'
plans:
- name: HP Plans Pricing
  plan_count: 3
  slug: hp-plans-pricing
press:
- date: ''
  title: HP Raises the Bar for AI in the Workplace
  url: https://quocirca.com/content/hp-raises-the-bar-for-ai-in-the-workplace/
- date: ''
  title: 'Unlocking AI: Machine Learning as a Service'
  url: https://www.hp.com/us-en/workstations/learning-hub/ai-for-all.html
- date: ''
  title: 'HP Imagine 2026: HP Demonstrates Its Vision for a ...'
  url: https://www.hp.com/us-en/newsroom/press-releases/2026/hp-introduces-hp-iq-connected-ecosystem.html
- date: ''
  title: 'HP Imagine 2026: HP Enables People''s Best Work in More ...'
  url: https://www.hp.com/us-en/newsroom/press-releases/2026/hp-enables-best-work-in-more-places.html
- date: ''
  title: HP acquires Humane Platform and team for $116M
  url: https://www.facebook.com/groups/AIUGM/posts/4020109041603394/
random_paper: 16
rate_limits:
- limit_count: 2
  name: HP Rate Limits
  slug: hp-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: HP API Rules
  rule_count: 49
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 1
  slug: hp-rules
score:
  band: thin
  composite: 29.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.43
  coverage:
    artifact_dirs: 22
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 13.6
    contract_quality: 52.2
    developer_ergonomics: 18.6
    discoverability: 57.1
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/hp/hp-2026-06-20T182854.png
security:
- kind: domain-security
  name: HP Domain Security
  slug: hp-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: HP Vulnerability Disclosure
  slug: hp-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: hp
tags:
- Computer Hardware
- Device Management
- Printing
- Technology
- Fortune 100
website: https://www.hp.com/
---
