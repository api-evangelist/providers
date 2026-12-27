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
  score: 24.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/temperobio/llms/temperobio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/temperobio-llms.txt
- group: agent
  href: https://artifacts.apis.io/temperobio/mcp/temperobio-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/temperobio-mcp.yml
- group: agent
  href: https://artifacts.apis.io/temperobio/well-known/temperobio-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/temperobio-well-known.yml
- group: other
  href: https://artifacts.apis.io/temperobio/hosts/temperobio-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/temperobio-hosts.yml
- group: other
  href: https://artifacts.apis.io/temperobio/vendors/temperobio-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/temperobio-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.aditumbio.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.aditumbio.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.aditumbio.com/news
- group: auth
  href: https://artifacts.apis.io/temperobio/security/temperobio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/temperobio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://temperobio.com
coverage:
  checked: '2026-12-24'
  detail: temperobio.com 301-redirects to the Aditum Bio (founding venture firm) Wix site, which carries only marketing and news pages for a clinical-stage drug developer; contract discovery on temperobio.com, www.aditumbio.com and their api. hosts found no OpenAPI, AsyncAPI, GraphQL or MCP surface.
  evidence:
  - status: 301
    url: https://temperobio.com
  - status: 200
    url: https://www.aditumbio.com/
  - status: 404
    url: https://temperobio.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Tempero Bio is a clinical-stage biopharmaceutical company developing treatments for alcohol and other substance use disorders. It was launched in 2020 by Aditum Bio, the biotech venture firm co-founded by Joe Jimenez and Dr. Mark Fishman. In January 2023 it announced FDA clearance of its IND application for TMP-301, and in March 2025 it announced a Series B financing to take TMP-301 into Phase 2 trials. Its domain temperobio.com currently redirects to the Aditum Bio website. We found no public API, developer portal or documentation.
image: https://static.wixstatic.com/media/9d6541_557f10d5180544799687f2d874100085%7Emv2.jpg/v1/fit/w_2500,h_1330,al_c/9d6541_557f10d5180544799687f2d874100085%7Emv2.jpg
layout: provider
mcp_servers:
- description: temperobio.com 301-redirects to www.aditumbio.com, the Wix website of Aditum Bio (the venture firm that launched Tempero Bio). That site's llms.txt advertises a Wix-generated "Site MCP Endpoint". It i
  name: Tempero Bio MCP
  slug: tempero-bio-mcp
modified: '2026-12-24'
name: Tempero Bio
nav: Providers
network: true
overview: Tempero Bio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Biopharmaceutical, Clinical Stage, and Substance Use Disorders.
random_paper: 38
score:
  band: minimal
  composite: 10.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 12.1
      score: 11.3
      weight: 0.15
    base: 10.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.28
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 70.0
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
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Tempero Bio Domain Security
  slug: temperobio-domain-security
  summary_line: TLSv1.3
slug: temperobio
tags:
- Company
- Biotechnology
- Biopharmaceutical
- Clinical Stage
- Substance Use Disorders
- Drug Development
website: https://temperobio.com
---
