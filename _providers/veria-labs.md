---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Remote Model Context Protocol endpoint of the Veria AI console, advertised as the resource in the console OAuth protected-resource metadata. It requires an OAuth 2.0 Bearer token issued by veria.dev; '
  name: Veria MCP Server
  slug: veria-mcp-server
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/veria-labs/authentication/veria-labs-authentication.yml
  title: ''
  type: Authentication
  url: authentication/veria-labs-authentication.yml
- group: auth
  href: https://artifacts.apis.io/veria-labs/scopes/veria-labs-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/veria-labs-scopes.yml
- group: design
  href: https://artifacts.apis.io/veria-labs/conformance/veria-labs-conformance.yml
  title: ''
  type: Conformance
  url: conformance/veria-labs-conformance.yml
- group: agent
  href: https://artifacts.apis.io/veria-labs/well-known/veria-labs-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/veria-labs-well-known.yml
- group: other
  href: https://artifacts.apis.io/veria-labs/hosts/veria-labs-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/veria-labs-hosts.yml
- group: build
  href: https://artifacts.apis.io/veria-labs/integrations/veria-labs-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/veria-labs-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/veria-labs/vendors/veria-labs-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/veria-labs-vendors.yml
- group: auth
  href: https://artifacts.apis.io/veria-labs/security/veria-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/veria-labs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://verialabs.com
- group: company
  title: ''
  type: Blog
  url: https://verialabs.com/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://verialabs.com/privacy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/verialabs
- group: start
  title: ''
  type: Login
  url: https://veria.dev
- group: operate
  title: ''
  type: Contact
  url: https://verialabs.com/contact/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/verialabs
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/verialabs
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://verialabs.com/privacy/
created: '2026-12-24'
description: Veria Labs is a Y Combinator-backed security company building Veria, an autonomous AI pentester that maps an organization's attack surface, proves real exploits, and drafts fixes as pull requests, with findings routed to Slack and Linear. The team publishes offensive security research on zkVM cryptography, sandbox escapes and MCP authentication flaws. No public API reference, SDK or developer documentation is published; the Veria console at veria.dev advertises an OAuth-protected remote MCP server through its own well-known metadata.
image: https://verialabs.com/og/home.png
layout: provider
mcp_servers:
- description: Remote MCP server at veria.dev requiring OAuth.
  name: Veria MCP server
  slug: veria-mcp-server
modified: '2026-12-24'
name: Veria Labs
nav: Providers
network: true
overview: 'Veria Labs is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Penetration Testing, Artificial Intelligence, and Vulnerability Management.


  Veria Labs'' developer surface includes authentication, engineering blog, and 15 more developer resources.'
random_paper: 38
scopes:
- name: Veria Labs Scopes
  scope_count: 4
  slug: veria-labs-scopes
  summary_line: 4 scopes
score:
  band: emerging
  composite: 18.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.8
      facet: regulatory
      mean: 15.1
      score: 27.1
      weight: 0.15
    base: 16.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.06
  coverage:
    artifact_dirs: 10
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 19.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 68.3
    operational_transparency: 4.8
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Veria Labs Authentication
  slug: veria-labs-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Veria Labs Domain Security
  slug: veria-labs-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: veria-labs
tags:
- Company
- Security
- Penetration Testing
- Artificial Intelligence
- Vulnerability Management
- Application Security
website: https://verialabs.com
---
