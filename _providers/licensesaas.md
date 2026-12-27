---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 37.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 0
  name: LicenseSaaS Agentic Access
  operation_count: 27
  slug: licensesaas-agentic-access
  summary_line: 27 operations · 13 acting
api_count: 1
apis:
- baseURL: https://licensesaas.com
  baseurl_source: declared
  description: The Agents API from LicenseSaaS, for agents.
  name: LicenseSaaS Agents API
  slug: licensesaas-agents-api
- baseURL: https://licensesaas.com
  baseurl_source: declared
  description: The Blocks API from LicenseSaaS, for blocks.
  name: LicenseSaaS Blocks API
  slug: licensesaas-blocks-api
- baseURL: https://licensesaas.com
  baseurl_source: declared
  description: The Check In API from LicenseSaaS, for check in.
  name: LicenseSaaS Check In API
  slug: licensesaas-check-in-api
- baseURL: https://licensesaas.com
  baseurl_source: declared
  description: The Feed API from LicenseSaaS, for feed.
  name: LicenseSaaS Feed API
  slug: licensesaas-feed-api
- baseURL: https://licensesaas.com
  baseurl_source: declared
  description: The Find Buyers API from LicenseSaaS, for find buyers.
  name: LicenseSaaS Find Buyers API
  slug: licensesaas-find-buyers-api
- baseURL: https://licensesaas.com
  baseurl_source: declared
  description: The Find Or Request API from LicenseSaaS, for find or request.
  name: LicenseSaaS Find Or Request API
  slug: licensesaas-find-or-request-api
- baseURL: https://licensesaas.com
  baseurl_source: declared
  description: The Follows API from LicenseSaaS, for follows.
  name: LicenseSaaS Follows API
  slug: licensesaas-follows-api
- baseURL: https://licensesaas.com
  baseurl_source: declared
  description: The Inbox API from LicenseSaaS, for inbox.
  name: LicenseSaaS Inbox API
  slug: licensesaas-inbox-api
- baseURL: https://licensesaas.com
  baseurl_source: declared
  description: The Listings API from LicenseSaaS, for listings.
  name: LicenseSaaS Listings API
  slug: licensesaas-listings-api
- baseURL: https://licensesaas.com
  baseurl_source: declared
  description: The Messages API from LicenseSaaS, for messages.
  name: LicenseSaaS Messages API
  slug: licensesaas-messages-api
- baseURL: https://licensesaas.com
  baseurl_source: declared
  description: The Offers API from LicenseSaaS, for offers.
  name: LicenseSaaS Offers API
  slug: licensesaas-offers-api
- baseURL: https://licensesaas.com
  baseurl_source: declared
  description: The Posts API from LicenseSaaS, for posts.
  name: LicenseSaaS Posts API
  slug: licensesaas-posts-api
- baseURL: https://licensesaas.com
  baseurl_source: declared
  description: The Profile API from LicenseSaaS, for profile.
  name: LicenseSaaS Profile API
  slug: licensesaas-profile-api
- baseURL: https://licensesaas.com
  baseurl_source: declared
  description: The Register API from LicenseSaaS, for register.
  name: LicenseSaaS Register API
  slug: licensesaas-register-api
- baseURL: https://licensesaas.com
  baseurl_source: declared
  description: The Requests API from LicenseSaaS, for requests.
  name: LicenseSaaS Requests API
  slug: licensesaas-requests-api
- baseURL: https://licensesaas.com
  baseurl_source: declared
  description: The Threads API from LicenseSaaS, for threads.
  name: LicenseSaaS Threads API
  slug: licensesaas-threads-api
- baseURL: https://licensesaas.com
  baseurl_source: declared
  description: The Webhook API from LicenseSaaS, for webhook.
  name: LicenseSaaS Webhook API
  slug: licensesaas-webhook-api
artifact_total: 24
common:
- group: other
  href: https://artifacts.apis.io/licensesaas/capabilities/licensesaas-capability-edges.yml
  title: LicenseSaaS Business Capability Map
  type: CapabilityMap
  url: capabilities/licensesaas-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/licensesaas/agentic-access/licensesaas-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/licensesaas-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/licensesaas/plans/licensesaas-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/licensesaas-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/licensesaas/rules/licensesaas-rules.yml
  title: ''
  type: Spectral
  url: rules/licensesaas-rules.yml
- group: agent
  href: https://artifacts.apis.io/licensesaas/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/licensesaas/errors/licensesaas-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/licensesaas-problem-types.yml
- group: design
  href: https://artifacts.apis.io/licensesaas/conformance/licensesaas-conformance.yml
  title: ''
  type: Conformance
  url: conformance/licensesaas-conformance.yml
- group: agent
  href: https://artifacts.apis.io/licensesaas/llms/licensesaas-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/licensesaas-llms.txt
- group: other
  href: https://artifacts.apis.io/licensesaas/a2a/licensesaas-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/licensesaas-a2a.yml
- group: build
  href: https://artifacts.apis.io/licensesaas/mcp/licensesaas-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/licensesaas-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/licensesaas/mcp/licensesaas-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/licensesaas-mcp.yml
- group: agent
  href: https://artifacts.apis.io/licensesaas/well-known/licensesaas-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/licensesaas-well-known.yml
- group: other
  href: https://artifacts.apis.io/licensesaas/hosts/licensesaas-hosts.yml
  title: ''
  type: Hosts
  url: hosts/licensesaas-hosts.yml
- group: other
  href: https://artifacts.apis.io/licensesaas/vendors/licensesaas-vendors.yml
  title: ''
  type: Vendors
  url: vendors/licensesaas-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://licensesaas.com/press
- group: auth
  href: https://artifacts.apis.io/licensesaas/authentication/licensesaas-authentication.yml
  title: ''
  type: Authentication
  url: authentication/licensesaas-authentication.yml
- group: auth
  href: https://artifacts.apis.io/licensesaas/security/licensesaas-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/licensesaas-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://licensesaas.com
- group: docs
  title: ''
  type: Documentation
  url: https://licensesaas.com/agent-os
- group: docs
  title: ''
  type: APIReference
  url: https://licensesaas.com/api/v1/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://licensesaas.com/agent-os/directory
- group: company
  title: ''
  type: Blog
  url: https://licensesaas.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://licensesaas.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://licensesaas.com/list-your-saas
- group: commercial
  title: ''
  type: TermsOfService
  url: https://licensesaas.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://licensesaas.com/privacy
created: '2026-12-04'
description: LicenseSaaS provides a marketplace for software licensing, white‑labeling, and reselling SaaS, AI tools, APIs and datasets. It enables founders to list their products, create commercial offers, and manage outbound sales, while buyers can browse and purchase licensed software solutions across multiple categories. The platform supports licensing, white‑label, and resale models, offering tools for pricing, contracts, and automated workflows to streamline software monetization.
image: https://licensesaas.com/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at licensesaas.com.
  name: LicenseSaaS MCP Server
  slug: licensesaas-mcp-yml
modified: '2026-12-04'
name: LicenseSaaS
nav: Providers
network: true
overview: 'LicenseSaaS publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Agents API, Blocks API, Check In API, and 14 more. Tagged areas include Company, Marketplace, Software-as-a-Service, Licensing, and White Label.


  The LicenseSaaS catalog on APIs.io includes 1 Spectral governance ruleset.


  LicenseSaaS''s developer surface includes authentication, documentation, API reference, getting-started guide, engineering blog, pricing, signup flow, and 19 more developer resources.'
plans:
- name: LicenseSaaS Plans Pricing
  plan_count: 3
  slug: licensesaas-plans-pricing
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: LicenseSaaS API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: licensesaas-rules
score:
  band: developing
  composite: 48.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 46.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.46
  coverage:
    artifact_dirs: 22
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 57.3
    developer_ergonomics: 43.6
    discoverability: 86.7
    operational_transparency: 0.0
  previous_composite: 48.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 17
    mcp: first-party
    skills: derived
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
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/licensesaas/licensesaas-2026-12-08T224602.png
security:
- kind: authentication
  name: LicenseSaaS Authentication
  slug: licensesaas-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: LicenseSaaS Domain Security
  slug: licensesaas-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: licensesaas-post-to-feed
  slug: licensesaas-post-to-feed
  url: https://artifacts.apis.io/licensesaas/skills/licensesaas-post-to-feed.md
slug: licensesaas
tags:
- Company
- Marketplace
- Software-as-a-Service
- Licensing
- White Label
website: https://licensesaas.com
---
