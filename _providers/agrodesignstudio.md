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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 7.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: A live, unauthenticated remote Model Context Protocol endpoint served at the AgroBox structural-biology service site. The server is the Wix "Site Visitor Assistant" — a PLATFORM-AUTHORED MCP surface g
  name: AgroBox Site MCP
  slug: agrobox-site-mcp
- description: The second live, unauthenticated remote MCP endpoint, served at the AgroDesign.SHOP storefront where the company sells lab-automation robot arms (as a UFACTORY xArm authorized reseller), Arabidopsis c
  name: AgroDesign.SHOP Site MCP
  slug: agrodesignshop-site-mcp
artifact_total: 7
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.agrodesign.co.jp/rss.xml
- group: auth
  href: https://artifacts.apis.io/agrodesignstudio/security/agrodesignstudio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agrodesignstudio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.agrodesign.co.jp/
- group: operate
  title: ''
  type: Support
  url: https://www.agrobox.jp/contact
- group: company
  title: ''
  type: Blog
  url: https://www.agrodesign.co.jp/pages/2231598/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.agrobox.jp/privacypolicy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.agrobox.jp/tokusyohou
- group: company
  title: ''
  type: LinkedIn
  url: https://jp.linkedin.com/company/agrodesignstudios
- group: agent
  href: https://artifacts.apis.io/agrodesignstudio/mcp/agrodesignstudio-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/agrodesignstudio-mcp.yml
- group: agent
  href: https://artifacts.apis.io/agrodesignstudio/llms/agrodesignstudio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agrodesignstudio-llms.txt
- group: auth
  href: https://artifacts.apis.io/agrodesignstudio/authentication/agrodesignstudio-authentication.yml
  title: ''
  type: Authentication
  url: authentication/agrodesignstudio-authentication.yml
- group: design
  href: https://artifacts.apis.io/agrodesignstudio/conformance/agrodesignstudio-conformance.yml
  title: ''
  type: Conformance
  url: conformance/agrodesignstudio-conformance.yml
- group: design
  href: https://artifacts.apis.io/agrodesignstudio/conventions/agrodesignstudio-conventions.yml
  title: ''
  type: Conventions
  url: conventions/agrodesignstudio-conventions.yml
- group: operate
  href: https://artifacts.apis.io/agrodesignstudio/rate-limits/agrodesignstudio-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/agrodesignstudio-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/agrodesignstudio/plans/agrodesignstudio-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/agrodesignstudio-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/agrodesignstudio/packages/agrodesignstudio-packages.yml
  title: ''
  type: Packages
  url: packages/agrodesignstudio-packages.yml
- group: other
  href: https://artifacts.apis.io/agrodesignstudio/privacy/agrodesignstudio-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/agrodesignstudio-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/agrodesignstudio/eligibility/agrodesignstudio-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/agrodesignstudio-eligibility.yml
created: '2026-09-13'
description: 'AgroDesign Studios (株式会社アグロデザイン・スタジオ) is a Japanese structural-biology startup founded 30 March 2018 by CEO Yuki Nishigaya, based in the University of Tokyo Kashiwa-II campus industry-academia building in Kashiwa, Chiba. It applies protein and nucleic-acid 3D structure information to the discovery of molecular-targeted, environmentally safer crop-protection chemicals. Its commercial surface is contract research rather than software: the AgroBox® service brand sells X-ray crystallography, cryo-EM, fragment screening and structure-based drug design (SBDD) engagements, and AgroDesign.SHOP sells lab-automation robots, cultivation kits and experimental materials. The company publishes no first-party API, SDK or developer program; its only machine-callable agent surface is the Wix platform Site MCP endpoint served on each of its two Wix-hosted sites.'
image: https://static.wixstatic.com/media/a7776e_4c1c9094741c45dd9391de482e580aeb~mv2.jpg/v1/fill/w_446,h_234,al_c/a7776e_4c1c9094741c45dd9391de482e580aeb~mv2.jpg
layout: provider
mcp_servers:
- description: 'Two live, unauthenticated remote MCP endpoints served from hosts AgroDesign Studios (株式会社アグロデザイン・スタジオ) controls: the AgroBox structural-biology service site and the AgroDesign.SHOP lab-equipment store'
  name: AgroDesign Studios — Site MCP servers
  slug: agrodesign-studios-site-mcp-servers
modified: '2026-10-06'
name: AgroDesign Studios
nav: Providers
network: true
overview: 'AgroDesign Studios is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Agriculture, AgTech, Biotechnology, Life Sciences, and Structural Biology.


  AgroDesign Studios'' developer surface includes support, engineering blog, authentication, and 15 more developer resources.'
plans:
- name: AgroDesign Studios Plans Pricing
  plan_count: 0
  slug: agrodesignstudio-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 0
  name: AgroDesign Studios Rate Limits
  slug: agrodesignstudio-rate-limits
score:
  band: emerging
  composite: 18.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 12.1
      score: 15.1
      weight: 0.15
    base: 18.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.53
  coverage:
    artifact_dirs: 17
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 75.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 18.5
  provenance:
    conformance: first-party
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 15.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/agrodesignstudio/agrodesignstudio-2026-10-11T093200.png
security:
- kind: authentication
  name: AgroDesign Studios Authentication
  slug: agrodesignstudio-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: AgroDesign Studios Domain Security
  slug: agrodesignstudio-domain-security
  summary_line: TLSv1.2 · HSTS
slug: agrodesignstudio
tags:
- Agriculture
- AgTech
- Biotechnology
- Life Sciences
- Structural Biology
- Drug Discovery
- Crop Protection
- Contract Research
- Laboratory Automation
- Japan
- MCP
- Company
website: https://www.agrodesign.co.jp/
---
