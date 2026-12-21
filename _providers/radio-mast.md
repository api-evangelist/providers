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
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.1
  scored_at: '2026-12-20'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Radio Mast Agentic Access
  operation_count: 8
  slug: radio-mast-agentic-access
  summary_line: 8 operations
api_count: 1
apis:
- baseURL: https://api.radiomast.io/v1
  baseurl_source: declared
  description: The Analytics API from Radio Mast — 3 operation(s) for analytics.
  name: Radio Mast Analytics API
  slug: radio-mast-analytics-api
- baseURL: https://api.radiomast.io/v1
  baseurl_source: declared
  description: The Listener Pools API from Radio Mast — 1 operation(s) for listener pools.
  name: Radio Mast Listener Pools API
  slug: radio-mast-listener-pools-api
- baseURL: https://api.radiomast.io/v1
  baseurl_source: declared
  conformant_ops: 0
  description: The Radio Mast API API from Radio Mast — 1 operation(s) for radio mast api.
  name: Radio Mast Radio Mast API
  slug: radio-mast-radio-mast-api-api
- baseURL: https://api.radiomast.io/v1
  baseurl_source: declared
  description: The Radio Stations API from Radio Mast — 1 operation(s) for radio stations.
  name: Radio Mast Radio Stations API
  slug: radio-mast-radio-stations-api
- baseURL: https://api.radiomast.io/v1
  baseurl_source: declared
  description: The Radio Streams API from Radio Mast — 2 operation(s) for radio streams.
  name: Radio Mast Radio Streams API
  slug: radio-mast-radio-streams-api
artifact_total: 18
collections:
- collection_type: open
  name: Radio Mast Analytics API
  slug: open-radio-mast-analytics-api
- collection_type: open
  name: Radio Mast Analytics Listener Pools API
  slug: open-radio-mast-listener-pools-api
- collection_type: open
  name: Radio Mast Analytics Radio Mast API API
  slug: open-radio-mast-radio-mast-api-api
- collection_type: open
  name: Radio Mast Analytics Radio Stations API
  slug: open-radio-mast-radio-stations-api
- collection_type: open
  name: Radio Mast Analytics Radio Streams API
  slug: open-radio-mast-radio-streams-api
- collection_type: open
  name: Radio Mast API
  slug: open-radio-mast
common:
- group: commercial
  href: https://artifacts.apis.io/radio-mast/plans/radio-mast-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/radio-mast-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/radio-mast/rate-limits/radio-mast-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/radio-mast-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/radio-mast/finops/radio-mast-finops.yml
  title: ''
  type: FinOps
  url: finops/radio-mast-finops.yml
- group: company
  title: ''
  type: Website
  url: https://radiomast.io
- group: other
  href: https://artifacts.apis.io/radio-mast/capabilities/radio-mast-capability-edges.yml
  title: Radio Mast Business Capability Map
  type: CapabilityMap
  url: capabilities/radio-mast-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/radio-mast/agentic-access/radio-mast-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/radio-mast-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/radio-mast/security/radio-mast-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/radio-mast-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/radio-mast/authentication/radio-mast-authentication.yml
  title: ''
  type: Authentication
  url: authentication/radio-mast-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/radiomastinc
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/radiomast
- group: company
  title: ''
  type: Blog
  url: https://www.radiomast.io/blog
coverage:
  checked: '2026-12-20'
  detail: Documentation pages are reachable but no OpenAPI/AsyncAPI/GraphQL spec was found after probing common spec URLs.
  evidence:
  - status: 302
    url: https://api.radiomast.io/openapi.json
  - status: 302
    url: https://api.radiomast.io/v1/openapi.yaml
  reason: no-machine-readable-spec
  state: unreadable
created: '2025-02-12'
description: The Radio Mast API allows you to integrate Radio Mast functionality into your app or website, including streaming network management, stream monitoring, listener analytics, and encoder credentials.
finops:
- has_sources: false
  method: generated
  name: Radio Mast Finops
  primary_unit: request
  service_category: API
  slug: radio-mast-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/radio-mast.png
layout: provider
modified: '2026-09-16'
name: Radio Mast
nav: Providers
network: true
overview: 'Radio Mast publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Analytics API, Listener Pools API, Radio Mast API, and 2 more. Tagged areas include Radio, Streaming, Analytics, Audio, and Broadcasting.


  The Radio Mast catalog on APIs.io includes 1 Spectral governance ruleset.


  Radio Mast''s developer surface includes authentication, engineering blog, and 9 more developer resources.'
plans:
- name: Radio Mast Plans Pricing
  plan_count: 3
  slug: radio-mast-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 5
  name: Radio Mast Rate Limits
  slug: radio-mast-rate-limits
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Radio Mast API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: radio-mast-rules
score:
  band: emerging
  composite: 25.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    base: 26.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.73
  coverage:
    artifact_dirs: 16
    catalog_earned: 42.5
    catalog_earned_first_party: 0.0
    catalog_gap: 72.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.3
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 48.0
    developer_ergonomics: 23.3
    discoverability: 57.1
    operational_transparency: 11.9
  previous_composite: 25.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/radio-mast/radio-mast-2026-06-20T192524.png
security:
- kind: authentication
  name: Radio Mast Authentication
  slug: radio-mast-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Radio Mast Domain Security
  slug: radio-mast-domain-security
  summary_line: TLSv1.2 · DNSSEC · DMARC
slug: radio-mast
tags:
- Radio
- Streaming
- Analytics
- Audio
- Broadcasting
website: https://radiomast.io
---
