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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 25.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/spire-law/llms/spire-law-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/spire-law-llms.txt
- group: agent
  href: https://artifacts.apis.io/spire-law/mcp/spire-law-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/spire-law-mcp.yml
- group: agent
  href: https://artifacts.apis.io/spire-law/well-known/spire-law-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/spire-law-well-known.yml
- group: other
  href: https://artifacts.apis.io/spire-law/hosts/spire-law-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/spire-law-hosts.yml
- group: other
  href: https://artifacts.apis.io/spire-law/vendors/spire-law-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/spire-law-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://www.spirelawfirm.com/login
- group: auth
  href: https://artifacts.apis.io/spire-law/security/spire-law-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spire-law-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.spirelawfirm.com/
- group: company
  title: ''
  type: Blog
  url: https://www.spirelawfirm.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.spirelawfirm.com/contact-us
- group: operate
  title: ''
  type: FAQ
  url: https://www.spirelawfirm.com/faq
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.spirelawfirm.com/terms-and-conditions
created: '2026-12-23'
description: Spire Law PLLC is a Y Combinator-backed business defense law firm serving Florida, New York, Georgia, Massachusetts and California. It defends businesses and business owners in federal and state litigation, specialising in labor and employment matters (FLSA, ADA, Title VII, FMLA and EEOC charges) as well as contract disputes, shareholder derivative actions and other commercial claims, and uses purpose-built technology to deliver legal services efficiently. It publishes no public API, developer portal or developer documentation on spirelawfirm.com.
image: https://static.wixstatic.com/media/9f69ad_695a64a82a4646a2a2d59e29f6941059%7Emv2.png/v1/fill/w_192%2Ch_192%2Clg_1%2Cusm_0.66_1.00_0.01/9f69ad_695a64a82a4646a2a2d59e29f6941059%7Emv2.png
layout: provider
mcp_servers:
- description: Spire Law's website runs on Wix. Its llms.txt advertises a Wix Site MCP endpoint and says it needs no authentication. The endpoint is a generic Wix "Site Visitor Assistant". It exposes public site con
  name: Spire Law Firm Site MCP Server
  slug: spire-law-firm-site-mcp-server
modified: '2026-12-23'
name: Spire Law
nav: Providers
network: true
overview: 'Spire Law is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Law Firms, Legal Services, Litigation, and Employment Law.


  Spire Law''s developer surface includes engineering blog, support, FAQ, and 9 more developer resources.'
plans:
- name: Spire Law Plans Pricing
  plan_count: 0
  slug: spire-law-plans-pricing
random_paper: 36
score:
  band: emerging
  composite: 11.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.54
      facet: regulatory
      mean: 15.1
      score: 11.5
      weight: 0.15
    base: 12.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.51
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 68.3
    operational_transparency: 0.0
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
    score: 11.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Spire Law Domain Security
  slug: spire-law-domain-security
  summary_line: TLSv1.3 · HSTS
slug: spire-law
tags:
- Company
- Law Firms
- Legal Services
- Litigation
- Employment Law
- Business Defense
- Legal Tech
- Y Combinator
website: https://www.spirelawfirm.com/
---
