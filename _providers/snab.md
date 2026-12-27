---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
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
- description: Remote Model Context Protocol server, hosted on GitBook, that lets agents search and read Snab's product documentation (accounts payable, receivables and e-invoicing, treasury and bank connectivity, t
  name: Snab Documentation MCP Server
  slug: snab-documentation-mcp-server
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/snab/plans/snab-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/snab-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://snabfinance.com/safety-compliance/
- group: auth
  href: https://artifacts.apis.io/snab/security/snab-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/snab-trust-center.yml
- group: agent
  href: https://artifacts.apis.io/snab/llms/snab-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/snab-llms.txt
- group: agent
  href: https://artifacts.apis.io/snab/mcp/snab-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/snab-mcp.yml
- group: agent
  href: https://artifacts.apis.io/snab/well-known/snab-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/snab-well-known.yml
- group: other
  href: https://artifacts.apis.io/snab/hosts/snab-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/snab-hosts.yml
- group: other
  href: https://artifacts.apis.io/snab/vendors/snab-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/snab-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.snabfinance.com/onboarding
- group: auth
  href: https://artifacts.apis.io/snab/security/snab-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/snab-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://snabfinance.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.snabfinance.com/
- group: company
  title: ''
  type: Blog
  url: https://snabfinance.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://snabfinance.com/pricing/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://snabfinance.com/privacy-policy/
- group: start
  title: ''
  type: Login
  url: https://app.snabfinance.com/
- group: operate
  title: ''
  type: FAQ
  url: https://snabfinance.com/snab-faq-page/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/snab1
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://snabfinance.com/privacy-policy/
created: '2026-12-23'
description: Snab offers AI‑powered finance automation solutions that include accounts payable, electronic invoicing, treasury management, and an AI financial analyst. The modular platform is aimed at enterprise‑grade organizations, financial institutions, and other regulated businesses that need visibility, compliance, and control over their finance and operations. It enables real‑time banking management, global multi‑currency oversight, and automated data extraction across multiple industries.
image: https://snabfinance.com/wp-content/uploads/2025/01/snab-desk.png
layout: provider
mcp_servers:
- description: Remote MCP server hosted by GitBook for Snab's product documentation (docs.snabfinance.com). It searches and reads the Snab user documentation; it does not expose Snab's accounts payable, receivables,
  name: Snab Documentation MCP Server
  slug: snab-documentation-mcp-server
modified: '2026-12-23'
name: Snab
nav: Providers
network: true
overview: 'Snab is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Accounts Payable, E-Invoicing, Treasury Management, AI Financial Analyst, and Finance Automation.


  Snab''s developer surface includes getting-started guide, documentation, engineering blog, pricing, FAQ, and 14 more developer resources.'
plans:
- name: Snab Plans Pricing
  plan_count: 4
  slug: snab-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 0
  name: Snab Rate Limits
  slug: snab-rate-limits
score:
  band: emerging
  composite: 22.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.32
      facet: regulatory
      mean: 20.4
      score: 11.6
      weight: 0.15
    base: 23.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.32
  coverage:
    artifact_dirs: 10
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 57.4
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
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Snab Domain Security
  slug: snab-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Snab Trust Center
  slug: snab-trust-center
  summary_line: ISO 27001, SOC 2 Type II
slug: snab
tags:
- Accounts Payable
- E-Invoicing
- Treasury Management
- AI Financial Analyst
- Finance Automation
- Enterprise Finance
- Banking
- Compliance
website: https://snabfinance.com/
---
