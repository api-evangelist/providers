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
    consent_identity: false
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
  score: 20.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://www.sightdx.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sightdiagnostics
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sight-diagnostics
- group: agent
  href: https://artifacts.apis.io/sight-diagnostics/llms/sight-diagnostics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sight-diagnostics-llms.txt
- group: agent
  href: https://artifacts.apis.io/sight-diagnostics/mcp/sight-diagnostics-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/sight-diagnostics-mcp.yml
- group: auth
  href: https://artifacts.apis.io/sight-diagnostics/security/sight-diagnostics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sight-diagnostics-domain-security.yml
coverage:
  checked: '2026-08-27'
  detail: Sight Diagnostics sells the OLO point-of-care hematology analyzer as an instrument plus a clinical-workflow service and runs a single-page Wix marketing site — sightdx.com has no developer, docs, API or integration section, no api./developer./docs. subdomain resolves, its GitHub org github.com/sightdiagnostics has zero public repositories, and the only machine surface on the domain is the /llms.txt and /_api/mcp pair that the Wix platform auto-provisions for every tenant.
  evidence:
  - status: 200
    url: https://www.sightdx.com/
  - status: 400
    url: https://www.sightdx.com/openapi.json
  - status: 404
    url: https://www.sightdx.com/api-docs
  - status: 0
    url: https://api.sightdx.com/
  - status: 0
    url: https://developer.sightdx.com/
  - status: 0
    url: https://docs.sightdx.com/
  - status: 400
    url: https://www.sightdx.com/.well-known/agent-card.json
  - status: 200
    url: https://github.com/sightdiagnostics
  - status: 200
    url: https://www.sightdx.com/llms.txt
  - status: 200
    url: https://www.sightdx.com/_api/mcp
  reason: no-developer-program
  state: none
created: '2026-08-27'
description: 'Sight Diagnostics is an Israeli medical-device and diagnostics company, founded in 2011 and headquartered in Tel Aviv, that built Sight OLO — an FDA 510(k)-cleared, CE-marked point-of-care hematology analyzer producing a 19-parameter, five-part-differential Complete Blood Count from two drops of capillary or venous blood in about ten minutes. OLO replaces reagent-based flow cytometry with digital microscopy and machine vision: it images the sample across five illumination channels (405nm, 517nm and 633nm brightfield plus 365nm and 460nm fluorescence) and classifies cells with computer-vision models rather than impedance or optical scatter. The company raised roughly $124M across six rounds and has more recently repositioned around live immune-cell analysis and "immune signatures". Sight Diagnostics is an instrument and clinical-workflow business, not a software platform: it publishes no public API, no developer portal, no SDKs and no machine-readable contract. Device connectivity
  to LIS/EMR systems is delivered as a customer integration engagement rather than as a documented public interface, so there is no developer surface to profile.'
image: https://static.wixstatic.com/media/a6dc54_dcc7d9f74ab6416186ef600457ae343b~mv2.jpg/v1/fill/w_1400,h_550,al_c/a6dc54_dcc7d9f74ab6416186ef600457ae343b~mv2.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at www.sightdx.com over streamable HTTP; 10 tools listed.
  name: Sight Diagnostics Site MCP (Wix "Site Visitor Assistant")
  slug: sight-diagnostics-site-mcp-wix-site-visitor-assistant
modified: '2026-08-27'
name: Sight Diagnostics
nav: Providers
network: true
overview: Sight Diagnostics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Medical Devices, Diagnostics, and Hematology.
random_paper: 4
score:
  band: minimal
  composite: 4.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.56
      facet: regulatory
      mean: 12.1
      score: 1.7
      weight: 0.15
    base: 6.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.89
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 0.0
    discoverability: 58.3
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - israel
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  previous_composite: 4.9
  provenance:
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sight-diagnostics/sight-diagnostics-2026-09-02T155419.png
security:
- kind: domain-security
  name: Sight Diagnostics Domain Security
  slug: sight-diagnostics-domain-security
  summary_line: TLSv1.3 · HSTS
slug: sight-diagnostics
tags:
- Company
- Healthcare
- Medical Devices
- Diagnostics
- Hematology
- Point of Care
- Laboratory
- Artificial Intelligence
- Computer Vision
- Israel
website: https://www.sightdx.com/
---
