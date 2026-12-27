---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    mcp_server: false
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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'GRC MCP is Agency Cybersecurity''s platform- and tool-agnostic Model Context Protocol server for governance, risk and compliance, giving a customer''s chosen AI client (Claude, ChatGPT, Gemini, Cursor, '
  name: Agency GRC MCP
  slug: grc-mcp
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/getagency-com/plans/getagency-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/getagency-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/getagency-com/llms/getagency-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getagency-com-llms.txt
- group: other
  href: https://artifacts.apis.io/getagency-com/hosts/getagency-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getagency-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/getagency-com/integrations/getagency-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/getagency-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/getagency-com/vendors/getagency-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getagency-com-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://getagency.com/glossary/trust-center
- group: auth
  href: https://artifacts.apis.io/getagency-com/security/getagency-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getagency-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getagency.com
- group: company
  title: ''
  type: Blog
  url: https://blog.getagency.com
- group: start
  title: ''
  type: GettingStarted
  url: https://getagency.com/request-demo
- group: start
  title: ''
  type: Login
  url: https://soc.getagency.com
- group: commercial
  title: ''
  type: Pricing
  url: https://getagency.com/pen-testing/pricing
- group: commercial
  title: ''
  type: Pricing
  url: https://getagency.com/lp/managed-comply-pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getagency.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getagency.com/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/getagency22
coverage:
  checked: '2026-12-16'
  detail: Agency advertises a GRC MCP server on getagency.com/platform/grc-mcp, but the page names no endpoint, tools or docs (connection is provisioned per customer through CustodyID), no OpenAPI/AsyncAPI/GraphQL/MCP contract answered on getagency.com, api.getagency.com or soc.getagency.com, and the GetAgency GitHub org holds only a static-site repo.
  evidence:
  - status: 200
    url: https://getagency.com/platform/grc-mcp
  - status: 200
    url: https://getagency.com/llms.txt
  - status: 404
    url: https://api.getagency.com/openapi.json
  - status: 404
    url: https://api.getagency.com/mcp
  reason: customer-only-docs
  state: gated
created: '2026-12-16'
description: Agency Cybersecurity (legal entity Agency Cyber Inc, getagency.com) is a Y Combinator-backed security and compliance company that runs customers' security and compliance programs with forward-deployed engineers on top of tools such as Vanta, Drata and CrowdStrike. Its offerings include managed compliance and vCISO services for frameworks like SOC 2, ISO 27001, ISO 42001, HIPAA, PCI DSS, CMMC and FedRAMP, penetration testing, managed detection and response (MDR), cloud MDR, incident response, and a GRC MCP server for governance, risk and compliance workflows.
image: https://getagency.com/images/og/homepage.png
layout: provider
modified: '2026-12-16'
name: Agency Cybersecurity
nav: Providers
network: true
overview: 'Agency Cybersecurity is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cybersecurity, Compliance, GRC, and SOC 2.


  Agency Cybersecurity''s developer surface includes engineering blog, getting-started guide, pricing, and 13 more developer resources.'
plans:
- name: Agency Cybersecurity Plans Pricing
  plan_count: 6
  slug: getagency-com-plans-pricing
random_paper: 35
score:
  band: emerging
  composite: 24.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.25
      facet: regulatory
      mean: 15.1
      score: 13.4
      weight: 0.15
    base: 24.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.46
  coverage:
    artifact_dirs: 11
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.4
  facets:
    access_clarity: 68.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.1
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Agency Cybersecurity Domain Security
  slug: getagency-com-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: getagency-com
tags:
- Company
- Cybersecurity
- Compliance
- GRC
- SOC 2
- Penetration Testing
- Managed Detection and Response
- vCISO
website: https://getagency.com
---
