---
access_model:
  confidence: low
  label: Enterprise · Requires approval
  onboarding: approval
  pricing: enterprise
  public: false
  source:
  - plans
  - security
  - '{''url'': ''https://www.walgreensbootsalliance.com'', ''status'': 301, ''note'': ''declared website redirects to https://corporate.walgreens.com/ — a different registrable domain (walgreensbootsalliance.com -> walgreens.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
- description: Walgreens Boots Alliance specialty pharmacy platform serves patients with complex chronic conditions including oncology, rare diseases, and specialty biologics. The specialty pharmacy network integrat
  name: WBA Specialty Pharmacy API
  slug: wba-specialty-pharmacy
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/walgreens-boots-alliance/plans/walgreens-boots-alliance-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/walgreens-boots-alliance-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/walgreens-boots-alliance/rate-limits/walgreens-boots-alliance-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/walgreens-boots-alliance-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/walgreens-boots-alliance/finops/walgreens-boots-alliance-finops.yml
  title: ''
  type: FinOps
  url: finops/walgreens-boots-alliance-finops.yml
- group: auth
  href: https://artifacts.apis.io/walgreens-boots-alliance/security/walgreens-boots-alliance-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/walgreens-boots-alliance-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/walgreens-boots-alliance
- group: company
  title: ''
  type: Website
  url: https://www.walgreensbootsalliance.com
- group: start
  title: ''
  type: Portal
  url: https://developer.walgreens.com
- group: other
  title: ''
  type: AnnualReport
  url: https://www.walgreensbootsalliance.com/investors/annual-reports
- group: company
  title: ''
  type: Blog
  url: https://www.walgreensbootsalliance.com/news-media
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.walgreensbootsalliance.com/privacy-policy
created: '2025-03-01'
description: Walgreens Boots Alliance (WBA) is a global pharmacy-led health and wellbeing enterprise operating in more than 25 countries, with pharmacy chains Walgreens in the US and Boots in the UK, pharmaceutical wholesale and distribution through Alliance Healthcare, and specialty pharmacy operations. WBA operates as a Fortune 100 company and global healthcare platform, leveraging data science, AI, and digital health technologies to serve patients, customers, and health systems. While WBA's primary developer APIs are offered through the Walgreens Developer Program, the enterprise also uses healthcare data platforms for population health management, specialty pharmacy integration, and digital health services.
finops:
- has_sources: true
  method: generated
  name: Walgreens Boots Alliance Finops
  primary_unit: ''
  service_category: Pharmacy / Healthcare Holding Company
  slug: walgreens-boots-alliance-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/walgreens-boots-alliance.png
jsonld:
- class_count: 25
  name: Walgreens Boots Alliance Context
  property_count: 4
  slug: walgreens-boots-alliance-context
layout: provider
modified: '2026-07-25'
name: Walgreens Boots Alliance
nav: Providers
network: true
overview: 'Walgreens Boots Alliance is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Pharmacy, Healthcare, Health Wellbeing, Retail, and Specialty Pharmacy.


  The Walgreens Boots Alliance catalog on APIs.io includes 1 JSON-LD context.


  Walgreens Boots Alliance''s developer surface includes developer portal, engineering blog, and 8 more developer resources.'
plans:
- name: Walgreens Boots Alliance Plans Pricing
  plan_count: 1
  slug: walgreens-boots-alliance-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 1
  name: Walgreens Boots Alliance Rate Limits
  slug: walgreens-boots-alliance-rate-limits
score:
  band: emerging
  composite: 13.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.13
      facet: regulatory
      mean: 12.1
      score: 4.6
      weight: 0.15
    base: 14.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.86
  coverage:
    artifact_dirs: 10
    catalog_earned: 49.0
    catalog_earned_first_party: 0.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 12.7
    developer_ergonomics: 18.6
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 13.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 4.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/walgreens-boots-alliance/walgreens-boots-alliance-2026-06-20T201207.png
security:
- kind: domain-security
  name: Walgreens Boots Alliance Domain Security
  slug: walgreens-boots-alliance-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: walgreens-boots-alliance
tags:
- Pharmacy
- Healthcare
- Health Wellbeing
- Retail
- Specialty Pharmacy
- Population Health
website: https://www.walgreensbootsalliance.com
---
