---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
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
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 11.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: A live, anonymous Model Context Protocol endpoint served from aetherAI's own host. It exposes nine tools over JSON-RPC 2.0 (streamable HTTP) for reading business details, searching site content, brows
  name: aetherAI Site MCP
  slug: aetherai-site-mcp
artifact_total: 6
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.aetherai.com/blog-feed.xml
- group: auth
  href: https://artifacts.apis.io/aetherai/security/aetherai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aetherai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.aetherai.com/
- group: agent
  href: https://artifacts.apis.io/aetherai/mcp/aetherai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/aetherai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/aetherai/llms/aetherai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aetherai-llms.txt
- group: auth
  href: https://artifacts.apis.io/aetherai/authentication/aetherai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aetherai-authentication.yml
- group: design
  href: https://artifacts.apis.io/aetherai/conventions/aetherai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/aetherai-conventions.yml
- group: design
  href: https://artifacts.apis.io/aetherai/conformance/aetherai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aetherai-conformance.yml
- group: auth
  href: https://artifacts.apis.io/aetherai/conformance/aetherai-conformance.yml
  title: ''
  type: Compliance
  url: conformance/aetherai-conformance.yml
- group: build
  href: https://artifacts.apis.io/aetherai/packages/aetherai-packages.yml
  title: ''
  type: Packages
  url: packages/aetherai-packages.yml
- group: commercial
  href: https://artifacts.apis.io/aetherai/plans/aetherai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aetherai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/aetherai/rate-limits/aetherai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/aetherai-rate-limits.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aetherAI
- group: company
  title: ''
  type: Blog
  url: https://www.aetherai.com/news
- group: operate
  title: ''
  type: Support
  url: https://www.aetherai.com/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.aetherai.com/privacypolicy
- group: start
  title: ''
  type: Login
  url: https://demo.aetherai.com/dpai/login/
- group: company
  title: ''
  type: InvestorRelations
  url: https://www.aetherai.com/investorpage
- group: other
  href: https://artifacts.apis.io/aetherai/privacy/aetherai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aetherai-privacy-policy.yml
coverage:
  checked: '2026-09-12'
  detail: aetherAI sells FDA-cleared digital-pathology software (aetherSlide, aetherWeb, Hema, Endo, Ortho) only as an end-user clinical product — there is no developer program, no developer portal, no OpenAPI and no API documentation on any host, and the DPAI application at demo.aetherai.com is a login-walled single-page app whose /api/, /openapi.json and /api/schema/ paths all return 404 to an anonymous client; the only callable public endpoint is the Wix platform's site MCP at www.aetherai.com/_api/mcp, which serves marketing-site content rather than any clinical product.
  evidence:
  - status: 400
    url: https://www.aetherai.com/openapi.json
  - status: 404
    url: https://demo.aetherai.com/openapi.json
  - status: 404
    url: https://demo.aetherai.com/api/
  - status: 200
    url: https://www.aetherai.com/products
  - status: 200
    url: https://www.aetherai.com/_api/mcp
  reason: no-developer-program
  state: none
created: '2026-09-12'
description: 'aetherAI (雲象科技, aetherAI Co., Ltd.) is a Taipei-based medical-imaging AI company and one of Asia''s leading digital-pathology vendors. It builds regulated diagnostic software for hospitals, reference laboratories and pharmaceutical R&D: aetherSlide, an FDA-cleared (K233126), CE-marked and TFDA-approved whole-slide image management and viewing system; aetherWeb, a cloud digital pathology education platform; aetherAI Hema for bone-marrow smear differential counting; aetherAI Endo for real-time computer-aided polyp detection in colonoscopy; and aetherAI Ortho for whole-spine radiograph measurement. The company was founded in Taiwan, raised NT$765 million in Series B funding led by CDIB Capital, Quanta Computer, Taiwan Business Bank VC and Cathay Venture, listed on Taiwan''s Emerging Stock Board in November 2024, holds ISO/IEC 27001 certification, and has filed for the Taiwan Innovation Board. aetherAI publishes no public developer API, no OpenAPI or other machine-readable contract,
  and no developer portal; its clinical software is sold and deployed through a direct enterprise motion and its application sits behind a customer login. The single publicly callable surface is a Wix-provided Site MCP endpoint on its own domain, which serves website content rather than any clinical product.'
image: https://static.wixstatic.com/media/5feca6_8ade720b19a64d2fb13934d0ad55a0b9~mv2.jpg/v1/fill/w_2500,h_1600,al_c/5feca6_8ade720b19a64d2fb13934d0ad55a0b9~mv2.jpg
layout: provider
mcp_servers:
- description: 'A live, anonymous Model Context Protocol server served from aetherAI''s own host at https://www.aetherai.com/_api/mcp. It is the ONLY machine-readable API surface aetherAI exposes to the public. It is '
  name: aetherAI Site MCP Server
  slug: aetherai-site-mcp-server
modified: '2026-10-06'
name: aetherAI
nav: Providers
network: true
overview: 'aetherAI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Healthcare, Digital Pathology, Medical Imaging, Artificial Intelligence, and Diagnostics.


  aetherAI''s developer surface includes authentication, engineering blog, support, and 16 more developer resources.'
plans:
- name: aetherAI Plans Pricing
  plan_count: 0
  slug: aetherai-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 0
  name: aetherAI Rate Limits
  slug: aetherai-rate-limits
score:
  band: emerging
  composite: 20.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.81
      facet: regulatory
      mean: 12.1
      score: 17.5
      weight: 0.15
    base: 19.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.8
  coverage:
    artifact_dirs: 16
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 75.0
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - taiwan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 20.8
  provenance:
    conformance: first-party
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 17.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aetherai/aetherai-2026-10-11T093004.png
security:
- kind: authentication
  name: aetherAI Authentication
  slug: aetherai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: aetherAI Domain Security
  slug: aetherai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: aetherai
tags:
- Healthcare
- Digital Pathology
- Medical Imaging
- Artificial Intelligence
- Diagnostics
- Machine Learning
- Medical Devices
- Life Sciences
- MCP
- Taiwan
website: https://www.aetherai.com/
---
