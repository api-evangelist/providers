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
  - '{''url'': ''https://www.ezeetechnosys.com'', ''status'': 301, ''note'': ''declared website redirects to https://yanoljacloudsolution.com:443/ — a different registrable domain (ezeetechnosys.com -> yanoljacloudsolution.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
  score: 17.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: eZee Technosys Agentic Access
  operation_count: 2
  slug: ezee-agentic-access
  summary_line: 2 operations · 1 acting
api_count: 1
apis:
- baseURL: https://live.ipms247.com/pmsinterface/
  baseurl_source: declared
  description: The Inventory and Rates API from eZee Technosys — 1 operation(s) for inventory and rates.
  name: eZee Technosys Inventory and Rates API
  slug: ezee-inventory-and-rates-api
- baseURL: https://live.ipms247.com/pmsinterface/
  baseurl_source: declared
  description: The PMS Connectivity API from eZee Technosys — 1 operation(s) for pms connectivity.
  name: eZee Technosys PMS Connectivity API
  slug: ezee-pms-connectivity-api
artifact_total: 13
collections:
- collection_type: open
  name: eZee Technosys YCS Connectivity Inventory and Rates API
  slug: open-ezee-inventory-and-rates-api
- collection_type: open
  name: eZee Technosys YCS Connectivity Inventory and Rates PMS Connectivity API
  slug: open-ezee-pms-connectivity-api
- collection_type: open
  name: eZee Technosys YCS Connectivity API
  slug: open-ezee
common:
- group: company
  title: ''
  type: Blog
  url: https://yanoljacloudsolution.com:443/blog
- group: agent
  href: https://artifacts.apis.io/ezee/agentic-access/ezee-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ezee-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/ezee/security/ezee-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/ezee-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/ezee/security/ezee-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ezee-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/ezee/authentication/ezee-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ezee-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ezee-technosys-pvt-ltd-/
- group: company
  title: ''
  type: Website
  url: https://www.ezeetechnosys.com
- group: docs
  title: ''
  type: Documentation
  url: https://api.ezeetechnosys.com/
- group: commercial
  href: https://artifacts.apis.io/ezee/plans/ezee-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ezee-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ezee/rate-limits/ezee-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ezee-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ezee/finops/ezee-finops.yml
  title: ''
  type: FinOps
  url: finops/ezee-finops.yml
created: '2026-06-21'
description: eZee Technosys is a hospitality technology company offering eZee Absolute (cloud hotel PMS), eZee Centrix (channel manager), eZee Reservation (booking engine), and eZee Optimus (restaurant POS). Its YCS Connectivity Portal exposes a partner-gated HTTP API for PMS connectivity, channel manager, booking engine, and POS integrations so third-party systems can sync reservations, room inventory, rates, restrictions, and guest data. eZee is now part of Yanolja Cloud (Yanolja Cloud Solution).
finops:
- has_sources: true
  method: generated
  name: eZee Technosys Finops
  primary_unit: ''
  service_category: Hospitality Software
  slug: ezee-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ezee.png
layout: provider
modified: '2026-10-06'
name: eZee Technosys
nav: Providers
network: true
overview: 'eZee Technosys publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Inventory and Rates API and PMS Connectivity API. Tagged areas include Hospitality, Hotels, PMS, Channel Manager, and Reservations.


  The eZee Technosys catalog on APIs.io includes 1 Spectral governance ruleset.


  eZee Technosys'' developer surface includes engineering blog, authentication, documentation, and 8 more developer resources.'
plans:
- name: eZee Technosys Plans Pricing
  plan_count: 2
  slug: ezee-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 2
  name: eZee Technosys Rate Limits
  slug: ezee-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: eZee Technosys API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: ezee-rules
score:
  band: thin
  composite: 27.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 28.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.54
  coverage:
    artifact_dirs: 14
    catalog_earned: 45.5
    catalog_earned_first_party: 0.0
    catalog_gap: 69.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 13.6
    contract_quality: 52.0
    developer_ergonomics: 23.3
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 27.5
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
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ezee/ezee-2026-07-25T214046.png
security:
- kind: authentication
  name: eZee Technosys Authentication
  slug: ezee-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: eZee Technosys Domain Security
  slug: ezee-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: eZee Technosys Trust Center
  slug: ezee-trust-center
  summary_line: PCI DSS, GDPR
slug: ezee
tags:
- Hospitality
- Hotels
- PMS
- Channel Manager
- Reservations
website: https://www.ezeetechnosys.com
---
