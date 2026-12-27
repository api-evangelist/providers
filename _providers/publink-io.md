---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - scopes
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
    auth_clarity: bearer
    cli: na
    consent_identity: signal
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 12.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Publink's Ad Context Protocol (AdCP) sales agent served over MCP (streamable HTTP). AI agents use it to find ad space across CTV, in-app and web, send creatives, book a campaign that stays a draft unt
  name: Publink AdCP Sales Agent (MCP)
  slug: adcp-sales-agent
artifact_total: 6
common:
- group: design
  href: https://artifacts.apis.io/publink-io/conventions/publink-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/publink-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/publink-io/authentication/publink-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/publink-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/publink-io/scopes/publink-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/publink-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/publink-io/conformance/publink-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/publink-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/publink-io/llms/publink-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/publink-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/publink-io/well-known/publink-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/publink-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/publink-io/hosts/publink-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/publink-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/publink-io/vendors/publink-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/publink-io-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://publink.io/
- group: company
  title: ''
  type: Blog
  url: https://publink.io/blog/
- group: operate
  title: ''
  type: Support
  url: https://publink.io/contact/
- group: start
  title: ''
  type: Login
  url: https://portal.publink.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://publink.io/legal/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://publink.io/legal/privacy/
- group: agent
  title: ''
  type: LLMsTxt
  url: https://publink.io/llms.txt
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/publink-io
- group: other
  title: ''
  type: X
  url: https://x.com/publinkio
- group: auth
  href: https://artifacts.apis.io/publink-io/security/publink-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/publink-io-domain-security.yml
coverage:
  checked: '2026-12-25'
  detail: Publink's only API is the AdCP sales agent at https://mcp.publink.io/mcp (advertised in the MCP Registry as io.publink/adcp-sales-agent), which answers 401 invalid_token (Auth0 protected resource) to anonymous initialize and tools/list; keys come only through the publink.io/contact "Request access" form, and the /agents/ page names no tools and publishes no OpenAPI, AsyncAPI or GraphQL contract.
  evidence:
  - status: 401
    url: https://mcp.publink.io/mcp
  - status: 200
    url: https://mcp.publink.io/.well-known/oauth-protected-resource
  - status: 200
    url: https://publink.io/agents/
  - status: 200
    url: https://publink.io/llms.txt
  - status: 404
    url: https://publink.io/openapi.json
  reason: sales-gate
  state: gated
created: '2026-12-25'
description: 'Publink (publink.io) is media buying for AI agents: advertisers and agencies set a goal, budget and dates, and agents draft creatives including video, propose media from inventory that publishers have opened across CTV, in-app and web, launch the approved campaign and report what ran, with a person approving creative, media plan and spend before money moves. Publishers choose what is for sale, at what price and to which buyers, and the supply path is checked against sellers.json, ads.txt and SupplyChain. Agents connect through an Ad Context Protocol (AdCP) sales agent over MCP, with access by key arranged with the Publink team. Publink is a member of AgenticAdvertising.org and states it is a separate company from Publink sp. z o.o. (publink.com).'
image: https://publink.io/og.png
layout: provider
modified: '2026-12-25'
name: Publink
nav: Providers
network: true
overview: 'Publink is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Advertising, AdTech, AI Agents, and AdCP.


  Publink''s developer surface includes authentication, engineering blog, support, and 15 more developer resources.'
plans:
- name: Publink Plans Pricing
  plan_count: 0
  slug: publink-io-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 0
  name: Publink Rate Limits
  slug: publink-io-rate-limits
scopes:
- name: Publink Scopes
  scope_count: 3
  slug: publink-io-scopes
  summary_line: 3 scopes
score:
  band: emerging
  composite: 23.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.26
      facet: regulatory
      mean: 15.1
      score: 30.2
      weight: 0.15
    base: 20.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.07
  coverage:
    artifact_dirs: 15
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Publink Authentication
  slug: publink-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Publink Domain Security
  slug: publink-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: publink-io
tags:
- Company
- Advertising
- AdTech
- AI Agents
- AdCP
- MCP
- Media Buying
- Programmatic Advertising
- CTV
website: https://publink.io/
---
