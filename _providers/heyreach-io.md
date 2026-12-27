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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: verified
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 42.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: HeyReach API providing LinkedIn account management and other services
  name: HeyReach API
  slug: heyreach-api
artifact_total: 6
asyncapis:
- description: ''
  name: Heyreach Io Webhooks
  slug: heyreach-io-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/heyreach-io/plans/heyreach-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/heyreach-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/heyreach-io/asyncapi/heyreach-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/heyreach-io-webhooks.yml
- group: auth
  href: https://artifacts.apis.io/heyreach-io/authentication/heyreach-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/heyreach-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/heyreach-io/conformance/heyreach-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/heyreach-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/heyreach-io/llms/heyreach-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/heyreach-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/heyreach-io/mcp/heyreach-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/heyreach-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/heyreach-io/well-known/heyreach-io-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/heyreach-io-help-security.txt
- group: auth
  href: https://artifacts.apis.io/heyreach-io/well-known/heyreach-io-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/heyreach-io-docs-security.txt
- group: agent
  href: https://artifacts.apis.io/heyreach-io/well-known/heyreach-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/heyreach-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/heyreach-io/hosts/heyreach-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/heyreach-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/heyreach-io/vendors/heyreach-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/heyreach-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/heyreach-io/packages/heyreach-io-packages.yml
  title: ''
  type: SDKs
  url: packages/heyreach-io-packages.yml
- group: build
  href: https://artifacts.apis.io/heyreach-io/packages/heyreach-io-packages.yml
  title: ''
  type: Packages
  url: packages/heyreach-io-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.heyreach.io/terms-of-service
- group: operate
  href: https://help.heyreach.io/en/
  title: ''
  type: Support
  url: https://help.heyreach.io/en/?_gl=1*16cewyq*_gcl_au*MTM0MTQ5NzUyMi4xNzgxODU3Nzk2
- group: operate
  title: ''
  type: StatusPage
  url: https://status.heyreach.io/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.heyreach.io/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.heyreach.io/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.heyreach.io/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://help.heyreach.io/en/articles/9932860-campaign-setup-most-common-mistakes-that-cause-underperforming-of-a-campaign-or-account-restriction
- group: docs
  title: ''
  type: Documentation
  url: https://docs.heyreach.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.heyreach.io/llms.txt
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/HeyReach
- group: auth
  href: https://artifacts.apis.io/heyreach-io/security/heyreach-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/heyreach-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://heyreach.io/
created: '2026-11-11'
description: HeyReach provides a LinkedIn automation platform that enables agencies, sales teams, and growth or GTM operators to automate manual outreach tasks, run multichannel campaigns, and track activities. The service offers unlimited LinkedIn accounts for a flat fee, integrates with tools such as Instantly, Smartlead, HubSpot, and provides an API and webhooks for custom workflows.
image: https://cdn.prod.website-files.com/6a295ff72cf042cd2bb5d03a/6a3cf04f4dea02db730375f6_HeyReach%20HP%20OG.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.heyreach.io.
  name: heyreach-io MCP Server
  slug: heyreach-io-mcp-yml
modified: '2026-11-11'
name: heyreach-io
nav: Providers
network: true
overview: 'heyreach-io is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include LinkedIn Automation, Agency Tools, Growth Tools, and Outbound Outreach.


  The heyreach-io catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  heyreach-io''s developer surface includes authentication, support, pricing, engineering blog, getting-started guide, documentation, API reference, and 18 more developer resources.'
plans:
- name: heyreach-io Plans Pricing
  plan_count: 15
  slug: heyreach-io-plans-pricing
random_paper: 22
score:
  band: developing
  composite: 44.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    base: 42.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.14
  coverage:
    artifact_dirs: 17
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 4.5
    contract_quality: 39.0
    developer_ergonomics: 53.5
    discoverability: 76.7
    operational_transparency: 28.6
  previous_composite: 44.1
  provenance:
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/heyreach-io/heyreach-io-2026-12-08T214530.png
security:
- kind: authentication
  name: heyreach-io Authentication
  slug: heyreach-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: heyreach-io Domain Security
  slug: heyreach-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: heyreach-io
tags:
- LinkedIn Automation
- Agency Tools
- Growth Tools
- Outbound Outreach
website: https://heyreach.io/
---
