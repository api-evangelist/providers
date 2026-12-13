---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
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
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.7
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Parkopedia Agentic Access
  operation_count: 16
  slug: parkopedia-agentic-access
  summary_line: 16 operations · 4 acting
api_count: 1
apis:
- description: With the roll-out of connected cars, services such as live traffic and live parking have become standard requirements. Parkopedia leads the market in parking data services, with 90 million parking spa
  name: Parkopedia
  slug: parkopedia
- description: The Health API from Parkopedia, for health.
  name: Parkopedia Health API
  slug: parkopedia-health-api
- description: The Ingestor Api API from Parkopedia, for ingestor api.
  name: Parkopedia Ingestor API
  slug: parkopedia-ingestor-api-api
- description: The photos API from Parkopedia, for photos.
  name: Parkopedia Photos API
  slug: parkopedia-photos-api
artifact_total: 14
common:
- group: agent
  href: https://artifacts.apis.io/parkopedia/agentic-access/parkopedia-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/parkopedia-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/parkopedia/rules/parkopedia-rules.yml
  title: ''
  type: Spectral
  url: rules/parkopedia-rules.yml
- group: design
  href: https://artifacts.apis.io/parkopedia/json-ld/parkopedia-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/parkopedia-context.jsonld
- group: design
  href: https://artifacts.apis.io/parkopedia/vocabulary/parkopedia-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/parkopedia-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/parkopedia/data-model/parkopedia-data-model.yml
  title: ''
  type: DataModel
  url: data-model/parkopedia-data-model.yml
- group: design
  href: https://artifacts.apis.io/parkopedia/errors/parkopedia-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/parkopedia-problem-types.yml
- group: design
  href: https://artifacts.apis.io/parkopedia/conformance/parkopedia-conformance.yml
  title: ''
  type: Conformance
  url: conformance/parkopedia-conformance.yml
- group: other
  href: https://artifacts.apis.io/parkopedia/hosts/parkopedia-hosts.yml
  title: ''
  type: Hosts
  url: hosts/parkopedia-hosts.yml
- group: other
  href: https://artifacts.apis.io/parkopedia/vendors/parkopedia-vendors.yml
  title: ''
  type: Vendors
  url: vendors/parkopedia-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.parkopedia.com/terms-and-conditions/
- group: company
  title: ''
  type: Newsroom
  url: https://business.parkopedia.com/media
- group: auth
  href: https://artifacts.apis.io/parkopedia/authentication/parkopedia-authentication.yml
  title: ''
  type: Authentication
  url: authentication/parkopedia-authentication.yml
- group: commercial
  href: https://artifacts.apis.io/parkopedia/plans/parkopedia-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/parkopedia-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/parkopedia/rate-limits/parkopedia-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/parkopedia-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/parkopedia/finops/parkopedia-finops.yml
  title: ''
  type: FinOps
  url: finops/parkopedia-finops.yml
- group: auth
  href: https://artifacts.apis.io/parkopedia/security/parkopedia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/parkopedia-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://business.parkopedia.com/blog/rss.xml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Parkopedia
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/parkopedia
- group: company
  title: ''
  type: Website
  url: https://business.parkopedia.com/
- group: other
  title: ''
  type: Consumer Site
  url: https://www.parkopedia.com/
coverage:
  checked: '2026-12-10'
  detail: Root domain https://www.parkopedia.com returns HTTP 403 bot protection, blocking access to docs and API specifications.
  evidence:
  - status: 403
    url: https://www.parkopedia.com
  reason: js-rendered-docs
  state: unreadable
created: '2025-02-08'
description: Parkopedia provides comprehensive parking data and services for drivers, automotive manufacturers, and parking operators worldwide. Leveraging a global database of over 90 million parking spaces across 90 countries, the platform offers real‑time availability, pricing, and navigation integration. Its APIs enable developers to embed parking information into in‑car systems, mobile apps, and navigation platforms, supporting connected‑car ecosystems, EV charging locations, and indoor mapping solutions. The business also supplies analytics and data feeds for urban planning and mobility services, positioning itself as a leading source of parking intelligence.
finops:
- has_sources: false
  method: generated
  name: Parkopedia Finops
  primary_unit: request
  service_category: API
  slug: parkopedia-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/parkopedia.png
json_schemas:
- name: Body_photo_endpoint_photos_v1__provider_name__post
  property_count: 2
  slug: parkopedia-body-photo-endpoint-photos-v1-provider-name-post
- name: HealthCheckResponse
  property_count: 5
  slug: parkopedia-health-check-response
jsonld:
- class_count: 8
  name: Parkopedia Context
  property_count: 13
  slug: parkopedia-context
layout: provider
modified: '2026-04-28'
name: Parkopedia
nav: Providers
network: true
overview: 'Parkopedia publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Health API, Ingestor API, Photos API, and 1 more. Tagged areas include Parking, Connected Vehicles, Mobility, Mapping, and Location Data.


  The Parkopedia catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Parkopedia''s developer surface includes authentication, engineering blog, and 19 more developer resources.'
plans:
- name: Parkopedia Plans Pricing
  plan_count: 3
  slug: parkopedia-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 5
  name: Parkopedia Rate Limits
  slug: parkopedia-rate-limits
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Parkopedia API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: parkopedia-rules
score:
  band: thin
  composite: 32.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.06
      facet: regulatory
      mean: 15.1
      score: 14.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.2
  coverage:
    artifact_dirs: 25
    catalog_earned: 60.2
    catalog_earned_first_party: 0.0
    catalog_gap: 54.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 23.5
  facets:
    access_clarity: 14.9
    contract_governance: 22.0
    contract_quality: 61.0
    developer_ergonomics: 23.3
    discoverability: 58.9
    operational_transparency: 11.9
  previous_composite: 8.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.7
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: rising
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/parkopedia/parkopedia-2026-06-20T191413.png
security:
- kind: authentication
  name: Parkopedia Authentication
  slug: parkopedia-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Parkopedia Domain Security
  slug: parkopedia-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: parkopedia
tags:
- Parking
- Connected Vehicles
- Mobility
- Mapping
- Location Data
website: https://business.parkopedia.com/
---
