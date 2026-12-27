---
access_model:
  confidence: medium
  label: Free
  onboarding: unknown
  pricing: free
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
    auth_clarity: open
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
  score: 16.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Free, read-only remote MCP server (Streamable HTTP, no authentication) for searching the OSINTtools.io directory: find tools for a lead, read listings, list alternatives, compare tools, read OSINT API'
  name: OSINTtools.io MCP Server
  slug: osinttools-io-mcp-server
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/osinttools-io/plans/osinttools-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/osinttools-io-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/osinttools-io/changelog/osinttools-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/osinttools-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/osinttools-io/conventions/osinttools-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/osinttools-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/osinttools-io/authentication/osinttools-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/osinttools-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/osinttools-io/lifecycle/osinttools-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/osinttools-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/osinttools-io/conformance/osinttools-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/osinttools-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/osinttools-io/llms/osinttools-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/osinttools-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/osinttools-io/mcp/osinttools-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/osinttools-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/osinttools-io/well-known/osinttools-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/osinttools-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/osinttools-io/hosts/osinttools-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/osinttools-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/osinttools-io/vendors/osinttools-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/osinttools-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/osinttools-io/security/osinttools-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/osinttools-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://osinttools.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://osinttools.io/developers/
- group: docs
  title: ''
  type: Documentation
  url: https://osinttools.io/guides/
- group: start
  title: ''
  type: GettingStarted
  url: https://osinttools.io/get-started/
- group: operate
  title: ''
  type: ChangeLog
  url: https://osinttools.io/changelog/
- group: company
  title: ''
  type: Blog
  url: https://osinttools.io/updates/
- group: operate
  title: ''
  type: Support
  url: https://osinttools.io/contact/
- group: start
  title: ''
  type: Login
  url: https://osinttools.io/sign-in/?next=%2F
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://osinttools.io/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://osinttools.io/curation-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/OSINTVerseHQ
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@osintversehq
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://osinttools.io/privacy/
created: '2026-12-25'
description: OSINTtools.io is a human-reviewed directory of open-source intelligence (OSINT) tools and investigation kits, filed by the lead an investigator already holds (email, username, phone, domain, IP or image), with each listing stating inputs, outputs, pricing, footprint and API access. It is built and edited by OSINTverse. Its machine interface is a free, read-only, unauthenticated remote MCP server, alongside Markdown twins of every page, llms.txt and change feeds; it publishes no REST API or SDK.
image: https://osinttools.io/opengraph-image/
layout: provider
mcp_servers:
- description: Remote MCP server at osinttools.io over streamable HTTP; 19 tools listed.
  name: OSINTtools.io MCP Server
  slug: osinttools
modified: '2026-12-25'
name: OSINTtools.io
nav: Providers
network: true
overview: 'OSINTtools.io is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, OSINT, Open Source Intelligence, Directory, and MCP.


  OSINTtools.io''s developer surface includes changelog, authentication, documentation, getting-started guide, engineering blog, support, YouTube channel, and 18 more developer resources.'
plans:
- name: OSINTtools.io Plans Pricing
  plan_count: 1
  slug: osinttools-io-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 0
  name: OSINTtools.io Rate Limits
  slug: osinttools-io-rate-limits
score:
  band: thin
  composite: 33.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.26
      facet: regulatory
      mean: 15.1
      score: 23.5
      weight: 0.15
    base: 31.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.11
  coverage:
    artifact_dirs: 16
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 44.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 48.8
    discoverability: 85.0
    operational_transparency: 19.0
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: OSINTtools.io Authentication
  slug: osinttools-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: OSINTtools.io Domain Security
  slug: osinttools-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: osinttools-io
tags:
- Company
- OSINT
- Open Source Intelligence
- Directory
- MCP
- Security Research
- Investigations
website: https://osinttools.io/
---
