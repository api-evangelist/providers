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
    mcp_server: verified
    mcp_tool_quality: half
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
  score: 10.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'The official React component package for embedding the Excalidraw canvas. Provides programmatic control over scene state, libraries, and serialized JSON. There is no Excalidraw REST API; integrations '
  name: '@excalidraw/excalidraw npm Package'
  slug: excalidraw-npm-package
artifact_total: 6
common:
- group: company
  title: ''
  type: Blog
  url: https://plus.excalidraw.com/blog
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/excalidraw/excalidraw/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/excalidraw/excalidraw/releases
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/excalidraw/excalidraw/blob/master/CONTRIBUTING.md
- group: auth
  href: https://artifacts.apis.io/excalidraw/security/excalidraw-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/excalidraw-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/excalidraw
- group: company
  title: ''
  type: Website
  url: https://excalidraw.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.excalidraw.com/
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/excalidraw/excalidraw
- group: commercial
  title: ''
  type: License
  url: https://github.com/excalidraw/excalidraw/blob/master/LICENSE
- group: other
  title: Excalidraw+
  type: CommercialOffering
  url: https://plus.excalidraw.com/
- group: commercial
  href: https://artifacts.apis.io/excalidraw/plans/excalidraw-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/excalidraw-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/excalidraw/rate-limits/excalidraw-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/excalidraw-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/excalidraw/finops/excalidraw-finops.yml
  title: ''
  type: FinOps
  url: finops/excalidraw-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://plus.excalidraw.com/feed.xml
created: '2026-05-08'
description: Excalidraw is an MIT-licensed virtual whiteboard with a hand-drawn aesthetic. Primary surfaces are the hosted web app at excalidraw.com and the @excalidraw/excalidraw npm package for embedding the canvas in other apps. There is no public REST API. Excalidraw+ is the commercial managed offering.
finops:
- has_sources: true
  method: generated
  name: Excalidraw Finops
  primary_unit: ''
  service_category: Collaboration
  slug: excalidraw-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/excalidraw.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.excalidraw.com over HTTP; 5 tools listed.
  name: Excalidraw MCP Server
  slug: excalidraw
modified: '2026-10-06'
name: Excalidraw
nav: Providers
network: true
overview: 'Excalidraw is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Collaboration, Whiteboard, Diagramming, Open Source, and Drawing.


  Excalidraw''s developer surface includes engineering blog, documentation, and 13 more developer resources.'
plans:
- name: Excalidraw Plans Pricing
  plan_count: 1
  slug: excalidraw-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 1
  name: Excalidraw Rate Limits
  slug: excalidraw-rate-limits
score:
  band: emerging
  composite: 13.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.6
      facet: regulatory
      mean: 15.1
      score: 4.4
      weight: 0.15
    - against: base
      contribution: 3.88
      facet: open_source
      score: 50.0
      weight: 0.1
    base: 11.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.51
  coverage:
    artifact_dirs: 10
    catalog_earned: 41.0
    catalog_earned_first_party: 0.0
    catalog_gap: 74.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 68.3
    operational_transparency: 23.8
  open_source:
    applies: true
    score: 50.0
  previous_composite: 13.5
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/excalidraw/excalidraw-2026-06-20T180922.png
security:
- kind: domain-security
  name: Excalidraw Domain Security
  slug: excalidraw-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: excalidraw
tags:
- Collaboration
- Whiteboard
- Diagramming
- Open Source
- Drawing
website: https://excalidraw.com/
---
