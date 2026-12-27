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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 28.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Wix platform-generated Site Visitor Assistant MCP server served on www.sanrights.org, advertised in the site llms.txt. It exposes generic Wix site search, business details and Wix REST documentation t
  name: SHRI Site MCP Server (Wix)
  slug: site-mcp
- description: Wix platform-generated Site Visitor Assistant MCP server served on www.data.sanrights.org, the SHRI monitoring and evaluation dashboard that reports facility usage, uptime, status and cost per use acr
  name: SHRI M&E Dashboard Site MCP Server (Wix)
  slug: dashboard-mcp
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/sanitation-and-health-rights-in-india-shri/mcp/sanitation-and-health-rights-in-india-shri-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/sanitation-and-health-rights-in-india-shri-mcp.yml
- group: agent
  href: https://artifacts.apis.io/sanitation-and-health-rights-in-india-shri/well-known/sanitation-and-health-rights-in-india-shri-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sanitation-and-health-rights-in-india-shri-well-known.yml
- group: other
  href: https://artifacts.apis.io/sanitation-and-health-rights-in-india-shri/hosts/sanitation-and-health-rights-in-india-shri-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sanitation-and-health-rights-in-india-shri-hosts.yml
- group: other
  href: https://artifacts.apis.io/sanitation-and-health-rights-in-india-shri/vendors/sanitation-and-health-rights-in-india-shri-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/sanitation-and-health-rights-in-india-shri-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://www.sanrights.org/
- group: auth
  href: https://artifacts.apis.io/sanitation-and-health-rights-in-india-shri/security/sanitation-and-health-rights-in-india-shri-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sanitation-and-health-rights-in-india-shri-domain-security.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sanrights.org/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sanrights.org/terms-of-service
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sanitation-and-health-rights-in-india/
coverage:
  checked: '2026-12-23'
  detail: SHRI is a sanitation nonprofit whose www.sanrights.org and data.sanrights.org sites run on Wix; the only machine-readable surfaces are the Wix-generated site MCP servers and llms.txt files under those hostnames, and SHRI operates no API, OpenAPI or developer program of its own.
  evidence:
  - status: 200
    url: https://www.sanrights.org/llms.txt
  - status: 200
    url: https://www.sanrights.org/_api/mcp
  - status: 200
    url: https://www.data.sanrights.org/_api/mcp
  - status: 200
    url: https://www.sanrights.org/
  reason: tenant-only
  state: none
created: '2026-12-23'
description: Sanitation and Health Rights in India (SHRI) is a Y Combinator-backed nonprofit that works with underserved communities and local governments in Jharkhand and Bihar to renovate and operate shared sanitation facilities in neighborhoods, markets, schools and health centers. It staffs facilities locally and digitally monitors usage, uptime, cleanliness, supplies and maintenance cost, publishing the results on a public M&E dashboard (data.sanrights.org) for accountability. SHRI publishes no developer API of its own; its only machine-readable surfaces are the Wix platform site MCP servers and llms.txt files served under its hostnames.
image: https://static.wixstatic.com/media/dbd605_069657d6e6f241438c6bd22fa10beb28%7Emv2.png/v1/fit/w_2500,h_1330,al_c/dbd605_069657d6e6f241438c6bd22fa10beb28%7Emv2.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.sanrights.org; 10 tools listed.
  name: SHRI site MCP servers (Wix platform)
  slug: site-visitor-assistant-for-site-shri-https-www-sanrights-org-api-mcp
modified: '2026-12-23'
name: Sanitation and Health Rights in India (SHRI)
nav: Providers
network: true
overview: Sanitation and Health Rights in India (SHRI) is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Non-Profit, Sanitation, Public Health, and India.
plans:
- name: Sanitation and Health Rights in India (SHRI) Plans Pricing
  plan_count: 0
  slug: sanitation-and-health-rights-in-india-shri-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 0
  name: Sanitation and Health Rights in India (SHRI) Rate Limits
  slug: sanitation-and-health-rights-in-india-shri-rate-limits
score:
  band: emerging
  composite: 13.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 12.1
      score: 11.3
      weight: 0.15
    base: 13.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.64
  coverage:
    artifact_dirs: 10
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 85.0
    operational_transparency: 0.0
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
  name: Sanitation and Health Rights in India (SHRI) Domain Security
  slug: sanitation-and-health-rights-in-india-shri-domain-security
  summary_line: TLSv1.3 · HSTS
slug: sanitation-and-health-rights-in-india-shri
tags:
- Company
- Non-Profit
- Sanitation
- Public Health
- India
- Monitoring and Evaluation
- Water and Sanitation
website: https://www.sanrights.org/
---
