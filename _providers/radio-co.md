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
  name: Radio.co Agentic Access
  operation_count: 3
  slug: radio-co-agentic-access
  summary_line: 3 operations
api_count: 1
apis:
- baseURL: https://public.radio.co
  baseurl_source: declared
  description: Station status and metadata endpoints
  name: Radio.co Station API
  slug: radio-co-station-api
- baseURL: https://public.radio.co
  baseurl_source: declared
  description: Currently playing track information
  name: Radio.co Track API
  slug: radio-co-track-api
artifact_total: 11
collections:
- collection_type: open
  name: Radio.co Public Station API
  slug: open-radio-co-station-api
- collection_type: open
  name: Radio.co Public Station Track API
  slug: open-radio-co-track-api
- collection_type: open
  name: Radio.co Public API
  slug: open-radio-co
common:
- group: commercial
  href: https://artifacts.apis.io/radio-co/plans/radio-co-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/radio-co-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/radio-co/rate-limits/radio-co-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/radio-co-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/radio-co/finops/radio-co-finops.yml
  title: ''
  type: FinOps
  url: finops/radio-co-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.radio.co/
- group: agent
  href: https://artifacts.apis.io/radio-co/agentic-access/radio-co-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/radio-co-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/radio-co/security/radio-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/radio-co-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/radiodotco
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/radio-co
- group: build
  title: ''
  type: Integrations
  url: https://www.radio.co/marketplace
- group: agent
  title: ''
  type: LlmsText
  url: https://www.radio.co/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://www.radio.co/blog
created: '2025-02-12'
description: Your toolset for creating bespoke players. Showcase your station to fit your website, apps, and beyond.
finops:
- has_sources: false
  method: generated
  name: Radio.co Finops
  primary_unit: request
  service_category: API
  slug: radio-co-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/radio-co.png
layout: provider
modified: '2026-05-19'
name: Radio.co
nav: Providers
network: true
overview: 'Radio.co publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Station API and Track API. Tagged areas include Radio, Streaming, Audio, and Music.


  The Radio.co catalog on APIs.io includes 1 Spectral governance ruleset.


  Radio.co''s developer surface includes engineering blog and 10 more developer resources.'
plans:
- name: Radio.co Plans Pricing
  plan_count: 3
  slug: radio-co-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 5
  name: Radio.co Rate Limits
  slug: radio-co-rate-limits
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Radio.co API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: radio-co-rules
score:
  band: emerging
  composite: 22.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 24.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.21
  coverage:
    artifact_dirs: 16
    catalog_earned: 37.5
    catalog_earned_first_party: 0.0
    catalog_gap: 77.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 47.3
    developer_ergonomics: 11.6
    discoverability: 55.4
    operational_transparency: 11.9
  previous_composite: 22.2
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
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/radio-co/radio-co-2026-06-20T192532.png
security:
- kind: domain-security
  name: Radio.co Domain Security
  slug: radio-co-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: radio-co
tags:
- Radio
- Streaming
- Audio
- Music
website: https://www.radio.co/
---
