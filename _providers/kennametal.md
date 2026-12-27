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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/kennametal/hosts/kennametal-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/kennametal-hosts.yml
- group: build
  href: https://artifacts.apis.io/kennametal/integrations/kennametal-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/kennametal-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/kennametal/vendors/kennametal-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/kennametal-vendors.yml
- group: company
  title: ''
  type: Blog
  url: https://www.kennametal.com/blog/
- group: auth
  href: https://artifacts.apis.io/kennametal/security/kennametal-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kennametal-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/kennametal
- group: company
  title: ''
  type: Website
  url: https://www.kennametal.com
- group: other
  title: ''
  type: Online Services
  url: https://www.kennametal.com/us/en/services/online-services.html
created: '2026-03-24'
description: Kennametal is a leading provider of productivity solutions for metalworking, earth cutting, and wear components, coatings, and powders. Kennametal offers online integration services including Punch-Out / OCI (Open Catalog Interface), EDI, and a Product Data Portal for catalog and product information. The company serves a global customer base across aerospace, automotive, energy, and industrial sectors, delivering high‑performance tooling and engineered solutions that improve manufacturing efficiency and reduce operational costs. Kennametal’s digital platforms provide real‑time access to product data, specifications, and ordering capabilities, supporting modern supply‑chain integration and digital manufacturing initiatives.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/kennametal.png
layout: provider
modified: '2026-10-06'
name: Kennametal
nav: Providers
network: true
overview: 'Kennametal is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Metalworking, Manufacturing, Industrial, Tooling, and Punchout.


  Kennametal''s developer surface includes engineering blog and 7 more developer resources.'
press:
- date: ''
  title: Kennametal is leading the future of digital machining with ...
  url: https://www.facebook.com/KennametalInc/posts/kennametal-is-leading-the-future-of-digital-machining-with-ai-powered-solutions-/1191305929836967/
- date: ''
  title: Toolpath Closes Strategic Investment Round, Led by ...
  url: https://toolpath.com/blog/toolpath-closes-strategic-investment-round-led-by-kennametal
- date: ''
  title: Kennametal Turns to AM to Drive Growth, Product Innovation
  url: https://www.engineering.com/kennametal-turns-to-am-to-drive-growth-product-innovation/
- date: ''
  title: Kennametal Announces Strategic Investment in CAM AI ...
  url: https://investors.kennametal.com/news-releases/news-release-details/kennametal-announces-strategic-investment-cam-ai-software-leader
- date: ''
  title: Kennametal Announces Strategic Investment in CAM AI ...
  url: https://www.prnewswire.com/news-releases/kennametal-announces-strategic-investment-in-cam-ai-software-leader-toolpath-labs-to-advance-intelligent-machining-302463424.html
random_paper: 16
score:
  band: minimal
  composite: 3.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 5.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.51
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 3.5
  provenance: null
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
screenshot: https://apis.io/screenshots/kennametal/kennametal-2026-06-20T183951.png
security:
- kind: domain-security
  name: Kennametal Domain Security
  slug: kennametal-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: kennametal
tags:
- Metalworking
- Manufacturing
- Industrial
- Tooling
- Punchout
- OCI
- EDI
- Fortune 1000
website: https://www.kennametal.com
---
