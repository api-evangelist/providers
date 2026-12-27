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
- description: Unauthenticated remote Model Context Protocol endpoint served from Olaris' own host at https://www.myolaris.com/_api/mcp. It is the Wix platform Site MCP — provisioned by the website platform, not a f
  name: Olaris Site MCP
  slug: olaris-site-mcp
artifact_total: 6
common:
- group: company
  title: ''
  type: Website
  url: https://www.myolaris.com/
- group: agent
  href: https://artifacts.apis.io/olaris/mcp/olaris-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/olaris-mcp.yml
- group: agent
  href: https://artifacts.apis.io/olaris/llms/olaris-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/olaris-llms.txt
- group: auth
  href: https://artifacts.apis.io/olaris/authentication/olaris-authentication.yml
  title: ''
  type: Authentication
  url: authentication/olaris-authentication.yml
- group: operate
  title: ''
  type: Support
  url: https://www.myolaris.com/contact
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/olarisbor
- group: auth
  href: https://artifacts.apis.io/olaris/security/olaris-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/olaris-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/olaris/plans/olaris-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/olaris-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/olaris/rate-limits/olaris-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/olaris-rate-limits.yml
created: '2026-08-26'
description: Olaris, Inc. is a precision-medicine diagnostics company in Framingham, Massachusetts, founded in 2014 by Elizabeth O'Day, that combines mass-spectrometry and NMR metabolomics with machine learning to turn metabolite signatures into clinical biomarkers of response. Its lead product, myOLARIS-KTdx, is a non-invasive urine test for surveillance of kidney graft injury in transplant recipients — including borderline, subclinical and clinical rejection and polyomavirus-associated nephropathy — run in the company's own CLIA-certified laboratory and distributed through a commercial collaboration with Labcorp. Olaris also sells biomarker discovery services to biopharma and is advancing a diagnostics pipeline across oncology, solid-organ transplant and neurodegeneration. Olaris publishes no public developer program, API reference or machine-readable API contract; its only machine-readable surfaces are the platform-generated llms.txt and Wix Site MCP endpoint served from its own marketing
  host.
image: https://static.wixstatic.com/media/e0d525_f21b71a783bf417e951f6808527da944~mv2.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.myolaris.com over HTTP; 10 tools listed.
  name: Olaris Site MCP
  slug: olaris-site-mcp
modified: '2026-08-26'
name: Olaris
nav: Providers
network: true
overview: 'Olaris is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Diagnostics, Precision Medicine, and Metabolomics.


  Olaris'' developer surface includes authentication, support, and 7 more developer resources.'
plans:
- name: Olaris Plans Pricing
  plan_count: 0
  slug: olaris-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 0
  name: Olaris Rate Limits
  slug: olaris-rate-limits
score:
  band: minimal
  composite: 9.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 12.1
      score: 5.9
      weight: 0.15
    base: 10.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.83
  coverage:
    artifact_dirs: 9
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 9.8
  provenance:
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/olaris/olaris-2026-09-02T150837.png
security:
- kind: authentication
  name: Olaris Authentication
  slug: olaris-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Olaris Domain Security
  slug: olaris-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: olaris
tags:
- Company
- Healthcare
- Diagnostics
- Precision Medicine
- Metabolomics
- Machine Learning
- Biomarkers
- Laboratory
- Transplant
- Life Sciences
website: https://www.myolaris.com/
---
