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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Live WCAG 2.2 AA, ADA & EU EAA website accessibility scanner & statement generator MCP server (Mayleaf Studio's own MCP Registry listing dev.mayleaf/a11yaudit, version 0.1.0, published 2026-12-21, adv
  name: A11yAudit MCP Server
  slug: a11yaudit-mcp
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/mayleaf-dev/hosts/mayleaf-dev-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/mayleaf-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/mayleaf-dev/vendors/mayleaf-dev-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/mayleaf-dev-vendors.yml
- group: auth
  href: https://artifacts.apis.io/mayleaf-dev/security/mayleaf-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mayleaf-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mayleaf.dev/
- group: company
  title: ''
  type: Blog
  url: https://blog.mayleaf.dev/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mayleaf
coverage:
  checked: '2026-12-24'
  detail: Mayleaf Studio's only advertised API surface is the MCP Registry listing dev.mayleaf/a11yaudit pointing at https://a11yaudit.mayleaf.dev/api/mcp, but that host returns NXDOMAIN, the listed repo github.com/mayleaf/a11yaudit is 404, mayleaf.dev links only to the Zeeggle consumer app, and no OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL contract was found on mayleaf.dev, api.mayleaf.dev or blog.mayleaf.dev or in the github.com/mayleaf org.
  evidence:
  - note: NXDOMAIN
    status: 0
    url: https://a11yaudit.mayleaf.dev/api/mcp
  - status: 404
    url: https://github.com/mayleaf/a11yaudit
  - status: 200
    url: https://mayleaf.dev/
  - status: 200
    url: https://registry.modelcontextprotocol.io/v0/servers?search=mayleaf
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: A11yAudit is a remote MCP server from Mayleaf Studio (메이리프 스튜디오), a Seoul, South Korea AI product studio. The official MCP Registry lists it as dev.mayleaf/a11yaudit, a live WCAG 2.2 AA, ADA and EU European Accessibility Act (EAA) website accessibility scanner and accessibility-statement generator. Mayleaf Studio publishes a family of MCP servers under mayleaf.dev subdomains, and its flagship consumer product is Zeeggle, an AI voice conversation and English interview coaching app.
image: https://mayleaf.dev/opengraph-image?4e8a54091fe2b95e
layout: provider
modified: '2026-12-24'
name: A11yAudit
nav: Providers
network: true
overview: 'A11yAudit is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Accessibility, WCAG, ADA, and European Accessibility Act.


  A11yAudit''s developer surface includes engineering blog and 5 more developer resources.'
random_paper: 19
score:
  band: minimal
  composite: 5.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.8
      facet: regulatory
      mean: 15.1
      score: 3.1
      weight: 0.15
    base: 7.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.28
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 60.0
    operational_transparency: 4.8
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: A11yAudit Domain Security
  slug: mayleaf-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mayleaf-dev
tags:
- Company
- Accessibility
- WCAG
- ADA
- European Accessibility Act
- MCP
- Compliance
- Artificial Intelligence
website: https://mayleaf.dev/
---
