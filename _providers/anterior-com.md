---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    auth_clarity: false
    cli: full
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 10.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 6
common:
- group: build
  href: https://artifacts.apis.io/anterior-com/cli/anterior-com-cli.yml
  title: ''
  type: CLI
  url: cli/anterior-com-cli.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.anterior.com/
- group: auth
  href: https://artifacts.apis.io/anterior-com/security/anterior-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/anterior-com-trust-center.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/anteriorai/symbolic-reasoning/blob/master/SECURITY.md
- group: auth
  href: https://artifacts.apis.io/anterior-com/security/anterior-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/anterior-com-vulnerability-disclosure.yml
- group: build
  href: https://artifacts.apis.io/anterior-com/mcp/anterior-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/anterior-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/anterior-com/mcp/anterior-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/anterior-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/anterior-com/hosts/anterior-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/anterior-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/anterior-com/integrations/anterior-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/anterior-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/anterior-com/vendors/anterior-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/anterior-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/anterior-com/packages/anterior-com-packages.yml
  title: ''
  type: SDKs
  url: packages/anterior-com-packages.yml
- group: build
  href: https://artifacts.apis.io/anterior-com/packages/anterior-com-packages.yml
  title: ''
  type: Packages
  url: packages/anterior-com-packages.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.anterior.com
- group: auth
  href: https://artifacts.apis.io/anterior-com/security/anterior-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/anterior-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.anterior.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.anterior.com/privacy/
- group: company
  title: ''
  type: Blog
  url: https://www.anterior.com/insights/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/anteriorai
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.anterior.com/
  reason: no-developer-program
  state: none
created: '2026-12-09'
description: Anterior builds and deploys clinical AI that works on behalf of health plans, TPAs and delegated entities. Its Florence system automates utilization management, case management, HEDIS, risk adjustment and payment integrity workflows, aiming to lower medical and operating costs while improving member outcomes and provider satisfaction.
image: https://cdn.sanity.io/images/w4nheskv/production/201fc529be58d6e74fd0a9361b41e55bd4405424-2400x1260.jpg?w=1200&h=630&fit=crop&auto=format
layout: provider
mcp_servers:
- description: Local SRG MCP server from Anterior's open-source symbolic-reasoning library. It exposes the Symbolic Reasoning Graph solver as local stdio tools; an agent answers a policy's questions from case eviden
  name: Anterior MCP Server
  slug: srg
modified: '2026-12-09'
name: Anterior
nav: Providers
network: true
overview: 'Anterior is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Clinical AI, Health Plans, TPA, Utilization Management, and Payment Integrity.


  Anterior''s developer surface includes CLI, engineering blog, and 16 more developer resources.'
plans:
- name: Anterior Plans Pricing
  plan_count: 0
  slug: anterior-com-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 0
  name: Anterior Rate Limits
  slug: anterior-com-rate-limits
score:
  band: emerging
  composite: 15.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.81
      facet: regulatory
      mean: 12.1
      score: 17.5
      weight: 0.15
    base: 14.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.48
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 48.3
    operational_transparency: 14.3
  previous_composite: 15.5
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 17.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Anterior Domain Security
  slug: anterior-com-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Anterior Vulnerability Disclosure
  slug: anterior-com-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Anterior Trust Center
  slug: anterior-com-trust-center
  summary_line: HIPAA, HITRUST E1, SOC 2
slug: anterior-com
tags:
- Clinical AI
- Health Plans
- TPA
- Utilization Management
- Payment Integrity
- Risk Adjustment
- HEDIS
website: https://www.anterior.com/
---
