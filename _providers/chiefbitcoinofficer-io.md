---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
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
- description: 'Public Streamable HTTP MCP server for corporate bitcoin treasury decisions: evaluate a hypothetical treasury allocation against drawdowns, search the site''s published answers word for word, prepare a '
  name: Chief Bitcoin Officer MCP Server
  slug: chief-bitcoin-officer-mcp
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/chiefbitcoinofficer-io/plans/chiefbitcoinofficer-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/chiefbitcoinofficer-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/chiefbitcoinofficer-io/conventions/chiefbitcoinofficer-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/chiefbitcoinofficer-io-conventions.yml
- group: agent
  href: https://artifacts.apis.io/chiefbitcoinofficer-io/llms/chiefbitcoinofficer-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/chiefbitcoinofficer-io-llms.txt
- group: other
  href: https://artifacts.apis.io/chiefbitcoinofficer-io/hosts/chiefbitcoinofficer-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/chiefbitcoinofficer-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/chiefbitcoinofficer-io/vendors/chiefbitcoinofficer-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/chiefbitcoinofficer-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/chiefbitcoinofficer-io/security/chiefbitcoinofficer-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chiefbitcoinofficer-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://chiefbitcoinofficer.io/
- group: docs
  title: ''
  type: Documentation
  url: https://chiefbitcoinofficer.io/for-agents
- group: operate
  title: ''
  type: Support
  url: https://chiefbitcoinofficer.io/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://thebitcoinadviser.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://thebitcoinadviser.com/tos
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/the-bitcoin-adviser/
- group: operate
  title: ''
  type: FAQ
  url: https://chiefbitcoinofficer.io/faqs
- group: agent
  href: https://artifacts.apis.io/chiefbitcoinofficer-io/mcp/chiefbitcoinofficer-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/chiefbitcoinofficer-io-mcp.yml
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://thebitcoinadviser.com/privacy-policy
created: '2026-12-24'
description: Chief Bitcoin Officer is the corporate bitcoin treasury decision resource of The Bitcoin Adviser, aimed at boards, CFOs, treasurers and founders weighing bitcoin for a company balance sheet. It publishes education pages, a treasury scenario instrument, and free deterministic treasury policy and board pack generators, and exposes the same operations to agents through a public, unauthenticated remote MCP server. Engagements are delivered by The Bitcoin Adviser. Not investment, legal, tax, or accounting advice.
image: https://chiefbitcoinofficer.io/brand/logo-dark.png
layout: provider
mcp_servers:
- description: Remote MCP server at chiefbitcoinofficer.io over streamable HTTP; 5 tools listed.
  name: Chief Bitcoin Officer MCP Server
  slug: chiefbitcoinofficer
modified: '2026-12-24'
name: Chief Bitcoin Officer
nav: Providers
network: true
overview: 'Chief Bitcoin Officer is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Bitcoin, Corporate Treasury, Governance, and MCP.


  Chief Bitcoin Officer''s developer surface includes documentation, support, FAQ, and 12 more developer resources.'
plans:
- name: Chief Bitcoin Officer Plans Pricing
  plan_count: 1
  slug: chiefbitcoinofficer-io-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 0
  name: Chief Bitcoin Officer Rate Limits
  slug: chiefbitcoinofficer-io-rate-limits
score:
  band: emerging
  composite: 16.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 18.4
      score: 12.2
      weight: 0.15
    base: 17.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.17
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
    developer_ergonomics: 14.0
    discoverability: 75.0
    operational_transparency: 0.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Chief Bitcoin Officer Domain Security
  slug: chiefbitcoinofficer-io-domain-security
  summary_line: TLSv1.3 · HSTS
slug: chiefbitcoinofficer-io
tags:
- Company
- Bitcoin
- Corporate Treasury
- Governance
- MCP
- Financial Education
website: https://chiefbitcoinofficer.io/
---
