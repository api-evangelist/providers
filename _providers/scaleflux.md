---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    cli: quarter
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 1.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/scaleflux/security/scaleflux-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scaleflux-domain-security.yml
- group: build
  href: https://artifacts.apis.io/scaleflux/packages/scaleflux-packages.yml
  title: ''
  type: Packages
  url: packages/scaleflux-packages.yml
- group: build
  href: https://artifacts.apis.io/scaleflux/cli/scaleflux-cli.yml
  title: ''
  type: CLI
  url: cli/scaleflux-cli.yml
- group: design
  href: https://artifacts.apis.io/scaleflux/conformance/scaleflux-conformance.yml
  title: ''
  type: Conformance
  url: conformance/scaleflux-conformance.yml
- group: agent
  href: https://artifacts.apis.io/scaleflux/llms/scaleflux-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/scaleflux-llms.txt
- group: company
  title: ''
  type: Website
  url: https://scaleflux.com/
- group: other
  title: ''
  type: Products
  url: https://scaleflux.com/products/
- group: company
  title: ''
  type: Blog
  url: https://scaleflux.com/category/blog/
- group: company
  title: ''
  type: News
  url: https://scaleflux.com/about/news/
- group: other
  title: ''
  type: Resources
  url: https://scaleflux.com/resources/
- group: operate
  title: ''
  type: FAQ
  url: https://scaleflux.com/faqs/
- group: operate
  title: ''
  type: Support
  url: https://scaleflux.com/contact-us/
- group: company
  title: ''
  type: Partners
  url: https://scaleflux.com/partners/
- group: company
  title: ''
  type: Careers
  url: https://scaleflux.com/about/careers/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://scaleflux.com/privacy-policy/
- group: company
  title: ''
  type: About
  url: https://scaleflux.com/about/
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/scaleflux_stock/
created: '2026-08-02'
description: 'ScaleFlux is a semiconductor and systems company, founded in 2014 and headquartered in Milpitas / San Jose, California, that designs enterprise NVMe SSD controllers, computational storage drives and CXL memory products. Its FX-series SoC controllers (SFX 3016, FX 5016) embed transparent hardware compression, so drives such as the CSD 2000, CSD 3000 and CSD 5000 series present substantially more logical than physical capacity while offloading compression and data-shaping work from the host CPU. The company also ships non-compressing NSD drives and CXL memory expansion silicon aimed at AI, cloud and database infrastructure. ScaleFlux is a hardware vendor rather than a web-API provider: it publishes no public REST, GraphQL or webhook API. Its programmable surface is the NVMe standard command set plus the vendor-specific "sfx" extensions shipped as an upstream plugin in linux-nvme/nvme-cli (sfx-nvme), together with kernel driver and utility packages distributed through packagecloud.io.'
image: https://kinlane-productions2.s3.amazonaws.com/api-evangelist-site/api-evangelist-logo.png
layout: provider
modified: '2026-08-02'
name: ScaleFlux
nav: Providers
network: true
overview: 'ScaleFlux is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Storage, Hardware, Semiconductors, and Computational Storage.


  ScaleFlux''s developer surface includes CLI, engineering blog, product news, FAQ, support, and 12 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 12.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.68
      facet: regulatory
      mean: 15.1
      score: 10.6
      weight: 0.15
    base: 12.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.18
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 12.2
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/scaleflux/scaleflux-2026-10-11T192532.png
security:
- kind: domain-security
  name: ScaleFlux Domain Security
  slug: scaleflux-domain-security
  summary_line: TLSv1.3 · DMARC
slug: scaleflux
tags:
- Company
- Storage
- Hardware
- Semiconductors
- Computational Storage
- NVMe
- SSD
- CXL
- Data Center
- Infrastructure
website: https://scaleflux.com/
---
