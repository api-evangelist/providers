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
- description: Merbridge uses eBPF to accelerate service mesh data planes by replacing iptables-based traffic interception and shortening the datapath between sidecars and services. It is a CNCF Sandbox project comp
  name: Merbridge
  slug: merbridge
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/merbridge/plans/merbridge-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/merbridge-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/merbridge/rate-limits/merbridge-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/merbridge-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/merbridge/finops/merbridge-finops.yml
  title: ''
  type: FinOps
  url: finops/merbridge-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/merbridge/merbridge/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/merbridge/merbridge/releases
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/merbridge/merbridge/blob/main/CODE_OF_CONDUCT.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/merbridge/merbridge/blob/main/LICENSE
- group: auth
  href: https://artifacts.apis.io/merbridge/security/merbridge-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/merbridge-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://merbridge.io/
- group: docs
  title: ''
  type: Documentation
  url: https://merbridge.io/docs/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/merbridge
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/merbridge/merbridge
- group: company
  title: ''
  type: Blog
  url: https://merbridge.io/blog/
- group: operate
  title: ''
  type: Slack
  url: https://join.slack.com/t/merbridge/shared_invite/zt-11uc3z0w7-DMyv42eQ6s5YUxO5mZ5hwQ
- group: other
  title: ''
  type: Group
  url: https://groups.google.com/g/merbridge
- group: commercial
  href: https://artifacts.apis.io/merbridge/terms/merbridge-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/merbridge-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/merbridge/data-license/merbridge-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/merbridge-data-license.yml
created: '2026-04-28'
description: Merbridge is an open source, eBPF-based service mesh acceleration tool that replaces iptables rules with eBPF traffic interception and uses msg_redirect to shorten the datapath between sidecars and services. It is a CNCF Sandbox project and supports Istio, Linkerd2, and Kuma.
finops:
- has_sources: false
  method: generated
  name: Merbridge Finops
  primary_unit: request
  service_category: API
  slug: merbridge-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/merbridge.png
layout: provider
modified: '2026-04-28'
name: Merbridge
nav: Providers
network: true
overview: 'Merbridge is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include CNCF, eBPF, Networking, Performance, and Service Mesh.


  Merbridge''s developer surface includes documentation, engineering blog, and 15 more developer resources.'
plans:
- name: Merbridge Plans Pricing
  plan_count: 3
  slug: merbridge-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 5
  name: Merbridge Rate Limits
  slug: merbridge-rate-limits
score:
  band: emerging
  composite: 15.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    - against: base
      contribution: 2.51
      facet: open_source
      score: 40.0
      weight: 0.1
    base: 14.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.34
  coverage:
    artifact_dirs: 11
    catalog_earned: 38.0
    catalog_earned_first_party: 0.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 57.1
    operational_transparency: 26.2
  open_source:
    applies: true
    score: 40.0
  previous_composite: 15.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/merbridge/merbridge-2026-06-20T185149.png
security:
- kind: domain-security
  name: Merbridge Domain Security
  slug: merbridge-domain-security
  summary_line: TLSv1.3 · DNSSEC
slug: merbridge
tags:
- CNCF
- eBPF
- Networking
- Performance
- Service Mesh
website: https://merbridge.io/
---
