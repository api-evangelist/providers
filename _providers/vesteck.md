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
    mcp_server: documented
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 25.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/vesteck/llms/vesteck-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vesteck-llms.txt
- group: agent
  href: https://artifacts.apis.io/vesteck/mcp/vesteck-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/vesteck-mcp.yml
- group: agent
  href: https://artifacts.apis.io/vesteck/well-known/vesteck-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vesteck-well-known.yml
- group: other
  href: https://artifacts.apis.io/vesteck/hosts/vesteck-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/vesteck-hosts.yml
- group: other
  href: https://artifacts.apis.io/vesteck/vendors/vesteck-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/vesteck-vendors.yml
- group: auth
  href: https://artifacts.apis.io/vesteck/security/vesteck-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vesteck-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.vesteck.com/
- group: company
  title: ''
  type: About
  url: https://www.vesteck.com/about
- group: company
  title: ''
  type: Blog
  url: https://www.vesteck.com/news
- group: operate
  title: ''
  type: Support
  url: https://www.vesteck.com/contact
- group: company
  title: ''
  type: Investors
  url: https://www.vesteck.com/investors
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/vesteck-inc
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@Suture-Tight
- group: other
  title: ''
  type: EquityZen
  url: https://equityzen.com/company/vesteck
created: '2026-12-24'
description: Vesteck Inc. develops the Suture‑Tight™ Endovascular Suturing System, a medical device intended to treat abdominal aortic aneurysms by securing the proximal neck of implanted endografts to the aorta and reducing migration. The company focuses on endograft fixation for EVAR/TEVAR procedures and is pursuing FDA clearance through an IDE‑supported pivotal trial. Vesteck operates as a clinical‑stage cardiovascular device company based in West Chester, PA.
image: https://static.wixstatic.com/media/544b7a_a2afc19eff9c457e8539a0ad4ef589d2~mv2.png/v1/fill/w_1321,h_751,al_c/544b7a_a2afc19eff9c457e8539a0ad4ef589d2~mv2.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.vesteck.com over streamable HTTP; 10 tools listed.
  name: Vesteck Inc. Site MCP (Wix Site MCP)
  slug: vesteck-inc-site-mcp-wix-site-mcp
modified: '2026-12-24'
name: Vesteck
nav: Providers
network: true
overview: 'Vesteck is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Medical Devices, Healthcare, Cardiovascular, and Endovascular Aneurysm Repair.


  Vesteck''s developer surface includes engineering blog, support, YouTube channel, and 11 more developer resources.'
random_paper: 37
score:
  band: minimal
  composite: 7.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.87
      facet: regulatory
      mean: 12.1
      score: 6.3
      weight: 0.15
    base: 8.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.36
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 68.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Vesteck Domain Security
  slug: vesteck-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: vesteck
tags:
- Company
- Medical Devices
- Healthcare
- Cardiovascular
- Endovascular Aneurysm Repair
- Clinical Stage
website: https://www.vesteck.com/
---
