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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 880
  human_in_the_loop: 1
  name: NetBox Agentic Access
  operation_count: 1167
  slug: netbox-agentic-access
  summary_line: 1167 operations · 880 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: A GraphQL API providing flexible querying capabilities for NetBox data with support for nested queries and custom field selection.
  name: NetBox GraphQL API
  slug: netbox-graphql-api
- baseURL: https://demo.netbox.dev/api
  baseurl_source: declared
  description: The authentication-check API from NetBox — 1 operation(s) for authentication-check.
  name: NetBox Authentication Check API
  slug: netbox-authentication-check-api
- baseURL: https://demo.netbox.dev/api
  baseurl_source: declared
  description: The circuits API from NetBox — 24 operation(s) for circuits.
  name: NetBox Circuits API
  slug: netbox-circuits-api
- baseURL: https://demo.netbox.dev/api
  baseurl_source: declared
  description: The core API from NetBox — 21 operation(s) for core.
  name: NetBox Core API
  slug: netbox-core-api
- baseURL: https://demo.netbox.dev/api
  baseurl_source: declared
  description: The dcim API from NetBox — 99 operation(s) for dcim.
  name: NetBox Dcim API
  slug: netbox-dcim-api
- baseURL: https://demo.netbox.dev/api
  baseurl_source: declared
  description: The extras API from NetBox — 48 operation(s) for extras.
  name: NetBox Extras API
  slug: netbox-extras-api
- baseURL: https://demo.netbox.dev/api
  baseurl_source: declared
  description: The ipam API from NetBox — 41 operation(s) for ipam.
  name: NetBox Ipam API
  slug: netbox-ipam-api
- baseURL: https://demo.netbox.dev/api
  baseurl_source: declared
  description: The schema API from NetBox — 1 operation(s) for schema.
  name: NetBox Schema API
  slug: netbox-schema-api
- baseURL: https://demo.netbox.dev/api
  baseurl_source: declared
  description: The status API from NetBox — 1 operation(s) for status.
  name: NetBox Status API
  slug: netbox-status-api
- baseURL: https://demo.netbox.dev/api
  baseurl_source: declared
  description: The tenancy API from NetBox — 12 operation(s) for tenancy.
  name: NetBox Tenancy API
  slug: netbox-tenancy-api
- baseURL: https://demo.netbox.dev/api
  baseurl_source: declared
  description: The users API from NetBox — 14 operation(s) for users.
  name: NetBox Users API
  slug: netbox-users-api
- baseURL: https://demo.netbox.dev/api
  baseurl_source: declared
  description: The virtualization API from NetBox — 13 operation(s) for virtualization.
  name: NetBox Virtualization API
  slug: netbox-virtualization-api
- baseURL: https://demo.netbox.dev/api
  baseurl_source: declared
  description: The vpn API from NetBox — 20 operation(s) for vpn.
  name: NetBox Vpn API
  slug: netbox-vpn-api
- baseURL: https://demo.netbox.dev/api
  baseurl_source: declared
  description: The wireless API from NetBox — 6 operation(s) for wireless.
  name: NetBox Wireless API
  slug: netbox-wireless-api
artifact_total: 36
collections:
- collection_type: open
  name: NetBox REST authentication-check API
  slug: open-netbox-authentication-check-api
- collection_type: open
  name: NetBox REST authentication-check circuits API
  slug: open-netbox-circuits-api
- collection_type: open
  name: NetBox REST authentication-check core API
  slug: open-netbox-core-api
- collection_type: open
  name: NetBox REST authentication-check dcim API
  slug: open-netbox-dcim-api
- collection_type: open
  name: NetBox REST authentication-check extras API
  slug: open-netbox-extras-api
- collection_type: open
  name: NetBox REST authentication-check ipam API
  slug: open-netbox-ipam-api
- collection_type: open
  name: NetBox REST authentication-check schema API
  slug: open-netbox-schema-api
- collection_type: open
  name: NetBox REST authentication-check status API
  slug: open-netbox-status-api
- collection_type: open
  name: NetBox REST authentication-check tenancy API
  slug: open-netbox-tenancy-api
- collection_type: open
  name: NetBox REST authentication-check users API
  slug: open-netbox-users-api
- collection_type: open
  name: NetBox REST authentication-check virtualization API
  slug: open-netbox-virtualization-api
- collection_type: open
  name: NetBox REST authentication-check vpn API
  slug: open-netbox-vpn-api
- collection_type: open
  name: NetBox REST authentication-check wireless API
  slug: open-netbox-wireless-api
- collection_type: open
  name: NetBox REST API
  slug: open-netbox
common:
- group: operate
  href: https://artifacts.apis.io/netbox/rate-limits/netbox-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/netbox-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/netbox/finops/netbox-finops.yml
  title: ''
  type: FinOps
  url: finops/netbox-finops.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://netboxlabs.com/pricing/
- group: commercial
  href: https://artifacts.apis.io/netbox/plans/netbox-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/netbox-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://netbox.dev
- group: other
  href: https://artifacts.apis.io/netbox/capabilities/netbox-capability-edges.yml
  title: NetBox Business Capability Map
  type: CapabilityMap
  url: capabilities/netbox-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/netbox/agentic-access/netbox-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/netbox-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/netbox/security/netbox-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/netbox-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/netbox/authentication/netbox-authentication.yml
  title: ''
  type: Authentication
  url: authentication/netbox-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/netboxlabs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/netbox-community
- group: operate
  title: ''
  type: Slack Community
  url: https://netdev.chat/
- group: company
  title: ''
  type: Blog
  url: https://netbox.dev/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.netbox.dev/en/stable/getting-started/
- group: build
  title: ''
  type: Plugins
  url: https://netbox.dev/plugins/
- group: start
  title: ''
  type: Demo Instance
  url: https://demo.netbox.dev/
created: '2024-01-15'
description: NetBox is the leading solution for modeling and documenting modern networks. By combining the traditional disciplines of IP address management (IPAM) and datacenter infrastructure management (DCIM) with powerful APIs and extensions, NetBox provides the ideal "source of truth" to power network automation.
finops:
- has_sources: false
  method: generated
  name: NetBox Finops
  primary_unit: request
  service_category: API
  slug: netbox-finops
  template: true
graphqls:
- description: A GraphQL API providing flexible querying capabilities for NetBox data with support for nested queries and custom field selection.
  name: NetBox GraphQL API
  slug: netbox-graphql
image: https://netbox.dev/static/img/netbox-logo.svg
layout: provider
modified: '2026-09-16'
name: NetBox
nav: Providers
network: true
overview: 'NetBox publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Authentication Check API, Circuits API, Core API, and 11 more. Tagged areas include Data Center, DCIM, Infrastructure as Code, IPAM, and Network Automation.


  The NetBox catalog on APIs.io includes 1 Spectral governance ruleset.


  NetBox''s developer surface includes pricing, authentication, engineering blog, getting-started guide, and 12 more developer resources.'
plans:
- name: NetBox Plans Pricing
  plan_count: 3
  slug: netbox-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 5
  name: NetBox Rate Limits
  slug: netbox-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: NetBox API Rules
  rule_count: 56
  severity_counts:
    error: 40
    hint: 0
    info: 7
    warn: 9
  slug: netbox-rules
score:
  band: thin
  composite: 32.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.43
      facet: regulatory
      mean: 15.1
      score: 5.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.61
  coverage:
    artifact_dirs: 18
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 13.6
    contract_quality: 51.5
    developer_ergonomics: 34.9
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 32.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 13
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/netbox/netbox-2026-08-07T184926.png
security:
- kind: authentication
  name: NetBox Authentication
  slug: netbox-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: NetBox Domain Security
  slug: netbox-domain-security
  summary_line: TLSv1.3 · HSTS
slug: netbox
tags:
- Data Center
- DCIM
- Infrastructure as Code
- IPAM
- Network Automation
- Network Management
- Open Source
- Source of Truth
website: https://netbox.dev
---
