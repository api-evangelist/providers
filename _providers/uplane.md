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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Model Context Protocol connector for the Uplane AI marketing platform, advertised through the OAuth protected-resource metadata on api.uplane.com. It requires signing in to an Uplane account vi
  name: Uplane MCP Connector
  slug: uplane-mcp-connector
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/uplane/mcp/uplane-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/uplane-mcp.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.uplane.com/
- group: agent
  href: https://artifacts.apis.io/uplane/llms/uplane-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/uplane-llms.txt
- group: agent
  href: https://artifacts.apis.io/uplane/well-known/uplane-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/uplane-well-known.yml
- group: other
  href: https://artifacts.apis.io/uplane/hosts/uplane-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/uplane-hosts.yml
- group: build
  href: https://artifacts.apis.io/uplane/integrations/uplane-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/uplane-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/uplane/vendors/uplane-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/uplane-vendors.yml
- group: auth
  href: https://artifacts.apis.io/uplane/security/uplane-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/uplane-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/uplane/security/uplane-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/uplane-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://uplane.com
- group: company
  title: ''
  type: Blog
  url: https://uplane.com/blogs/
- group: start
  title: ''
  type: Login
  url: https://app.uplane.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://uplane.com/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://uplane.com/terms-of-service/
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://uplane.com/privacy/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://uplane.com/privacy/
- group: other
  title: ''
  type: DataResidency
  url: https://uplane.com/privacy/
- group: other
  title: ''
  type: Subprocessors
  url: https://trust.uplane.com/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://trust.uplane.com/graphql
  - status: 401
    url: https://api.uplane.com/mcp
  - status: 200
    url: https://uplane.com
  reason: partner-login
  state: gated
created: '2026-12-24'
description: Uplane, Inc. is a Y Combinator-backed, San Francisco and Berlin based AI marketing platform that reads first-party and market signals, generates on-brand ads and matching landing pages, deploys them across Meta, Google, TikTok and LinkedIn, and steers budget toward what performs. It is sold as Managed Growth or as licensed Enterprise Software that integrates with CRM, CDP, DAM and ERP systems; it publishes no public developer API.
image: https://uplane.com/assets/uplane-runs-your-marketing.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at api.uplane.com over streamable HTTP requiring OAuth.
  name: Uplane MCP connector
  slug: uplane
modified: '2026-12-24'
name: Uplane
nav: Providers
network: true
overview: 'Uplane is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Marketing Software, Landing Pages, Advertising, and Marketing Automation.


  Uplane''s developer surface includes engineering blog and 17 more developer resources.'
plans:
- name: Uplane Plans Pricing
  plan_count: 0
  slug: uplane-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 0
  name: Uplane Rate Limits
  slug: uplane-rate-limits
score:
  band: emerging
  composite: 18.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.73
      facet: regulatory
      mean: 15.1
      score: 33.3
      weight: 0.15
    base: 16.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.77
  coverage:
    artifact_dirs: 10
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 75.0
    operational_transparency: 0.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Uplane Domain Security
  slug: uplane-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Uplane Trust Center
  slug: uplane-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: uplane
tags:
- Artificial Intelligence
- Marketing Software
- Landing Pages
- Advertising
- Marketing Automation
website: https://uplane.com
---
