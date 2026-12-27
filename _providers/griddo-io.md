---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: signal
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.0
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: Public, read-only remote MCP server over the official Griddo backoffice (Author Experience) documentation in Spanish and English; tools search the docs, fetch a full page as Markdown and list the docu
  name: Griddo AX Docs MCP
  slug: griddo-ax-docs-mcp
- description: 'OAuth-protected remote MCP server that connects an AI assistant to a customer Griddo instance with the signed-in user''s role and permissions: sites, domains and languages, content types and content, p'
  name: Griddo DXP MCP
  slug: griddo-dxp-mcp
- description: OAuth-protected remote MCP server for Griddo Atlas university intelligence, distributed through Griddo's partner Claude plugin marketplace with skills to search and enrich university profiles.
  name: Griddo University Atlas MCP
  slug: university-atlas-mcp
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/griddo-io/plans/griddo-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/griddo-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/griddo-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/griddo-io/cli/griddo-io-cli.yml
  title: ''
  type: CLI
  url: cli/griddo-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/griddo-io/changelog/griddo-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/griddo-io-changelog.yml
- group: auth
  href: https://artifacts.apis.io/griddo-io/authentication/griddo-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/griddo-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/griddo-io/scopes/griddo-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/griddo-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/griddo-io/conformance/griddo-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/griddo-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/griddo-io/llms/griddo-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/griddo-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/griddo-io/well-known/griddo-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/griddo-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/griddo-io/hosts/griddo-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/griddo-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/griddo-io/integrations/griddo-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/griddo-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/griddo-io/vendors/griddo-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/griddo-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/griddo-io/packages/griddo-io-packages.yml
  title: ''
  type: SDKs
  url: packages/griddo-io-packages.yml
- group: build
  href: https://artifacts.apis.io/griddo-io/packages/griddo-io-packages.yml
  title: ''
  type: Packages
  url: packages/griddo-io-packages.yml
- group: company
  title: ''
  type: Website
  url: https://griddo.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.griddo.io/
- group: operate
  title: ''
  type: ChangeLog
  url: https://griddo.io/releases
- group: operate
  title: ''
  type: Roadmap
  url: https://griddo.io/upcoming
- group: commercial
  title: ''
  type: Pricing
  url: https://griddo.io/pricing
- group: start
  title: ''
  type: Login
  url: https://dashboard.griddo.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/griddo
- group: company
  title: ''
  type: Blog
  url: https://griddo.io/journal
- group: operate
  title: ''
  type: Contact
  url: https://griddo.io/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://griddo.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://griddo.io/privacy-policy
- group: auth
  href: https://artifacts.apis.io/griddo-io/security/griddo-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/griddo-io-domain-security.yml
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://griddo.io/privacy-policy
- group: other
  title: ''
  type: DataResidency
  url: https://griddo.io/privacy-policy
created: '2026-12-25'
description: 'Griddo (Griddo Digital S.L., Spain) is a headless, composable digital experience platform (DXP) built for universities, used to run multi-site web ecosystems with a visual page editor, landing pages and forms, AI-assisted content and AI search. For AI agents it publishes two official remote MCP servers: Griddo AX Docs, a public read-only connector over the backoffice documentation, and Griddo DXP MCP, an OAuth-protected connector that lets an assistant read and change pages, content, navigation, media, users and redirects in a customer instance with the user''s own permissions. Developers build instances with the @griddo/core, @griddo/cx and @griddo/cli npm packages.'
image: https://griddo.io/images/og/og-main-es.png
layout: provider
mcp_servers:
- description: Remote MCP server at ax.mcp.griddo.io over streamable HTTP; 3 tools listed.
  name: Griddo MCP Server
  slug: griddo-ax-docs
modified: '2026-12-25'
name: Griddo
nav: Providers
network: true
overview: 'Griddo is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Content Management, Headless CMS, Digital Experience Platform, and Higher Education.


  Griddo''s developer surface includes CLI, changelog, authentication, documentation, pricing, engineering blog, and 22 more developer resources.'
plans:
- name: Griddo Plans Pricing
  plan_count: 4
  slug: griddo-io-plans-pricing
random_paper: 14
scopes:
- name: Griddo Scopes
  scope_count: 4
  slug: griddo-io-scopes
  summary_line: 4 scopes
score:
  band: thin
  composite: 37.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.72
      facet: regulatory
      mean: 18.4
      score: 36.5
      weight: 0.15
    base: 34.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.63
  coverage:
    artifact_dirs: 16
    catalog_earned: 52.0
    catalog_earned_first_party: 12.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 46.5
    discoverability: 80.0
    operational_transparency: 23.8
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 36.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Griddo Authentication
  slug: griddo-io-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Griddo Domain Security
  slug: griddo-io-domain-security
  summary_line: TLSv1.3 · DMARC
slug: griddo-io
tags:
- Company
- Content Management
- Headless CMS
- Digital Experience Platform
- Higher Education
- MCP
- Universities
website: https://griddo.io/
---
