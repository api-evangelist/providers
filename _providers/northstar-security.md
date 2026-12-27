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
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/northstar-security/llms/northstar-security-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/northstar-security-llms.txt
- group: other
  href: https://artifacts.apis.io/northstar-security/hosts/northstar-security-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/northstar-security-hosts.yml
- group: build
  href: https://artifacts.apis.io/northstar-security/integrations/northstar-security-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/northstar-security-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/northstar-security/vendors/northstar-security-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/northstar-security-vendors.yml
- group: auth
  href: https://artifacts.apis.io/northstar-security/security/northstar-security-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/northstar-security-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.northstar.security/
- group: company
  title: ''
  type: Blog
  url: https://www.northstar.security/resources?category=blog-posts
- group: operate
  title: ''
  type: Support
  url: https://www.northstar.security/contact-us
- group: start
  title: ''
  type: SignUp
  url: https://www.northstar.security/request-a-demo
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.northstar.security/legal/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.northstar.security/legal/terms-of-use
coverage:
  checked: '2026-12-24'
  detail: Homepage and press release market an MCP interface to the Security Context Graph but publish no developer portal, API reference, MCP endpoint URL, or machine-readable contract; the only path for outside access is "Request a Demo".
  evidence:
  - status: 404
    url: https://www.northstar.security/openapi.json
  - status: 200
    url: https://www.northstar.security/llms.txt
  - status: 200
    url: https://www.northstar.security/request-a-demo
  reason: sales-gate
  state: gated
created: '2026-12-23'
description: Northstar is an agentic AI security platform that transforms complex security and IT data into a real-time context graph, enabling security teams to uncover toxic combinations, prioritize the highest-impact risks, and expedite remediation through autonomous workflows that reason and act across identities, endpoints, cloud, data, vulnerabilities, and network security. The platform exposes its Security Context Graph through the Model Context Protocol (MCP) so AI agents can query structured security context directly instead of collecting and processing data from disconnected systems.
image: https://cdn.prod.website-files.com/6a833bef502ceaacb86e7ec6/6ad2a69ec8dc4177ea70adbc_Site%20featured.jpg
layout: provider
modified: '2026-12-24'
name: Northstar
nav: Providers
network: true
overview: 'Northstar is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Security, Artificial Intelligence, Context Graph, Vulnerability Management, and Endpoint Security.


  Northstar''s developer surface includes engineering blog, support, signup flow, and 8 more developer resources.'
random_paper: 10
score:
  band: emerging
  composite: 11.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 12.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.72
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Northstar Domain Security
  slug: northstar-security-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: northstar-security
tags:
- Security
- Artificial Intelligence
- Context Graph
- Vulnerability Management
- Endpoint Security
- Identity and Access Management
- Cloud Security
- MCP
website: https://www.northstar.security/
---
