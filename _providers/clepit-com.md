---
access_model:
  confidence: high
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
  - scopes
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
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
  score: 11.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Remote streamable-HTTP MCP server listed in the official MCP Registry as com.clepit/mcp ("Read, search and write your team's pages, comments and revisions in Clepit."). It requires OAuth 2.0 bearer to
  name: Clepit MCP Server
  slug: clepit-mcp-server
- description: The public exports of the MIT-licensed @clepit/core TypeScript package, documented in the API Reference. Editor (create/destroy plus EditorAPI methods data.*, blocks.*, selection.*, ui.*, view.*), Ren
  name: Clepit Core Editor API
  slug: clepit-core-editor-api
artifact_total: 9
common:
- group: commercial
  href: https://artifacts.apis.io/clepit-com/plans/clepit-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/clepit-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/clepit-com/components/clepit-com-components.yml
  title: ''
  type: Components
  url: components/clepit-com-components.yml
- group: design
  href: https://artifacts.apis.io/clepit-com/conventions/clepit-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/clepit-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/clepit-com/authentication/clepit-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/clepit-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/clepit-com/scopes/clepit-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/clepit-com-scopes.yml
- group: design
  href: https://artifacts.apis.io/clepit-com/lifecycle/clepit-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/clepit-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/clepit-com/conformance/clepit-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/clepit-com-conformance.yml
- group: auth
  href: https://artifacts.apis.io/clepit-com/well-known/clepit-com-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/clepit-com-www-security.txt
- group: auth
  href: https://artifacts.apis.io/clepit-com/well-known/clepit-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/clepit-com-security.txt
- group: agent
  href: https://artifacts.apis.io/clepit-com/well-known/clepit-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/clepit-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/clepit-com/hosts/clepit-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/clepit-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/clepit-com/vendors/clepit-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/clepit-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/clepit-com/packages/clepit-com-packages.yml
  title: ''
  type: SDKs
  url: packages/clepit-com-packages.yml
- group: build
  href: https://artifacts.apis.io/clepit-com/packages/clepit-com-packages.yml
  title: ''
  type: Packages
  url: packages/clepit-com-packages.yml
- group: auth
  href: https://artifacts.apis.io/clepit-com/security/clepit-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/clepit-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/clepit-com/security/clepit-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clepit-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://clepit.com/
- group: docs
  title: ''
  type: Documentation
  url: https://clepit.com/en/docs
- group: docs
  title: ''
  type: APIReference
  url: https://clepit.com/en/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://clepit.com/en/docs/getting-started
- group: commercial
  title: ''
  type: Pricing
  url: https://clepit.com/en/pricing
- group: start
  title: ''
  type: Login
  url: https://app.clepit.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://clepit.com/en/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://clepit.com/en/privacy-policy
- group: company
  title: ''
  type: About
  url: https://clepit.com/en/about
- group: operate
  title: ''
  type: FAQ
  url: https://clepit.com/en/faq
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bomdisoft
- group: auth
  title: ''
  type: Security
  url: https://www.bomdisoft.com/security
- group: operate
  title: ''
  type: Support
  url: mailto:support@clepit.com
- group: commercial
  href: https://artifacts.apis.io/clepit-com/terms/clepit-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/clepit-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/clepit-com/privacy/clepit-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/clepit-com-privacy-policy.yml
- group: docs
  href: https://artifacts.apis.io/clepit-com/ai-preferences/clepit-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/clepit-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/clepit-com/data-license/clepit-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/clepit-com-data-license.yml
created: '2026-11-04'
description: Clepit is an open-source, framework-agnostic block-style editor and a team knowledge base built on it, made by Bomdisoft. The MIT-licensed TypeScript library (@clepit/core on npm) ships 12 block types and 8 inline tools, is themeable via CSS variables, and extracts every edit to clean, portable JSON that a standalone renderer can display. Clepit Cloud adds multi-tenant workspaces on <tenant>.clepit.com subdomains with real-time collaboration, version history, full-text search, and SSO and audit logs on Business plans and above.
image: https://clepit.com/images/logo.png
layout: provider
mcp_servers:
- description: ''
  name: Clepit MCP Server
  slug: servers
modified: '2026-11-04'
name: Clepit
nav: Providers
network: true
overview: 'Clepit is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Block Editor, Rich Text Editor, Knowledge Base, and Open Source.


  Clepit''s developer surface includes authentication, documentation, API reference, getting-started guide, pricing, FAQ, support, and 26 more developer resources.'
plans:
- name: Clepit Plans Pricing
  plan_count: 4
  slug: clepit-com-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 0
  name: Clepit Rate Limits
  slug: clepit-com-rate-limits
scopes:
- name: Clepit Scopes
  scope_count: 3
  slug: clepit-com-scopes
  summary_line: 3 scopes
score:
  band: developing
  composite: 39.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.77
      facet: regulatory
      mean: 15.1
      score: 40.2
      weight: 0.15
    base: 36.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.95
  coverage:
    artifact_dirs: 21
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 51.2
    discoverability: 70.0
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 39.9
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Clepit Authentication
  slug: clepit-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Clepit Domain Security
  slug: clepit-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Clepit Vulnerability Disclosure
  slug: clepit-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: clepit-com
tags:
- Company
- Block Editor
- Rich Text Editor
- Knowledge Base
- Open Source
- TypeScript
- JSON
- Collaboration
- Wiki
website: https://clepit.com/
---
