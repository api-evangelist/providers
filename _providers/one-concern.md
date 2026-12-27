---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 32.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.oneconcern.com
  baseurl_source: declared
  description: The Location API from One Concern — 5 operation(s) for location.
  name: One Concern Location API
  slug: one-concern-location-api
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/one-concern/plans/one-concern-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/one-concern-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/one-concern/rate-limits/one-concern-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/one-concern-rate-limits.yml
- group: other
  href: https://artifacts.apis.io/one-concern/capabilities/one-concern-capability-edges.yml
  title: One Concern Business Capability Map
  type: CapabilityMap
  url: capabilities/one-concern-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/one-concern/overlays/one-concern-domino-ai-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/one-concern-domino-ai-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/one-concern/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: company
  title: ''
  type: Website
  url: https://oneconcern.com/en/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.oneconcern.com/overview
- group: docs
  title: ''
  type: Documentation
  url: https://developer.oneconcern.com/overview
- group: docs
  title: ''
  type: APIReference
  url: https://developer.oneconcern.com/api-spec
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.oneconcern.com/overview
- group: company
  title: ''
  type: Blog
  url: https://oneconcern.com/en/news/
- group: company
  title: ''
  type: BlogRSS
  url: https://oneconcern.com/feed/
- group: operate
  title: ''
  type: Support
  url: https://oneconcern.com/en/contact/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/oneconcern
- group: commercial
  title: ''
  type: TermsOfService
  url: https://oneconcern.com/en/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://oneconcern.com/en/privacy/
- group: company
  title: ''
  type: About
  url: https://oneconcern.com/en/about/
- group: other
  title: ''
  type: Products
  url: https://oneconcern.com/en/products/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/oneconcern/
- group: build
  href: https://artifacts.apis.io/one-concern/packages/one-concern-packages.yml
  title: ''
  type: Packages
  url: packages/one-concern-packages.yml
- group: agent
  href: https://artifacts.apis.io/one-concern/well-known/one-concern-well-known.yml
  title: ''
  type: WellKnownProbe
  url: well-known/one-concern-well-known.yml
- group: agent
  href: https://artifacts.apis.io/one-concern/llms/one-concern-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/one-concern-llms.txt
- group: auth
  href: https://artifacts.apis.io/one-concern/security/one-concern-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/one-concern-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/one-concern/terms/one-concern-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/one-concern-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/one-concern/privacy/one-concern-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/one-concern-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/one-concern/eligibility/one-concern-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/one-concern-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/one-concern/ai-preferences/one-concern-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/one-concern-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/one-concern/data-license/one-concern-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/one-concern-data-license.yml
created: '2026-08-26'
description: One Concern is a Palo Alto, California climate-resilience analytics company that builds a digital twin of the built environment to quantify physical climate and natural-catastrophe risk in units of time rather than broad-brush hazard bands. Its Domino AI platform models the recovery of an individual building together with the lifelines it depends on — power distribution, ports, airports, roads and bridges, the surrounding residential community — and returns business-interruption downtime statistics, property-damage ratios and a 1CRX resilience score for a given latitude and longitude, per peril (flood, tropical-cyclone wind, seismic ground shaking, or all perils integrated), per return period or planning horizon, and under baseline or 2050 climate-change scenarios. The company sells to insurers, reinsurers, financial services and real estate, and exposes the platform to customers through the Domino AI API, a five-operation REST contract documented at developer.oneconcern.com
  and served from api.oneconcern.com behind a Tyk gateway with a customer-issued x-1c-api-token header.
image: https://oneconcern.com/wp-content/uploads/2021/10/One-Concern-Logo.png
layout: provider
modified: '2026-08-26'
name: One Concern
nav: Providers
network: true
overview: 'One Concern publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Location API. Tagged areas include Climate Risk, Catastrophe Modeling, Resilience, Insurance, and Reinsurance.


  The One Concern catalog on APIs.io includes 1 Spectral governance ruleset.


  One Concern''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, and 23 more developer resources.'
plans:
- name: One Concern Plans Pricing
  plan_count: 0
  slug: one-concern-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 0
  name: One Concern Rate Limits
  slug: one-concern-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: One Concern API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: one-concern-rules
score:
  band: developing
  composite: 40.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.16
      facet: regulatory
      mean: 16.6
      score: 17.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.68
  coverage:
    artifact_dirs: 29
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 18.2
    contract_quality: 55.6
    developer_ergonomics: 57.6
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 40.7
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 17.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/one-concern/one-concern-2026-09-02T150842.png
security:
- kind: authentication
  name: One Concern Authentication
  slug: one-concern-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: One Concern Domain Security
  slug: one-concern-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 2
skills:
- name: compare-property-damage-scenarios
  slug: one-concern-compare-property-damage-scenarios
  url: https://artifacts.apis.io/one-concern/skills/one-concern-compare-property-damage-scenarios.md
- name: score-location-business-interruption
  slug: one-concern-score-location-business-interruption
  url: https://artifacts.apis.io/one-concern/skills/one-concern-score-location-business-interruption.md
slug: one-concern
tags:
- Climate Risk
- Catastrophe Modeling
- Resilience
- Insurance
- Reinsurance
- Risk Analytics
- Geospatial
- Business Interruption
- Real Estate
- Financial Services
- Artificial Intelligence
website: https://oneconcern.com/en/
---
