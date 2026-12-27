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
- description: The Avocode REST API provided programmatic access to projects, design files, shared screens, annotations, and design spec data, enabling integrations with third-party tools and automation of design-to
  name: Avocode API
  slug: avocode-api
artifact_total: 6
common:
- group: company
  title: ''
  type: Blog
  url: https://avocode.com/blog/
- group: auth
  href: https://artifacts.apis.io/avocode/security/avocode-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/avocode-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://avocode.com/
- group: docs
  title: ''
  type: Documentation
  url: https://avocode.com/integrations
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/avocode
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/avocode-inc-
- group: company
  title: ''
  type: Blog
  url: https://blog.avocode.com
- group: commercial
  title: ''
  type: Pricing
  url: https://avocode.com/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://avocode.statuspage.io
- group: other
  title: ''
  type: X
  url: https://x.com/avocode
- group: commercial
  href: https://artifacts.apis.io/avocode/plans/avocode-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/avocode-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/avocode/rate-limits/avocode-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/avocode-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/avocode/finops/avocode-finops.yml
  title: ''
  type: FinOps
  url: finops/avocode-finops.yml
created: '2026-06-13'
description: Avocode was a design handoff platform with a REST API for managing projects, design files, shared screens, annotations, and design spec exports for developer-designer collaboration. Acquired by Ceros in October 2021 and sunset on October 1, 2023, Avocode supported design files from Sketch, Figma, Adobe XD, Photoshop, and Illustrator, enabling developers to inspect designs, extract CSS, SVG, image assets, fonts, and colors without requiring access to the original design tools.
finops:
- has_sources: false
  method: generated
  name: Avocode Finops
  primary_unit: ''
  service_category: ''
  slug: avocode-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/avocode.png
jsonld:
- class_count: 0
  name: Avocode Context
  property_count: 9
  slug: avocode-context
layout: provider
modified: '2026-10-06'
name: Avocode
nav: Providers
network: true
overview: 'Avocode is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Design, Design Handoff, Developer Collaboration, Inspect, and Design Files.


  The Avocode catalog on APIs.io includes 1 JSON-LD context.


  Avocode''s developer surface includes engineering blog, documentation, pricing, and 10 more developer resources.'
plans:
- name: Avocode Plans Pricing
  plan_count: 2
  slug: avocode-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 3
  name: Avocode Rate Limits
  slug: avocode-rate-limits
score:
  band: minimal
  composite: 11.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.07
      facet: regulatory
      mean: 15.1
      score: 8.0
      weight: 0.15
    base: 12.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.13
  coverage:
    artifact_dirs: 10
    catalog_earned: 42.0
    catalog_earned_first_party: 0.0
    catalog_gap: 73.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 7.9
    developer_ergonomics: 1.2
    discoverability: 57.1
    operational_transparency: 26.2
  previous_composite: 11.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/avocode/avocode-2026-06-20T172727.png
security:
- kind: domain-security
  name: Avocode Domain Security
  slug: avocode-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: avocode
tags:
- Design
- Design Handoff
- Developer Collaboration
- Inspect
- Design Files
- Sketch
- Figma
- Adobe XD
- CSS Export
website: https://avocode.com/
---
