---
access_model:
  confidence: low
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
- baseURL: https://www.taranis.com
  baseurl_source: spec
  description: 'Leaf-level crop intelligence delivered through the AcreForward platform using submillimeter aerial imagery and computer vision to detect weeds, insect damage, disease pressure, nutrient deficiencies, '
  name: Taranis Crop Intelligence
  slug: taranis-crop-intelligence
- baseURL: https://www.taranis.com
  baseurl_source: spec
  description: Field health imagery, agronomic insights, and Yield Impact reporting that convert leaf-level observations into measurable bushel and yield outcomes, surfaced through the Taranis web dashboard and mobi
  name: Taranis Imagery and Insights
  slug: taranis-imagery-insights
- baseURL: https://www.taranis.com
  baseurl_source: spec
  description: Generative AI agronomy engine that contextualizes Taranis leaf-level data with weather, machinery, and research data to generate product, nutrient, and input recommendations. Exposed as an in-platform
  name: Taranis Ag Assistant
  slug: taranis-ag-assistant
- baseURL: https://www.taranis.com
  baseurl_source: spec
  description: Channel and data partnerships (e.g., Syngenta Crop Protection, Ag Partners / Nutrien) and ingestion of machinery and weather data that power AcreForward. These are commercial and operational integrati
  name: Taranis Platform Integrations
  slug: taranis-platform-integrations
artifact_total: 9
collections:
- collection_type: open
  name: Taranis API
  slug: open-taranis
common:
- group: auth
  href: https://artifacts.apis.io/taranis/security/taranis-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/taranis-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/taranis-visual
- group: company
  title: ''
  type: Website
  url: https://www.taranis.com/
- group: docs
  title: ''
  type: Documentation
  url: https://knowledge.taranis.ag/portal/en/kb
- group: commercial
  href: https://artifacts.apis.io/taranis/plans/taranis-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/taranis-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/taranis/rate-limits/taranis-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/taranis-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/taranis/finops/taranis-finops.yml
  title: ''
  type: FinOps
  url: finops/taranis-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.taranis.com/feed/
created: '2026-06-20'
description: Taranis is an AI-powered crop intelligence company that delivers full-service, leaf-level aerial scouting for agricultural advisors, retailers, and growers. Its AcreForward platform captures submillimeter drone and satellite imagery and applies computer vision and generative AI (Ag Assistant) to detect weeds, pests, disease, nutrient deficiencies, and stand counts, turning insights into measurable yield outcomes. Taranis is delivered as a closed SaaS platform (web dashboard and mobile apps); no public or partner developer API is documented as of this writing.
finops:
- has_sources: true
  method: generated
  name: Taranis Finops
  primary_unit: ''
  service_category: Analytics
  slug: taranis-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/taranis.png
layout: provider
modified: '2026-06-20'
name: Taranis
nav: Providers
network: true
overview: 'Taranis publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Crop Intelligence, Imagery and Insights, Ag Assistant, and 1 more. Tagged areas include Agriculture, AgTech, Crop Intelligence, Computer Vision, and Aerial Scouting.


  Taranis'' developer surface includes documentation, engineering blog, and 6 more developer resources.'
plans:
- name: Taranis Plans Pricing
  plan_count: 2
  slug: taranis-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 2
  name: Taranis Rate Limits
  slug: taranis-rate-limits
score:
  band: emerging
  composite: 16.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.8
      facet: regulatory
      mean: 15.1
      score: 3.1
      weight: 0.15
    base: 18.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.66
  coverage:
    artifact_dirs: 12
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
    discoverability: 57.1
    operational_transparency: 4.8
  previous_composite: 16.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/taranis/taranis-2026-06-20T194922.png
security:
- kind: domain-security
  name: Taranis Domain Security
  slug: taranis-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: taranis
tags:
- Agriculture
- AgTech
- Crop Intelligence
- Computer Vision
- Aerial Scouting
- Precision Agriculture
website: https://www.taranis.com/
---
