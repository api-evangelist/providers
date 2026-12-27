---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 8.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Model Context Protocol server (Streamable HTTP, no authentication) that lets AI assistants validate equations with the app parser, build and decode equation.io graph links, and display an inter
  name: Equation.io MCP Server
  slug: equation-io-mcp-server
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/equation-io/plans/equation-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/equation-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/equation-io/conventions/equation-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/equation-io-conventions.yml
- group: agent
  href: https://artifacts.apis.io/equation-io/llms/equation-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/equation-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/equation-io/well-known/equation-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/equation-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/equation-io/hosts/equation-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/equation-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/equation-io/integrations/equation-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/equation-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/equation-io/vendors/equation-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/equation-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/equation-io/security/equation-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/equation-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://equation.io/
- group: docs
  title: ''
  type: Documentation
  url: https://equation.io/llms.txt
- group: start
  title: ''
  type: GettingStarted
  url: https://equation.io/about/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aantthony
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/aantthony/equation.io
- group: operate
  title: ''
  type: Support
  url: https://github.com/aantthony/equation.io/issues
- group: commercial
  title: ''
  type: TermsOfService
  url: https://equation.io/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://equation.io/privacy/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://equation.io/privacy/
created: '2026-12-24'
description: Equation.io is a free, open-source (MIT) in-browser graphing calculator with a built-in CAS, the successor to graph.tk, operated by Anthony Foster in Australia. It plots 2D curves, inequalities, vector fields, complex functions, fractals and 3D surfaces on the GPU, and keeps the entire graph state in the URL so a link can open the app with equations rendered. For AI agents it publishes a no-auth remote MCP server (Streamable HTTP) at https://equation.io/mcp that validates equations, builds and decodes graph links, and renders interactive graphs inside ChatGPT, Claude and other MCP Apps hosts, plus an llms.txt expression and deep-link reference.
image: https://equation.io/shots/hero.png
layout: provider
mcp_servers:
- description: Remote MCP server at equation.io; 3 tools listed.
  name: Equation.io MCP server
  slug: equation
modified: '2026-12-25'
name: Equation.io
nav: Providers
network: true
overview: 'Equation.io is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Graphing Calculator, Mathematics, Education, and MCP.


  Equation.io''s developer surface includes documentation, getting-started guide, support, and 14 more developer resources.'
plans:
- name: Equation.io Plans Pricing
  plan_count: 1
  slug: equation-io-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 0
  name: Equation.io Rate Limits
  slug: equation-io-rate-limits
score:
  band: emerging
  composite: 19.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.42
      facet: regulatory
      mean: 18.4
      score: 15.6
      weight: 0.15
    base: 20.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.62
  coverage:
    artifact_dirs: 11
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 75.0
    operational_transparency: 4.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 15.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Equation.io Domain Security
  slug: equation-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: equation-io
tags:
- Company
- Graphing Calculator
- Mathematics
- Education
- MCP
- Open Source
- Visualization
website: https://equation.io/
---
