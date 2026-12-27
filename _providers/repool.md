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
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
  score: 10.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: GitBook-hosted remote MCP server for the Repool client support knowledge base, advertised in docs.repool.com/llms.txt. It lets agents search and read Repool documentation (Fund OS platform, investor p
  name: Repool Client Support Docs MCP Server
  slug: repool-client-support-docs-mcp
artifact_total: 6
common:
- group: auth
  title: ''
  type: Compliance
  url: https://repool.com/security/
- group: auth
  href: https://artifacts.apis.io/repool/security/repool-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/repool-trust-center.yml
- group: agent
  href: https://artifacts.apis.io/repool/llms/repool-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/repool-llms.txt
- group: agent
  href: https://artifacts.apis.io/repool/well-known/repool-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/repool-well-known.yml
- group: other
  href: https://artifacts.apis.io/repool/hosts/repool-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/repool-hosts.yml
- group: other
  href: https://artifacts.apis.io/repool/vendors/repool-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/repool-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://repool.com/
- group: auth
  href: https://artifacts.apis.io/repool/security/repool-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/repool-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.repool.com/
- group: company
  title: ''
  type: Blog
  url: https://repool.com/blog/
- group: start
  title: ''
  type: Login
  url: https://app.repool.com
- group: operate
  title: ''
  type: Support
  url: https://docs.repool.com/help/contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://repool.com/legal/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://repool.com/legal/privacy/
- group: auth
  title: ''
  type: Security
  url: https://repool.com/security/
- group: company
  title: ''
  type: About
  url: https://repool.com/about/
- group: operate
  title: ''
  type: Contact
  url: https://repool.com/contact/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/repoolhq
created: '2026-12-23'
description: Repool, Inc. is a Y Combinator-backed fund services company that launches and administers hedge funds, digital asset funds, friends-and-family funds and SPVs for emerging managers. Its Repool Fund OS platform (app.repool.com) handles fundraising, subscriptions and redemptions, an investor CRM, fund- and investor-level NAV performance, banking, a data room and financial reports, with a separate investor portal. Repool publishes no public product API; its client support knowledge base at docs.repool.com is served with an llms.txt index and a GitBook-hosted documentation MCP server.
image: https://repool.wpengine.com/wp-content/uploads/2022/12/Featured-Image.png
layout: provider
mcp_servers:
- description: Remote MCP server at docs.repool.com over streamable HTTP; 3 tools listed.
  name: Repool Client Support Docs MCP Server
  slug: docs-repool-com-gitbook-mcp
modified: '2026-12-23'
name: Repool
nav: Providers
network: true
overview: 'Repool is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fund Administration, Hedge Funds, Fintech, and Investment Management.


  Repool''s developer surface includes documentation, engineering blog, support, and 15 more developer resources.'
plans:
- name: Repool Plans Pricing
  plan_count: 0
  slug: repool-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 0
  name: Repool Rate Limits
  slug: repool-rate-limits
score:
  band: emerging
  composite: 20.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 20.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.95
  coverage:
    artifact_dirs: 11
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 75.0
    operational_transparency: 9.5
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Repool Domain Security
  slug: repool-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Repool Trust Center
  slug: repool-trust-center
  summary_line: SOC 2 Type 1, SOC 2 Type 2
slug: repool
tags:
- Company
- Fund Administration
- Hedge Funds
- Fintech
- Investment Management
- Back Office
- Digital Assets
website: https://repool.com/
---
