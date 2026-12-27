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
- description: Model Context Protocol endpoint served from the Dragonfly Therapeutics website host. This is a platform-provided surface automatically provisioned by Wix for every site it builds — not a first-party D
  name: Dragonfly Therapeutics Site MCP
  slug: dragonfly-therapeutics-site-mcp
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/dragonfly-therapeutics/plans/dragonfly-therapeutics-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dragonfly-therapeutics-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/dragonfly-therapeutics/rate-limits/dragonfly-therapeutics-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dragonfly-therapeutics-rate-limits.yml
- group: company
  title: ''
  type: Website
  url: https://www.dragonflytx.com/
- group: company
  title: ''
  type: Blog
  url: https://www.dragonflytx.com/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://www.dragonflytx.com/blog-feed.xml
- group: company
  title: ''
  type: News
  url: https://www.dragonflytx.com/news
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.dragonflytx.com/_files/ugd/cb0357_e5861f3f611f4e3091162162753c2083.pdf
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/dragonfly-therapeutics-inc.
- group: other
  title: Hiive secondary-market listing
  type: Profile
  url: https://www.hiive.com/securities/dragonfly-therapeutics-stock
- group: agent
  href: https://artifacts.apis.io/dragonfly-therapeutics/llms/dragonfly-therapeutics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dragonfly-therapeutics-llms.txt
- group: agent
  href: https://artifacts.apis.io/dragonfly-therapeutics/mcp/dragonfly-therapeutics-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/dragonfly-therapeutics-mcp.yml
- group: auth
  href: https://artifacts.apis.io/dragonfly-therapeutics/authentication/dragonfly-therapeutics-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dragonfly-therapeutics-authentication.yml
- group: design
  href: https://artifacts.apis.io/dragonfly-therapeutics/conformance/dragonfly-therapeutics-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dragonfly-therapeutics-conformance.yml
- group: auth
  href: https://artifacts.apis.io/dragonfly-therapeutics/security/dragonfly-therapeutics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dragonfly-therapeutics-domain-security.yml
- group: other
  href: https://artifacts.apis.io/dragonfly-therapeutics/privacy/dragonfly-therapeutics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dragonfly-therapeutics-privacy-policy.yml
coverage:
  checked: '2026-08-12'
  detail: Dragonfly Therapeutics is a clinical-stage NK-cell immunotherapy developer whose product is a drug pipeline, not software; the whole site is ten Wix pages with no developer, API or docs route, and the only machine-readable surfaces (llms.txt and a /_api/mcp endpoint) are boilerplate auto-provisioned by Wix rather than anything the company authored.
  evidence:
  - status: 404
    url: https://www.dragonflytx.com/developers
  - status: 404
    url: https://www.dragonflytx.com/api-docs
  - status: 400
    url: https://www.dragonflytx.com/openapi.json
  - status: 400
    url: https://www.dragonflytx.com/.well-known/agent-card.json
  - status: 200
    url: https://www.dragonflytx.com/llms.txt
  - status: 200
    url: https://www.dragonflytx.com/_api/mcp
  reason: not-a-software-company
  state: none
created: '2026-08-12'
description: 'Dragonfly Therapeutics is a clinical-stage biotechnology company based in Waltham, Massachusetts, founded in 2016 by Tyler Jacks, Bill Haney and David Raulet to develop natural killer (NK) cell-based immunotherapies. Its proprietary TriNKET (Tri-specific NK cell Engager Therapy) and cytokine engager platforms produce molecules that bind both a tumor or disease antigen and an NK cell activating receptor, recruiting innate and adaptive immunity against cancer, autoimmune disease, fibrosis and neuro-inflammation. Lead clinical candidate DF1001 targets HER2 in advanced solid tumors, and the platform is licensed under multi-target collaborations with AbbVie, Bristol Myers Squibb, Merck and Gilead. Dragonfly is a therapeutics developer rather than a software company: it publishes no developer program, no public API, no SDKs and no machine-readable API contract. The only agent-readable surfaces on its own host are the llms.txt and Model Context Protocol endpoint automatically provisioned
  by its Wix website platform.'
layout: provider
mcp_servers:
- description: Remote MCP server at www.dragonflytx.com over HTTP; 9 tools listed.
  name: Dragonfly Therapeutics MCP Server
  slug: dragonfly-therapeutics-site-mcp
modified: '2026-08-12'
name: Dragonfly Therapeutics
nav: Providers
network: true
overview: 'Dragonfly Therapeutics is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Pharmaceuticals, Immunotherapy, and Oncology.


  Dragonfly Therapeutics'' developer surface includes engineering blog, product news, authentication, and 12 more developer resources.'
plans:
- name: Dragonfly Therapeutics Plans Pricing
  plan_count: 0
  slug: dragonfly-therapeutics-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 0
  name: Dragonfly Therapeutics Rate Limits
  slug: dragonfly-therapeutics-rate-limits
score:
  band: emerging
  composite: 15.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.27
      facet: regulatory
      mean: 12.1
      score: 13.9
      weight: 0.15
    base: 14.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.14
  coverage:
    artifact_dirs: 14
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 73.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 15.1
  provenance:
    conformance: first-party
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 13.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/dragonfly-therapeutics/dragonfly-therapeutics-2026-09-02T145310.png
security:
- kind: authentication
  name: Dragonfly Therapeutics Authentication
  slug: dragonfly-therapeutics-authentication
  summary_line: none/bearer-visitor-token · 2 schemes
- kind: domain-security
  name: Dragonfly Therapeutics Domain Security
  slug: dragonfly-therapeutics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: dragonfly-therapeutics
tags:
- Company
- Biotechnology
- Pharmaceuticals
- Immunotherapy
- Oncology
- Life Sciences
- Clinical Stage
- Drug Discovery
- Healthcare
website: https://www.dragonflytx.com/
---
