---
access_model:
  confidence: low
  gated_conflict: 'x-api-posture: private but 2 published API entries'
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Internal high-throughput microbial discovery platform that screens soil microbiomes and uses computational analysis to identify naturally occurring microbial consortia for agriculture and carbon seque
  name: Pluton Discovery Platform
  slug: discovery-platform
- description: Sun-powered, soil-surface biological nutrient delivery system in which photosynthetic microbial consortia fix atmospheric nitrogen and mobilize phosphorus. Field-validated and in active development; n
  name: Biological Nitrogen System
  slug: biological-nitrogen-system
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/pluton-biosciences/plans/pluton-biosciences-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pluton-biosciences-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/pluton-biosciences/rate-limits/pluton-biosciences-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pluton-biosciences-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/pluton-biosciences/finops/pluton-biosciences-finops.yml
  title: ''
  type: FinOps
  url: finops/pluton-biosciences-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.plutonbio.com/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://www.plutonbio.com/blog-feed.xml
- group: auth
  href: https://artifacts.apis.io/pluton-biosciences/security/pluton-biosciences-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pluton-biosciences-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.plutonbio.com/
- group: operate
  title: ''
  type: Contact
  url: https://www.plutonbio.com/contact-us
- group: other
  title: ''
  type: Email
  url: mailto:contact@plutonbio.com
- group: agent
  title: ''
  type: LlmsText
  url: https://plutonbio.com/llms.txt
created: '2026-05-23'
description: 'Pluton Biosciences is a microbial discovery company that uses a proprietary Discovery Platform - high-throughput soil microbiome screening combined with computational analysis - to find naturally occurring microbial consortia for agriculture and carbon sequestration. Its lead product is a Biological Nitrogen System: photosynthetic microbial consortia that operate at the soil surface to fix atmospheric nitrogen and mobilize phosphorus. Pluton is a research-and-product company, not an API company; it has no public developer portal. Partnership and licensing inquiries are handled directly.'
finops:
- has_sources: false
  method: generated
  name: Pluton Biosciences Finops
  primary_unit: ''
  service_category: API
  slug: pluton-biosciences-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/pluton-biosciences.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.plutonbio.com over HTTP; 10 tools listed.
  name: Pluton Biosciences MCP Server
  slug: pluton-biosciences
modified: '2026-10-06'
name: Pluton Biosciences
nav: Providers
network: true
overview: 'Pluton Biosciences is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Agriculture, AgTech, Biotechnology, Microbials, and Soil Carbon.


  Pluton Biosciences'' developer surface includes engineering blog and 9 more developer resources.'
plans:
- name: Pluton Biosciences Plans Pricing
  plan_count: 1
  slug: pluton-biosciences-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 2
  name: Pluton Biosciences Rate Limits
  slug: pluton-biosciences-rate-limits
score:
  band: minimal
  composite: 6.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 8.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.84
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 2.3
    discoverability: 66.7
    operational_transparency: 4.8
  previous_composite: 6.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pluton-biosciences/pluton-biosciences-2026-06-20T191815.png
security:
- kind: domain-security
  name: Pluton Biosciences Domain Security
  slug: pluton-biosciences-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pluton-biosciences
tags:
- Agriculture
- AgTech
- Biotechnology
- Microbials
- Soil Carbon
- Discovery Platform
website: https://www.plutonbio.com/
---
