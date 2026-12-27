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
  - sandbox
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
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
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
  score: 25.7
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: Read-only Haystack Public API for pulling posts, pages, group audiences and view data out of Haystack into BI dashboards, spreadsheets or data warehouses. Sold as a license add-on; requests use a comp
  name: Haystack Public API
  slug: haystack-public-api
- description: Remote Haystack MCP server (add-on) that lets AI tools such as Claude, ChatGPT, Microsoft Copilot, Gemini and Slack search Haystack people, posts, pages, events, files, links and glossary terms and dr
  name: Haystack MCP Server
  slug: haystack-mcp
- description: 'SCIM user provisioning endpoint used by Okta and Microsoft Entra ID to push new users and profile updates into Haystack, with a custom extension schema urn:ietf:params:scim:schemas:extension:haystack:'
  name: Haystack SCIM Provisioning
  slug: haystack-scim
artifact_total: 9
common:
- group: operate
  href: https://artifacts.apis.io/haystackteam-com/changelog/haystackteam-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/haystackteam-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/haystackteam-com/conventions/haystackteam-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/haystackteam-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/haystackteam-com/authentication/haystackteam-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/haystackteam-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/haystackteam-com/scopes/haystackteam-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/haystackteam-com-scopes.yml
- group: design
  href: https://artifacts.apis.io/haystackteam-com/conformance/haystackteam-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/haystackteam-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/haystackteam-com/mcp/haystackteam-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/haystackteam-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/haystackteam-com/well-known/haystackteam-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/haystackteam-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/haystackteam-com/hosts/haystackteam-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/haystackteam-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/haystackteam-com/integrations/haystackteam-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/haystackteam-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/haystackteam-com/vendors/haystackteam-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/haystackteam-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/haystackteam-com/security/haystackteam-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/haystackteam-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.haystackteam.com/
- group: company
  title: ''
  type: Blog
  url: https://www.haystackteam.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.haystackteam.com/2-minute-haystack-overview
- group: company
  title: ''
  type: Newsroom
  url: https://www.haystackteam.com/resources/newsroom
- group: commercial
  title: ''
  type: Pricing
  url: https://www.haystackteam.com/more/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.haystackteam.com/legal/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.haystackteam.com/legal/terms
- group: auth
  title: ''
  type: Security
  url: https://www.haystackteam.com/more/security
- group: operate
  title: ''
  type: Support
  url: https://support.haystackteam.com/en
- group: company
  title: ''
  type: About
  url: https://www.haystackteam.com/resources/about
- group: build
  title: ''
  type: Integrations
  url: https://www.haystackteam.com/more/integrations
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/haystackteam
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/gohaystack
coverage:
  checked: '2026-12-16'
  detail: Haystack's support article says the read-only Public API is a paid add-on whose full technical documentation is shared only after purchase, and its documented MCP server at haystack-mcp.haystack.so/mcp answers 401 with an OAuth protected-resource challenge, so no OpenAPI, GraphQL, AsyncAPI or MCP tools/list is publicly readable.
  evidence:
  - status: 200
    url: https://support.haystackteam.com/en/using-the-haystack-api
  - status: 401
    url: https://haystack-mcp.haystack.so/mcp
  - status: 200
    url: https://haystack-mcp.haystack.so/.well-known/oauth-protected-resource
  - status: 404
    url: https://haystack-mcp.haystack.so/openapi.json
  reason: customer-only-docs
  state: gated
created: '2026-12-16'
description: Haystack (haystackteam.com) is an employee intranet and internal communications platform that positions itself as "a home base for employees, no matter where they work." It combines company communication, events, an employee directory and a knowledge base with Haystack AI, universal search, emergency alerts, recognition and a mobile app, and integrates with workplace systems such as Google Workspace, Okta, Workday, Slack, Confluence and Microsoft 365. It was surfaced via the API Evangelist harvest backlog (vc-portfolio; backed by Coatue). No public developer API documentation was found on its site.
image: https://cdn.prod.website-files.com/6164fed00f95dce87056b2bc/663d45a2c6896a7cbc60b25f_OG%20Fallback.webp
layout: provider
mcp_servers:
- description: Remote MCP server at haystack-mcp.haystack.so over streamable HTTP requiring OAuth; 5 tools listed.
  name: Haystack MCP Server
  slug: haystack-mcp
modified: '2026-12-16'
name: Haystack
nav: Providers
network: true
overview: 'Haystack is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Intranet, Internal Communications, Employee Experience, and Knowledge Management.


  Haystack''s developer surface includes changelog, authentication, engineering blog, getting-started guide, pricing, support, and 18 more developer resources.'
plans:
- name: Haystack Plans Pricing
  plan_count: 0
  slug: haystackteam-com-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 0
  name: Haystack Rate Limits
  slug: haystackteam-com-rate-limits
scopes:
- name: Haystack Scopes
  scope_count: 2
  slug: haystackteam-com-scopes
  summary_line: 2 scopes
score:
  band: thin
  composite: 28.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.23
      facet: regulatory
      mean: 15.1
      score: 36.6
      weight: 0.15
    base: 25.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.8
  coverage:
    artifact_dirs: 18
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 8.6
  facets:
    access_clarity: 25.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 66.7
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.2
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Haystack Authentication
  slug: haystackteam-com-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Haystack Domain Security
  slug: haystackteam-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: haystackteam-com
tags:
- Company
- Intranet
- Internal Communications
- Employee Experience
- Knowledge Management
- Employee Directory
- HR Technology
website: https://www.haystackteam.com/
---
