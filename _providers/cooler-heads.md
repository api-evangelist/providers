---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
api_count: 1
apis:
- description: 'Anonymous Model Context Protocol endpoint served from the Cooler Heads web host. It is the Wix Site MCP surface (platform-provided, not a first-party Cooler Heads API): nine tools that let an agent re'
  name: Cooler Heads Site MCP
  slug: cooler-heads-site-mcp
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/cooler-heads/security/cooler-heads-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cooler-heads-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.coolerheads.com/
- group: agent
  href: https://artifacts.apis.io/cooler-heads/mcp/cooler-heads-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cooler-heads-mcp.yml
- group: agent
  href: https://artifacts.apis.io/cooler-heads/llms/cooler-heads-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cooler-heads-llms.txt
- group: agent
  href: https://artifacts.apis.io/cooler-heads/well-known/cooler-heads-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cooler-heads-well-known.yml
- group: auth
  href: https://artifacts.apis.io/cooler-heads/authentication/cooler-heads-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cooler-heads-authentication.yml
- group: design
  href: https://artifacts.apis.io/cooler-heads/conformance/cooler-heads-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cooler-heads-conformance.yml
- group: company
  title: ''
  type: Blog
  url: https://www.coolerheads.com/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://www.coolerheads.com/blog-feed.xml
- group: operate
  title: ''
  type: Support
  url: https://www.coolerheads.com/contact
- group: company
  title: ''
  type: Press
  url: https://www.coolerheads.com/press
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cooler-heads-technology/
- group: other
  title: ''
  type: SecondaryMarketListing
  url: https://forgeglobal.com/cooler-heads_stock/
created: '2026-08-09'
description: Cooler Heads Care, Inc. is a San Diego medical device company founded in 2018 by Kate Dilligan that makes Amma, an FDA-cleared Portable Scalp Cooling System (PSCS) used to reduce chemotherapy-induced hair loss. Amma circulates chilled fluid through a fitted cap to constrict scalp blood vessels and limit chemotherapy delivery to hair follicles, and is designed to be portable enough that patients can keep cooling outside the infusion chair. The company sells to infusion centers and oncology practices and publishes patient, provider, reimbursement and training material on its own site. It ships no developer API, SDK or public API documentation; its only machine-readable public surface is the Wix-platform site MCP endpoint and llms.txt served from its own host.
image: https://static.wixstatic.com/media/6583f1_f14833176fd248229e8238fdeb4af315~mv2.jpg/v1/fill/w_1600,h_840,al_c/6583f1_f14833176fd248229e8238fdeb4af315~mv2.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at www.coolerheads.com over HTTP; 9 tools listed.
  name: Site Visitor Assistant for site "Cooler Heads Care, Inc."
  slug: site-visitor-assistant-for-site-cooler-heads-care-inc
modified: '2026-08-09'
name: Cooler Heads
nav: Providers
network: true
overview: 'Cooler Heads is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Medical Devices, Healthcare, Oncology, and Scalp Cooling.


  Cooler Heads'' developer surface includes authentication, engineering blog, support, and 10 more developer resources.'
random_paper: 6
score:
  band: emerging
  composite: 11.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.31
      facet: regulatory
      mean: 12.1
      score: 10.0
      weight: 0.15
    base: 11.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.62
  coverage:
    artifact_dirs: 10
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 76.7
    operational_transparency: 0.0
  previous_composite: 11.6
  provenance:
    conformance: derived
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cooler-heads/cooler-heads-2026-09-02T145137.png
security:
- kind: authentication
  name: Cooler Heads Authentication
  slug: cooler-heads-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Cooler Heads Domain Security
  slug: cooler-heads-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cooler-heads
tags:
- Company
- Medical Devices
- Healthcare
- Oncology
- Scalp Cooling
- Patient Care
- MCP
website: https://www.coolerheads.com/
---
