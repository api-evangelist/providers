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
    mcp_registry_listing: hosted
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
  score: 7.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public Streamable HTTP MCP server for Bitcoin Super. Read-only tools search the site's published SMSF bitcoin answers, run the Managed Superfund versus Bitcoin Super scenario model, return the publish
  name: Bitcoin Super MCP Server
  slug: bitcoinsuper-io-mcp
artifact_total: 5
common:
- group: design
  href: https://artifacts.apis.io/bitcoinsuper-io/conventions/bitcoinsuper-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bitcoinsuper-io-conventions.yml
- group: agent
  href: https://artifacts.apis.io/bitcoinsuper-io/llms/bitcoinsuper-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bitcoinsuper-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/bitcoinsuper-io/mcp/bitcoinsuper-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/bitcoinsuper-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/bitcoinsuper-io/hosts/bitcoinsuper-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/bitcoinsuper-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/bitcoinsuper-io/integrations/bitcoinsuper-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/bitcoinsuper-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/bitcoinsuper-io/vendors/bitcoinsuper-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/bitcoinsuper-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/bitcoinsuper-io/security/bitcoinsuper-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bitcoinsuper-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bitcoinsuper.io/
- group: docs
  title: ''
  type: Documentation
  url: https://bitcoinsuper.io/for-agents
- group: start
  title: ''
  type: GettingStarted
  url: https://bitcoinsuper.io/start-here
- group: company
  title: ''
  type: Blog
  url: https://bitcoinsuper.io/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bitcoinsuper.io/privacy-policy
- group: operate
  title: ''
  type: FAQ
  url: https://bitcoinsuper.io/faqs
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/bitcoinsuper/
created: '2026-12-24'
description: 'Bitcoin Super (bitcoinsuper.io) is an Australian educational publisher that helps people understand holding bitcoin in a self-managed super fund (SMSF): structure, provider pathways, Collaborative Security, audit evidence and continuity planning. It publishes an SMSF scenario calculator, FAQs and a setup path, and runs a public, unauthenticated remote MCP server whose read-only tools return published answers word for word, run the scenario model, read the calculator assumptions, prepare a free consultation enquiry and hand off to its sister service The Bitcoin Adviser. It does not give financial advice or provide custody.'
image: https://bitcoinsuper.io/assets/pages/home/hero.png
layout: provider
mcp_servers:
- description: Remote MCP server at bitcoinsuper.io over streamable HTTP; 5 tools listed.
  name: Bitcoin Super MCP Server
  slug: bitcoinsuper
modified: '2026-12-24'
name: Bitcoin Super
nav: Providers
network: true
overview: 'Bitcoin Super is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Bitcoin, Superannuation, SMSF, and Retirement.


  Bitcoin Super''s developer surface includes documentation, getting-started guide, engineering blog, FAQ, and 10 more developer resources.'
plans:
- name: Bitcoin Super Plans Pricing
  plan_count: 0
  slug: bitcoinsuper-io-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 0
  name: Bitcoin Super Rate Limits
  slug: bitcoinsuper-io-rate-limits
score:
  band: emerging
  composite: 12.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.87
      facet: regulatory
      mean: 18.4
      score: 5.9
      weight: 0.15
    base: 13.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.99
  coverage:
    artifact_dirs: 11
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 75.0
    operational_transparency: 0.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Bitcoin Super Domain Security
  slug: bitcoinsuper-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bitcoinsuper-io
tags:
- Company
- Bitcoin
- Superannuation
- SMSF
- Retirement
- Education
- MCP
- Australia
website: https://bitcoinsuper.io/
---
