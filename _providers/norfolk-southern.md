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
    operation_distinctiveness: na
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
  score: 17.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Norfolk Southern Agentic Access
  operation_count: 3
  slug: norfolk-southern-agentic-access
  summary_line: 3 operations
api_count: 1
apis:
- description: Track a shipment's progress on its planned route with its current ETA, future movements, and completed movements.
  name: Norfolk Southern Trip Plan API
  slug: trip-plan
- description: Access gate receipt data, terminal, and driver information, as well as the pickup numbers for equipment.
  name: Norfolk Southern Gate Receipts API
  slug: gate-receipts
- baseURL: https://api.nscorp.com
  baseurl_source: declared
  description: Terminal gate receipt data and equipment information.
  name: Norfolk Southern Gate Receipts API
  slug: norfolk-southern-gate-receipts-api
- baseURL: https://api.nscorp.com
  baseurl_source: declared
  description: Real-time shipment location and status tracking.
  name: Norfolk Southern Shipment Status API
  slug: norfolk-southern-shipment-status-api
- baseURL: https://api.nscorp.com
  baseurl_source: declared
  description: Shipment route progress and ETA tracking.
  name: Norfolk Southern Trip Plan API
  slug: norfolk-southern-trip-plan-api
artifact_total: 14
collections:
- collection_type: open
  name: Norfolk Southern Shipment Status Gate Receipts API
  slug: open-norfolk-southern-gate-receipts-api
- collection_type: open
  name: Norfolk Southern Gate Receipts Shipment Status API
  slug: open-norfolk-southern-shipment-status-api
- collection_type: open
  name: Norfolk Southern Shipment Status Gate Receipts Trip Plan API
  slug: open-norfolk-southern-trip-plan-api
common:
- group: commercial
  href: https://artifacts.apis.io/norfolk-southern/plans/norfolk-southern-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/norfolk-southern-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/norfolk-southern/rate-limits/norfolk-southern-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/norfolk-southern-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/norfolk-southern/finops/norfolk-southern-finops.yml
  title: ''
  type: FinOps
  url: finops/norfolk-southern-finops.yml
- group: other
  href: https://artifacts.apis.io/norfolk-southern/capabilities/norfolk-southern-capability-edges.yml
  title: Norfolk Southern Business Capability Map
  type: CapabilityMap
  url: capabilities/norfolk-southern-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/norfolk-southern/agentic-access/norfolk-southern-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/norfolk-southern-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/norfolk-southern/security/norfolk-southern-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/norfolk-southern-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Norfolk-Southern
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/norfolk-southern
- group: start
  title: ''
  type: Portal
  url: https://developer.nscorp.com/
- group: company
  title: ''
  type: Website
  url: https://www.norfolksouthern.com/
- group: other
  title: ''
  type: Innovation
  url: https://www.norfolksouthern.com/en/innovation
- group: operate
  title: ''
  type: Support
  url: mailto:CSHelpDesk@NSCORP.COM
created: '2025-03-01'
description: Norfolk Southern Corporation is one of the nation's premier transportation companies, operating approximately 19,300 route miles in 22 states and the District of Columbia. Norfolk Southern offers an API Resource Platform (ApiHub) providing real-time visibility into shipment status, trip plans, and gate receipts.
finops:
- has_sources: true
  method: generated
  name: Norfolk Southern Finops
  primary_unit: request
  service_category: Freight Rail / Logistics
  slug: norfolk-southern-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/norfolk-southern.png
layout: provider
modified: '2026-05-19'
name: Norfolk Southern
nav: Providers
network: true
overview: 'Norfolk Southern publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Gate Receipts API, Shipment Status API, Trip Plan API, and 2 more. Tagged areas include Freight, Logistics, Railroad, Shipping, and Transportation.


  The Norfolk Southern catalog on APIs.io includes 1 Spectral governance ruleset.


  Norfolk Southern''s developer surface includes developer portal, support, and 10 more developer resources.'
plans:
- name: Norfolk Southern Plans Pricing
  plan_count: 1
  slug: norfolk-southern-plans-pricing
press:
- date: ''
  title: Safety Technology
  url: https://www.norfolksouthern.com/en/innovation/technology/advancing-safety
- date: ''
  title: Union Pacific-Norfolk Southern Merger Unlikely to Derail ...
  url: https://www.americanactionforum.org/press-release/union-pacific-norfolk-southern-merger-unlikely-to-derail-competition/
- date: ''
  title: How Norfolk Southern is Using AI to Help 'Move the US ...
  url: https://www.innovationleader.com/transportation/how-norfolk-southern-is-using-ai-to-help-move-the-us-economy/
- date: ''
  title: Norfolk Southern launches AI train inspection technology
  url: https://www.prnewswire.com/news-releases/norfolk-southern-launches-ai-train-inspection-technology-301968329.html
- date: ''
  title: Team NS 🤝 AI = A Safer Railroad 🚂 Working together ...
  url: https://www.facebook.com/norfolksouthern/posts/team-ns-ai-a-safer-railroad-working-together-by-combining-cutting-edge-tech-with/1156061903216994/
random_paper: 16
rate_limits:
- limit_count: 1
  name: Norfolk Southern Rate Limits
  slug: norfolk-southern-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Norfolk Southern API Rules
  rule_count: 49
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 1
  slug: norfolk-southern-rules
score:
  band: emerging
  composite: 25.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 27.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.79
  coverage:
    artifact_dirs: 16
    catalog_earned: 48.5
    catalog_earned_first_party: 0.0
    catalog_gap: 66.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 13.6
    contract_quality: 53.3
    developer_ergonomics: 14.0
    discoverability: 66.1
    operational_transparency: 9.5
  previous_composite: 25.8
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
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/norfolk-southern/norfolk-southern-2026-06-20T190408.png
security:
- kind: domain-security
  name: Norfolk Southern Domain Security
  slug: norfolk-southern-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: norfolk-southern
tags:
- Freight
- Logistics
- Railroad
- Shipping
- Transportation
- Fortune 500
website: https://www.norfolksouthern.com/
---
