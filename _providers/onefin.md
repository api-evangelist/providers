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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: platform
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
  score: 28.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Wix-hosted "Site Visitor Assistant" MCP server on onefin.in, which the site llms.txt advertises. It answers initialize and tools/list anonymously and exposes site content and the Wix business APIs
  name: OneFin Site MCP (Wix)
  slug: onefin-site-mcp
artifact_total: 5
common:
- group: design
  href: https://artifacts.apis.io/onefin/conformance/onefin-conformance.yml
  title: ''
  type: Conformance
  url: conformance/onefin-conformance.yml
- group: agent
  href: https://artifacts.apis.io/onefin/llms/onefin-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/onefin-llms.txt
- group: agent
  href: https://artifacts.apis.io/onefin/mcp/onefin-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/onefin-mcp.yml
- group: agent
  href: https://artifacts.apis.io/onefin/well-known/onefin-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/onefin-well-known.yml
- group: other
  href: https://artifacts.apis.io/onefin/hosts/onefin-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/onefin-hosts.yml
- group: other
  href: https://artifacts.apis.io/onefin/vendors/onefin-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/onefin-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.onefin.in/
- group: auth
  href: https://artifacts.apis.io/onefin/security/onefin-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/onefin-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.onefin.in/
- group: company
  title: ''
  type: Blog
  url: https://www.onefin.in/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://www.onefin.in/blog-feed.xml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.onefin.in/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/onefinin
- group: company
  title: ''
  type: Careers
  url: https://www.onefin.in/careers
coverage:
  checked: '2026-12-23'
  detail: OneFin advertises an API suite for its LOS/LMS, but its documentation host docs.onefin.in is a private Google Sites knowledge base that redirects to a Google sign-in, and api.onefin.in does not resolve; the only public machine surface is the Wix platform site MCP.
  evidence:
  - status: 302
    url: https://docs.onefin.in/
  - status: 200
    url: https://www.onefin.in/
  - status: 200
    url: https://www.onefin.in/_api/mcp
  reason: customer-only-docs
  state: gated
created: '2026-12-23'
description: 'OneFin is a Y Combinator-backed Indian fintech software company that builds lending software for banks and NBFCs: a Loan Origination System (LOS), a Loan Management System (LMS), collections and accounting, co-lending, plus AI tools for document extraction and annotation, Expected Credit Loss (ECL) computation, an Early Warning System for risk scoring, cloud monitoring and an API Integrator that turns a vendor''s API documentation into a deployed integration. Its site describes an API suite for real-time communication with internal and external systems, but that documentation is not public: docs.onefin.in is a private Google Sites knowledge base behind a Google sign-in.'
image: https://static.wixstatic.com/media/a8a1d9_b464e83146604f56bd2f63affa22aaf1%7Emv2.png/v1/fit/w_2500,h_1330,al_c/a8a1d9_b464e83146604f56bd2f63affa22aaf1%7Emv2.png
layout: provider
mcp_servers:
- description: The onefin.in website is hosted on Wix, and Wix serves its platform "Site Visitor Assistant" MCP server at https://www.onefin.in/_api/mcp, which the site's llms.txt advertises. initialize and tools/li
  name: Site Visitor Assistant for site "OneFin LOS LMS"
  slug: site-visitor-assistant-for-site-onefin-los-lms
modified: '2026-12-23'
name: OneFin
nav: Providers
network: true
overview: 'OneFin is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Lending, Loan Origination, Loan Management, and Banking.


  OneFin''s developer surface includes documentation, engineering blog, and 12 more developer resources.'
plans:
- name: OneFin Plans Pricing
  plan_count: 0
  slug: onefin-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 0
  name: OneFin Rate Limits
  slug: onefin-rate-limits
score:
  band: emerging
  composite: 13.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.09
      facet: regulatory
      mean: 20.4
      score: 13.1
      weight: 0.15
    base: 14.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.61
  coverage:
    artifact_dirs: 11
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 85.0
    operational_transparency: 0.0
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: OneFin Domain Security
  slug: onefin-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: onefin
tags:
- Company
- Lending
- Loan Origination
- Loan Management
- Banking
- NBFC
- Fintech
- India
website: https://www.onefin.in/
---
