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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: A live, anonymously reachable Model Context Protocol endpoint served from aceRNA Technologies' own host and advertised in the site's llms.txt. It is provided by the Wix platform, not built by aceRNA —
  name: aceRNA Technologies Site MCP
  slug: site-mcp
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/acerna/plans/acerna-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/acerna-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/acerna/rate-limits/acerna-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/acerna-rate-limits.yml
- group: company
  title: ''
  type: Website
  url: https://www.acernatec.com/
- group: agent
  href: https://artifacts.apis.io/acerna/mcp/acerna-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/acerna-mcp.yml
- group: agent
  href: https://artifacts.apis.io/acerna/llms/acerna-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/acerna-llms.txt
- group: auth
  href: https://artifacts.apis.io/acerna/authentication/acerna-authentication.yml
  title: ''
  type: Authentication
  url: authentication/acerna-authentication.yml
- group: design
  href: https://artifacts.apis.io/acerna/conformance/acerna-conformance.yml
  title: ''
  type: Conformance
  url: conformance/acerna-conformance.yml
- group: auth
  href: https://artifacts.apis.io/acerna/security/acerna-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/acerna-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://www.acernatec.com/en/news/
- group: operate
  title: ''
  type: Support
  url: https://www.acernatec.com/en/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.acernatec.com/en/privacypolicy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/acerna-technologies
- group: other
  href: https://artifacts.apis.io/acerna/privacy/acerna-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/acerna-privacy-policy.yml
created: '2026-09-06'
description: aceRNA Technologies Co., Ltd. is a Japanese biotechnology venture founded in April 2018 to commercialize the RNA design technology ("RNA Switch") developed in the synthetic RNA biology laboratory of Prof. Hirohide Saito at Kyoto University. An RNA Switch is embedded into a messenger RNA so that expression of the therapeutic transgene is gated by the activity of a specific microRNA inside the cell, letting a treatment act only on the cell type and cell state that is diseased. The company applies the platform across mRNA medicines, cell therapy and gene therapy, co-develops with partners (an agreement with Nitto Denko was announced in December 2021), and closed a JPY 960M Series B in May 2024 led by DCI Partners. It is headquartered at the University of Tokyo Entrepreneur Plaza. aceRNA runs no developer programme and publishes no API reference, OpenAPI or SDK; the only machine-readable surfaces on its domain are the Wix-platform llms.txt and Site MCP endpoint, both captured here.
image: https://static.wixstatic.com/media/0bb01f_e4929cb81df449498969dcb40a661968~mv2.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.acernatec.com over HTTP; 9 tools listed.
  name: コーポレートサイト (aceRNA Technologies corporate site)
  slug: acerna-technologies-corporate-site
modified: '2026-09-06'
name: aceRNA Technologies
nav: Providers
network: true
overview: 'aceRNA Technologies is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Therapeutics, Genetic Medicine, and Life Sciences.


  aceRNA Technologies'' developer surface includes authentication, engineering blog, support, and 10 more developer resources.'
plans:
- name: aceRNA Technologies Plans Pricing
  plan_count: 0
  slug: acerna-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 0
  name: aceRNA Technologies Rate Limits
  slug: acerna-rate-limits
score:
  band: emerging
  composite: 16.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.14
      facet: regulatory
      mean: 12.1
      score: 13.0
      weight: 0.15
    base: 15.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.1
  coverage:
    artifact_dirs: 13
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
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
  previous_composite: 16.1
  provenance:
    conformance: first-party
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 13.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/acerna/acerna-2026-10-11T092631.png
security:
- kind: authentication
  name: aceRNA Technologies Authentication
  slug: acerna-authentication
  summary_line: none/session-token · 2 schemes
- kind: domain-security
  name: aceRNA Technologies Domain Security
  slug: acerna-domain-security
  summary_line: TLSv1.3 · HSTS
slug: acerna
tags:
- Company
- Biotechnology
- Therapeutics
- Genetic Medicine
- Life Sciences
- Pharmaceuticals
- Japan
- MCP
website: https://www.acernatec.com/
---
