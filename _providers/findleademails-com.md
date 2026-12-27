---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 26.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Find and verify B2B work emails. A verified mailbox costs 1 credit. Catch-alls, misses, and repeat lookups are free.
  name: FindLeadEmails API
  slug: findleademails-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/findleademails-com/plans/findleademails-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/findleademails-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/findleademails-com/conventions/findleademails-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/findleademails-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/findleademails-com/authentication/findleademails-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/findleademails-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/findleademails-com/conformance/findleademails-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/findleademails-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/findleademails-com/llms/findleademails-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/findleademails-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/findleademails-com/mcp/findleademails-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/findleademails-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/findleademails-com/well-known/findleademails-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/findleademails-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/findleademails-com/hosts/findleademails-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/findleademails-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/findleademails-com/vendors/findleademails-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/findleademails-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.findleademails.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.findleademails.com/legal/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.findleademails.com/pricing
- group: start
  title: ''
  type: Login
  url: https://www.findleademails.com/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.findleademails.com/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://www.findleademails.com/docs/mcp
- group: docs
  title: ''
  type: APIReference
  url: https://www.findleademails.com/docs
- group: auth
  href: https://artifacts.apis.io/findleademails-com/security/findleademails-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/findleademails-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://findleademails.com/
created: '2026-11-08'
description: FindLeadEmails provides an API to discover and verify professional email addresses. Users can query a person’s name and company domain to receive the most likely work email, which is then checked against the mail server for validity. The service offers bulk lookup, credit‑based pricing, and supports both REST and MCP streaming interfaces. It emphasizes low‑cost verified emails, free handling of catch‑alls and misses, and provides detailed pricing tiers for startups to enterprises.
image: https://www.findleademails.com/opengraph-image?1ba0ce6194a14622
layout: provider
mcp_servers:
- description: Remote MCP server at www.findleademails.com requiring OAuth.
  name: FindLeadEmails MCP Server
  slug: findleademails-com-mcp-yml
modified: '2026-11-08'
name: FindLeadEmails
nav: Providers
network: true
overview: 'FindLeadEmails is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Email Finder, Email Verification, and Bulk Processing.


  FindLeadEmails'' developer surface includes authentication, pricing, getting-started guide, API reference, and 14 more developer resources.'
plans:
- name: FindLeadEmails Plans Pricing
  plan_count: 8
  slug: findleademails-com-plans-pricing
random_paper: 22
score:
  band: thin
  composite: 28.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 27.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.16
  coverage:
    artifact_dirs: 13
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 66.7
    operational_transparency: 0.0
  previous_composite: 28.2
  provenance:
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: FindLeadEmails Authentication
  slug: findleademails-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: FindLeadEmails Domain Security
  slug: findleademails-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: findleademails-com
tags:
- Email Finder
- Email Verification
- Bulk Processing
website: https://findleademails.com/
---
