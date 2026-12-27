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
  band: agent-aware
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
    mcp_server: platform
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://www.seurat.com/
- group: company
  title: ''
  type: Blog
  url: https://www.seurat.com/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://www.seurat.com/blog-feed.xml
- group: company
  title: ''
  type: News
  url: https://www.seurat.com/news-updates
- group: operate
  title: ''
  type: PressReleases
  url: https://www.seurat.com/blog/categories/seurat-press-releases
- group: other
  title: ''
  type: WhitePapers
  url: https://www.seurat.com/white-papers
- group: operate
  title: ''
  type: FAQ
  url: https://www.seurat.com/seurat-faq
- group: operate
  title: ''
  type: Contact
  url: https://www.seurat.com/contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.seurat.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.seurat.com/privacy-policy
- group: other
  title: ''
  type: BrandAssets
  url: https://www.seurat.com/brand-assets
- group: company
  title: ''
  type: Investors
  url: https://www.seurat.com/for-investors
- group: company
  title: ''
  type: Jobs
  url: https://boards.greenhouse.io/seurat
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/seurat-technologies/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UCeIqe1rqv7GzkfdZHoltL-A
- group: agent
  href: https://artifacts.apis.io/seurat/llms/seurat-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/seurat-llms.txt
- group: agent
  href: https://artifacts.apis.io/seurat/mcp/seurat-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/seurat-mcp.yml
- group: auth
  href: https://artifacts.apis.io/seurat/security/seurat-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/seurat-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/seurat/terms/seurat-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/seurat-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/seurat/privacy/seurat-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/seurat-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/seurat/eligibility/seurat-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/seurat-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/seurat/data-license/seurat-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/seurat-data-license.yml
coverage:
  checked: '2026-08-05'
  detail: Seurat Technologies sells 3D-printed metal parts, not software — the entire customer motion is an "upload your part for a quote" form, and the only machine-readable surface on www.seurat.com is the /llms.txt and /_api/mcp site MCP that Wix auto-generates for every site it hosts.
  evidence:
  - status: 200
    url: https://www.seurat.com/llms.txt
  - status: 200
    url: https://www.seurat.com/_api/mcp
  - status: 400
    url: https://www.seurat.com/.well-known/agent-card.json
  - note: Full page inventory (32 URLs) — no developer, docs, API-reference or portal page; and api./docs./developer./portal./app.seurat.com do not resolve in DNS.
    status: 200
    url: https://www.seurat.com/pages-sitemap.xml
  reason: not-a-software-company
  state: none
created: '2026-08-05'
description: Seurat Technologies is a Wilmington, Massachusetts contract manufacturer that produces high-volume metal parts using its proprietary Area Printing technology, a Laser Powderbed Fusion (LPBF) additive process that decouples print speed from resolution and is positioned as roughly 10x more productive than conventional LPBF. Seurat does not sell 3D printers; it sells parts, qualifying customer designs through its Area Printing Production (APP) qualification program and then mass-producing them at localized factories for consumer electronics, automotive, energy, aerospace and defense OEMs. The company markets its process on reshoring, supply-chain resilience, tariff resistance and decarbonization, and engages customers through a quote / upload-your-part motion rather than any developer-facing product.
image: https://static.wixstatic.com/media/953c5a_7e5f56c496714d66967a49d669bbef21~mv2.jpg/v1/fill/w_2500,h_1598,al_c/953c5a_7e5f56c496714d66967a49d669bbef21~mv2.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at www.seurat.com over HTTP; 9 tools listed.
  name: Seurat Technologies MCP Server
  slug: seurat-site-mcp
modified: '2026-08-05'
name: Seurat Technologies
nav: Providers
network: true
overview: 'Seurat Technologies is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, 3D Printing, Metal Manufacturing, Contract Manufacturing, and Industrial.


  Seurat Technologies'' developer surface includes engineering blog, product news, FAQ, YouTube channel, and 18 more developer resources.'
random_paper: 20
score:
  band: emerging
  composite: 11.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 12.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.6
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 60.0
    operational_transparency: 0.0
  previous_composite: 11.6
  provenance:
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/seurat/seurat-2026-09-02T155031.png
security:
- kind: domain-security
  name: Seurat Technologies Domain Security
  slug: seurat-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: seurat
tags:
- Company
- 3D Printing
- Metal Manufacturing
- Contract Manufacturing
- Industrial
- Aerospace
- Automotive
- Defense
- Reshoring
website: https://www.seurat.com/
---
