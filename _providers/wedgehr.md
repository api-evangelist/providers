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
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: documented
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
  score: 27.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: The WedgeHR Developer API, described on the WedgeHR integrations page as providing access for custom workflows and systems so developers can build tailored solutions on WedgeHR one-way video interview
  name: WedgeHR Developer API
  slug: wedgehr-developer-api
- description: 'Remote MCP connector (Streamable HTTP, OAuth sign-in with a WedgeHR login) documented in the WedgeHR help center. Per the docs it lets an AI assistant check the connection, list interviews (including '
  name: WedgeHR MCP Server
  slug: wedgehr-mcp-server
artifact_total: 9
common:
- group: commercial
  href: https://artifacts.apis.io/wedgehr/plans/wedgehr-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wedgehr-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/wedgehr/conventions/wedgehr-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/wedgehr-conventions.yml
- group: design
  href: https://artifacts.apis.io/wedgehr/conventions/wedgehr-conventions.yml
  title: ''
  type: Conventions
  url: conventions/wedgehr-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://wedgehr.com/security
- group: auth
  href: https://artifacts.apis.io/wedgehr/authentication/wedgehr-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wedgehr-authentication.yml
- group: operate
  href: https://artifacts.apis.io/wedgehr/lifecycle/wedgehr-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/wedgehr-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/wedgehr/lifecycle/wedgehr-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/wedgehr-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/wedgehr/conformance/wedgehr-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wedgehr-conformance.yml
- group: agent
  href: https://artifacts.apis.io/wedgehr/mcp/wedgehr-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/wedgehr-mcp.yml
- group: agent
  href: https://artifacts.apis.io/wedgehr/well-known/wedgehr-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wedgehr-well-known.yml
- group: other
  href: https://artifacts.apis.io/wedgehr/hosts/wedgehr-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/wedgehr-hosts.yml
- group: build
  href: https://artifacts.apis.io/wedgehr/integrations/wedgehr-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/wedgehr-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/wedgehr/vendors/wedgehr-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/wedgehr-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.wedgehr.com/
- group: company
  title: ''
  type: Newsroom
  url: https://wedgehr.com/media
- group: start
  title: ''
  type: GettingStarted
  url: https://help.wedgehr.com/category/84-getting-started
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/wedgehr
- group: auth
  href: https://artifacts.apis.io/wedgehr/security/wedgehr-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/wedgehr-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/wedgehr/security/wedgehr-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/wedgehr-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/wedgehr/security/wedgehr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wedgehr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wedgehr.com/
- group: company
  title: ''
  type: Blog
  url: https://wedgehr.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://wedgehr.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://help.wedgehr.com/
- group: operate
  title: ''
  type: Contact
  url: https://wedgehr.com/contact
- group: start
  title: ''
  type: SignUp
  url: https://app.wedgehr.com/get-started
- group: build
  title: ''
  type: Integrations
  url: https://wedgehr.com/integrations
- group: auth
  title: ''
  type: Security
  url: https://wedgehr.com/security
- group: commercial
  title: ''
  type: TermsOfService
  url: https://wedgehr.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wedgehr.com/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/wedge-hr
coverage:
  checked: '2026-12-24'
  detail: WedgeHR's integrations page advertises a Developer API and its help center documents a remote MCP connector at https://mcp.wedgehr.com/v1, but no API reference, OpenAPI, AsyncAPI or GraphQL schema is published (the help center has no endpoint pages, the GitHub org holds only Laravel infrastructure repos) and the MCP server answers anonymous initialize/tools/list with 401, so its tool schemas are not readable.
  evidence:
  - status: 200
    url: https://wedgehr.com/integrations
  - status: 200
    url: https://help.wedgehr.com/article/52-how-to-get-your-api-key
  - status: 200
    url: https://help.wedgehr.com/article/102-connect-wedgehr-to-ai-tools
  - status: 401
    url: https://mcp.wedgehr.com/v1
  - status: 200
    url: https://mcp.wedgehr.com/.well-known/oauth-protected-resource/v1
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-24'
description: WedgeHR is a one-way (asynchronous) video interviewing platform operated by Competitive Wedge LLC. Job seekers record short video responses when it suits them and hiring teams review, screen and collaborate on candidates on their own schedule, cutting scheduling delays and candidate ghosting. It serves restaurants, home services, franchises, healthcare, retail, hospitality, staffing and banking employers, and connects to applicant tracking systems through native ATS integrations, Chrome/Edge browser extensions, Zapier and what its integrations page describes as open API access.
image: https://wedge.media.lolliforce.com/images/68b0a03cfc176197f177e7c1_6c43a72bd4d5c8113192ee081702a7c0_OG-home-image.png
layout: provider
mcp_servers:
- description: WedgeHR (Competitive Wedge LLC) runs a first-party hosted (remote) MCP connector at https://mcp.wedgehr.com/v1, documented in its help center (article 102, last updated 2026-12-02) for Claude, ChatGPT
  name: WedgeHR MCP Server
  slug: wedgehr
modified: '2026-12-24'
name: WedgeHR
nav: Providers
network: true
overview: 'WedgeHR is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Human Resources, Recruiting, Video Interviews, and Hiring.


  WedgeHR''s developer surface includes authentication, getting-started guide, engineering blog, pricing, support, signup flow, and 25 more developer resources.'
plans:
- name: WedgeHR Plans Pricing
  plan_count: 6
  slug: wedgehr-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 0
  name: WedgeHR Rate Limits
  slug: wedgehr-rate-limits
score:
  band: developing
  composite: 39.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.96
      facet: regulatory
      mean: 18.8
      score: 45.2
      weight: 0.15
    base: 35.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.76
  coverage:
    artifact_dirs: 14
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 74.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 61.7
    operational_transparency: 35.7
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
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 45.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: WedgeHR Authentication
  slug: wedgehr-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: WedgeHR Domain Security
  slug: wedgehr-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: WedgeHR Vulnerability Disclosure
  slug: wedgehr-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: WedgeHR Trust Center
  slug: wedgehr-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, HIPAA
slug: wedgehr
tags:
- Company
- Human Resources
- Recruiting
- Video Interviews
- Hiring
- Applicant Tracking
- Software-as-a-Service
website: https://wedgehr.com/
---
