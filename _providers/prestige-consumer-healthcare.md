---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - security
  - '{''url'': ''https://www.prestigeconsumerhealthcare.com'', ''status'': 301, ''note'': ''declared website redirects to https://www.prestigebrands.com/ — a different registrable domain (prestigeconsumerhealthcare.com -> prestigebrands.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
- description: The Prestige Consumer Healthcare API provides access to platform services and data for enterprise integration and automation.
  name: Prestige Consumer Healthcare API
  slug: prestige-consumer-healthcare-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/prestige-consumer-healthcare/plans/prestige-consumer-healthcare-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/prestige-consumer-healthcare-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/prestige-consumer-healthcare/rate-limits/prestige-consumer-healthcare-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/prestige-consumer-healthcare-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/prestige-consumer-healthcare/finops/prestige-consumer-healthcare-finops.yml
  title: ''
  type: FinOps
  url: finops/prestige-consumer-healthcare-finops.yml
- group: auth
  href: https://artifacts.apis.io/prestige-consumer-healthcare/security/prestige-consumer-healthcare-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/prestige-consumer-healthcare-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/prestige-consumer-healthcare
- group: company
  title: ''
  type: Website
  url: https://www.prestigeconsumerhealthcare.com
created: '2026-04-19'
description: Prestige Consumer Healthcare is a major US corporation and Fortune 1000 company. The Prestige Consumer Healthcare API provides programmatic access to its platform services, data, and integrations for enterprise customers and partners.
finops:
- has_sources: true
  method: generated
  name: Prestige Consumer Healthcare Finops
  primary_unit: ''
  service_category: Consumer Healthcare
  slug: prestige-consumer-healthcare-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/prestige-consumer-healthcare.png
layout: provider
modified: '2026-04-19'
name: Prestige Consumer Healthcare
nav: Providers
network: true
overview: Prestige Consumer Healthcare is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Consumer Healthcare and OTC.
plans:
- name: Prestige Consumer Healthcare Plans Pricing
  plan_count: 1
  slug: prestige-consumer-healthcare-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 1
  name: Prestige Consumer Healthcare Rate Limits
  slug: prestige-consumer-healthcare-rate-limits
score:
  band: minimal
  composite: 6.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.3
      facet: regulatory
      mean: 20.6
      score: 5.3
      weight: 0.15
    base: 9.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.76
  coverage:
    artifact_dirs: 6
    catalog_earned: 36.0
    catalog_earned_first_party: 0.0
    catalog_gap: 79.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 57.1
    operational_transparency: 4.8
  previous_composite: 6.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 5.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/prestige-consumer-healthcare/prestige-consumer-healthcare-2026-06-20T192052.png
security:
- kind: domain-security
  name: Prestige Consumer Healthcare Domain Security
  slug: prestige-consumer-healthcare-domain-security
  summary_line: TLSv1.3
slug: prestige-consumer-healthcare
tags:
- Consumer Healthcare
- OTC
website: https://www.prestigeconsumerhealthcare.com
---
