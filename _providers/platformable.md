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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Platformable's API governance training resources and tools help your organisation to build a comprehensive, automated, high quality API governance system. Platformable also publishes industry trends r
  name: Platformable
  slug: platformable
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/platformable/plans/platformable-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/platformable-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/platformable/rate-limits/platformable-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/platformable-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/platformable/finops/platformable-finops.yml
  title: ''
  type: FinOps
  url: finops/platformable-finops.yml
- group: auth
  href: https://artifacts.apis.io/platformable/security/platformable-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/platformable-domain-security.yml
- group: other
  href: https://artifacts.apis.io/platformable/standards/platformable-standards-governance.yml
  title: ''
  type: Standards
  url: standards/platformable-standards-governance.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/platformable
- group: company
  title: ''
  type: Website
  url: https://platformable.com
- group: company
  title: ''
  type: Blog
  url: https://platformable.com/blog
- group: operate
  title: ''
  type: ContactUs
  url: https://platformable.com/contact
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/platformable
- group: company
  title: ''
  type: About
  url: https://platformable.com/about
- group: other
  title: ''
  type: PlatformableGovernance
  url: https://platformable.com/products/api-governance
- group: other
  title: ''
  type: PlatformableDataGovernance
  url: https://platformable.com/products/data-governance
- group: other
  title: ''
  type: PlatformableReports
  url: https://platformable.com/products/datasets
- group: other
  title: ''
  type: PlatformableTrends
  url: https://platformable.com/products/open-banking
- group: other
  title: ''
  type: Research
  url: https://platformable.com/blog/measuring-the-value-of-open-ecosystems-1-our-model
- group: other
  title: ''
  type: Governance
  url: https://platformable.com/blog/health-data-governance-framework
- group: other
  title: ''
  type: Landscape
  url: https://github.com/platformable/apidayslandscape
- group: learn
  title: ''
  type: Training
  url: https://academy.platformable.com/bundle/health-data-governance
- group: company
  title: ''
  type: Partners
  url: https://platformable.com/become-partner
created: '2025-01-08'
description: Platformable provides API governance, open ecosystem intelligence, and consultancy services. Their training resources, dashboards, and tools help organizations build comprehensive, automated, high quality API governance systems and participate in open digital ecosystems including open banking, digital health, and traceability.
finops:
- has_sources: false
  method: generated
  name: Platformable Finops
  primary_unit: request
  service_category: API
  slug: platformable-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/platformable.png
layout: provider
modified: '2026-04-28'
name: Platformable
nav: Providers
network: true
overview: 'Platformable is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include API Governance, Consultancy, Digital Health, Ecosystem, and Open Banking.


  Platformable''s developer surface includes engineering blog, training material, and 18 more developer resources.'
plans:
- name: Platformable Plans Pricing
  plan_count: 3
  slug: platformable-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 5
  name: Platformable Rate Limits
  slug: platformable-rate-limits
score:
  band: minimal
  composite: 8.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.79
      facet: regulatory
      mean: 20.4
      score: 1.8
      weight: 0.15
    base: 10.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.07
  coverage:
    artifact_dirs: 10
    catalog_earned: 38.0
    catalog_earned_first_party: 0.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 57.1
    operational_transparency: 11.9
  previous_composite: 8.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 1.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/platformable/platformable-2026-06-20T191759.png
security:
- kind: domain-security
  name: Platformable Domain Security
  slug: platformable-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: platformable
tags:
- API Governance
- Consultancy
- Digital Health
- Ecosystem
- Open Banking
- Open Ecosystems
- Platform
- Traceability
- Training
website: https://platformable.com
---
