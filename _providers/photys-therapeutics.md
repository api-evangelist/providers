---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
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
- description: The Wix-platform Site MCP server Photys serves from its own production host. Nine tools over public site content — business details, in-site search, site API docs discovery, an anonymous visitor-token
  name: Photys Site MCP
  slug: photys-site-mcp
artifact_total: 6
common:
- group: auth
  href: https://artifacts.apis.io/photys-therapeutics/security/photys-therapeutics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/photys-therapeutics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.photys.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/photys
- group: agent
  href: https://artifacts.apis.io/photys-therapeutics/mcp/photys-therapeutics-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/photys-therapeutics-mcp.yml
- group: agent
  href: https://artifacts.apis.io/photys-therapeutics/llms/photys-therapeutics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/photys-therapeutics-llms.txt
- group: auth
  href: https://artifacts.apis.io/photys-therapeutics/authentication/photys-therapeutics-authentication.yml
  title: ''
  type: Authentication
  url: authentication/photys-therapeutics-authentication.yml
- group: design
  href: https://artifacts.apis.io/photys-therapeutics/conformance/photys-therapeutics-conformance.yml
  title: ''
  type: Conformance
  url: conformance/photys-therapeutics-conformance.yml
- group: design
  href: https://artifacts.apis.io/photys-therapeutics/conventions/photys-therapeutics-conventions.yml
  title: ''
  type: Conventions
  url: conventions/photys-therapeutics-conventions.yml
- group: commercial
  href: https://artifacts.apis.io/photys-therapeutics/plans/photys-therapeutics-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/photys-therapeutics-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/photys-therapeutics/rate-limits/photys-therapeutics-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/photys-therapeutics-rate-limits.yml
created: '2026-08-26'
description: 'Photys Therapeutics is a clinical-stage biopharmaceutical company in Waltham, Massachusetts advancing proximity-based, targeted protein modulation medicines across three heterobifunctional modalities: PROTAC-based protein degradation (lead program PHT-776/HPB-143, an oral IRAK4 degrader that entered Phase I in August 2026 for autoimmune and inflammatory disease), PHICS (Phosphorylation-Inducing Chimeric Small molecules, partnered with Novo Nordisk since December 2024 for cardiometabolic disease), and tPRIME for restoring protective proteins such as p53 Y220C in oncology. Founded in 2022 out of Amit Choudhary''s lab at the Broad Institute and Brigham and Women''s Hospital with a $75M Series A led by MPM Capital and Longwood Fund. Photys operates no developer program and publishes no OpenAPI, GraphQL, AsyncAPI, WSDL or gRPC contract; its only machine-readable, agent-facing surface is the platform-provided Wix Site MCP endpoint served from its own host at www.photys.com/_api/mcp,
  which answers anonymously with nine tools over site content and business details.'
image: https://static.wixstatic.com/ficons/2079da_8b1665acced14f96aa889139336df6ad%7Emv2.ico
layout: provider
mcp_servers:
- description: Remote MCP server at www.photys.com; 10 tools listed.
  name: Site Visitor Assistant for site "Photys"
  slug: site-visitor-assistant-for-site-photys
modified: '2026-08-26'
name: Photys Therapeutics
nav: Providers
network: true
overview: 'Photys Therapeutics is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Pharmaceuticals, Drug Discovery, and Life Sciences.


  Photys Therapeutics'' developer surface includes authentication and 9 more developer resources.'
plans:
- name: Photys Therapeutics Plans Pricing
  plan_count: 0
  slug: photys-therapeutics-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 0
  name: Photys Therapeutics Rate Limits
  slug: photys-therapeutics-rate-limits
score:
  band: emerging
  composite: 12.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.31
      facet: regulatory
      mean: 12.1
      score: 10.0
      weight: 0.15
    base: 12.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.31
  coverage:
    artifact_dirs: 11
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 75.0
    operational_transparency: 4.8
  previous_composite: 12.3
  provenance:
    conformance: first-party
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
screenshot: https://apis.io/screenshots/photys-therapeutics/photys-therapeutics-2026-09-02T151200.png
security:
- kind: authentication
  name: Photys Therapeutics Authentication
  slug: photys-therapeutics-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Photys Therapeutics Domain Security
  slug: photys-therapeutics-domain-security
  summary_line: TLSv1.3 · HSTS
slug: photys-therapeutics
tags:
- Company
- Biotechnology
- Pharmaceuticals
- Drug Discovery
- Life Sciences
- Clinical Trials
- Oncology
- Protein Degradation
- MCP
website: https://www.photys.com/
---
