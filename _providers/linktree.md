---
access_model:
  confidence: high
  label: Freemium (free trial) · Requires approval
  onboarding: approval
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: true
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: true
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 44.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Linktree Agentic Access
  operation_count: 30
  slug: linktree-agentic-access
  summary_line: 30 operations
api_count: 3
apis:
- description: OAuth 2.0-protected Model Context Protocol server, speaking streamable-http, that lets agents manage Linktree profiles, links, collections, appearance, social icon links, workspaces, and analytics. Th
  name: Linktree MCP
  slug: linktree-mcp
- description: Arbor is Linktree's design system, published as a public HTTP component registry. Anonymous, unauthenticated GETs return a versioned JSON manifest of 51 React components (/manifest.json, registry vers
  name: Linktree Arbor Registry
  slug: linktree-arbor-registry
- description: 'Developer documentation at docs.linktr.ee for building custom LinkApps, the embeddable apps that appear on Linktree profiles, using the @linktr.ee/linkapp CLI (create, add, dev, build, deploy, login, '
  name: Linktree LinkApps SDK
  slug: linktree-linkapps-sdk
artifact_total: 18
common:
- group: operate
  href: https://artifacts.apis.io/linktree/changelog/linktree-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/linktree-changelog.yml
- group: agent
  href: https://artifacts.apis.io/linktree/llms/linktree-docs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/linktree-docs-llms.txt
- group: other
  href: https://artifacts.apis.io/linktree/a2a/linktree-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/linktree-a2a.yml
- group: other
  href: https://artifacts.apis.io/linktree/hosts/linktree-hosts.yml
  title: ''
  type: Hosts
  url: hosts/linktree-hosts.yml
- group: build
  href: https://artifacts.apis.io/linktree/integrations/linktree-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/linktree-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/linktree/vendors/linktree-vendors.yml
  title: ''
  type: Vendors
  url: vendors/linktree-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://linktr.ee/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://linktr.ee/marketplace/developer
- group: docs
  title: ''
  type: Documentation
  url: https://mcp.linktr.ee/docs
- group: docs
  title: ''
  type: APIReference
  url: https://mcp.linktr.ee/docs
- group: agent
  href: https://artifacts.apis.io/linktree/mcp/linktree-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/linktree-mcp.yml
- group: agent
  href: https://artifacts.apis.io/linktree/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/linktree/agentic-access/linktree-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/linktree-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/linktree/authentication/linktree-authentication.yml
  title: ''
  type: Authentication
  url: authentication/linktree-authentication.yml
- group: auth
  href: https://artifacts.apis.io/linktree/scopes/linktree-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/linktree-scopes.yml
- group: design
  href: https://artifacts.apis.io/linktree/errors/linktree-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/linktree-error-codes.yml
- group: design
  href: https://artifacts.apis.io/linktree/conventions/linktree-conventions.yml
  title: ''
  type: Conventions
  url: conventions/linktree-conventions.yml
- group: design
  href: https://artifacts.apis.io/linktree/conformance/linktree-conformance.yml
  title: ''
  type: Conformance
  url: conformance/linktree-conformance.yml
- group: agent
  href: https://artifacts.apis.io/linktree/well-known/linktree-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/linktree-well-known.yml
- group: other
  title: ''
  type: APICatalog
  url: https://linktr.ee/.well-known/api-catalog
- group: agent
  href: https://artifacts.apis.io/linktree/llms/linktree-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/linktree-llms.txt
- group: build
  href: https://artifacts.apis.io/linktree/packages/linktree-packages.yml
  title: ''
  type: Packages
  url: packages/linktree-packages.yml
- group: build
  href: https://artifacts.apis.io/linktree/cli/linktree-cli.yml
  title: ''
  type: CLI
  url: cli/linktree-cli.yml
- group: design
  href: https://artifacts.apis.io/linktree/components/linktree-components.yml
  title: ''
  type: Components
  url: components/linktree-components.yml
- group: commercial
  href: https://artifacts.apis.io/linktree/plans/linktree-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/linktree-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/linktree/rate-limits/linktree-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/linktree-rate-limits.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/blstrco
- group: design
  href: https://artifacts.apis.io/linktree/lifecycle/linktree-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/linktree-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.linktr.ee/
- group: operate
  title: ''
  type: ChangeLog
  url: https://linktr.ee/whats-new
- group: operate
  title: ''
  type: ChangeLog
  url: https://app.getbeamer.com/linktree/en
- group: auth
  title: ''
  type: Security
  url: https://bugcrowd.com/engagements/linktree-mbb-og
- group: auth
  href: https://artifacts.apis.io/linktree/security/linktree-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/linktree-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/linktree/security/linktree-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/linktree-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/linktree/security/linktree-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/linktree-domain-security.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://linktr.ee/help/en/collections/3020860-getting-started-with-linktree
- group: operate
  title: ''
  type: Support
  url: https://linktr.ee/help/en
- group: operate
  title: ''
  type: HelpCenter
  url: https://linktr.ee/help/en
- group: build
  title: ''
  type: SDKs
  url: https://docs.linktr.ee/
- group: docs
  title: ''
  type: Guides
  url: https://linktr.ee/guides
- group: company
  title: ''
  type: Blog
  url: https://linktr.ee/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://linktr.ee/s/pricing
- group: start
  title: ''
  type: SignUp
  url: https://linktr.ee/register
- group: start
  title: ''
  type: Login
  url: https://linktr.ee/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://linktr.ee/s/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://linktr.ee/s/privacy
- group: other
  title: ''
  type: Marketplace
  url: https://linktr.ee/marketplace
- group: company
  title: ''
  type: About
  url: https://linktr.ee/about
- group: operate
  title: ''
  type: Contact
  url: https://linktr.ee/about/contact
- group: company
  title: ''
  type: Newsroom
  url: https://linktr.ee/newsroom
- group: auth
  title: ''
  type: Compliance
  url: https://linktr.ee/trust
- group: commercial
  href: https://artifacts.apis.io/linktree/terms/linktree-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/linktree-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/linktree/privacy/linktree-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/linktree-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/linktree/eligibility/linktree-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/linktree-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/linktree/ai-preferences/linktree-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/linktree-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/linktree/data-license/linktree-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/linktree-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://linktr.ee/.well-known/agent-skills/index.json
created: '2026-07-17'
description: Linktree is the link-in-bio platform used by 70M+ creators, brands, and businesses to share everything they create, curate, and sell from a single URL. Operated by Linktree Pty Ltd from Collingwood, Victoria, Australia, the product builds a mobile-friendly landing page that aggregates social profiles, content, products, and services behind one link, with paid Starter, Pro, and Premium plans adding customization, analytics, commerce, scheduling, and AI features. Linktree publishes no general-purpose public REST API — its developer program is an expression-of-interest waitlist for forthcoming APIs and SDKs. It documents a LinkApp SDK for building custom LinkApps at docs.linktr.ee, and it does, however, run a live, fully documented OAuth 2.0-protected Model Context Protocol server at mcp.linktr.ee exposing 30 tools for managing profiles, links, collections, appearance, social icons, workspaces, and analytics, discoverable from an RFC 9727 api-catalog on the apex domain. Alongside
  it Linktree operates Arbor, a public unauthenticated component registry at arbor.linktr.ee serving a versioned JSON manifest of 51 React components plus a health endpoint and an llms.txt, and it ships first-party developer tooling on npm under the @linktr.ee scope — the LinkApps scaffold/build/deploy CLIs and a stdio Arbor MCP server.
finops:
- has_sources: true
  method: derived
  name: Linktree Finops
  primary_unit: subscription
  service_category: ''
  slug: linktree-finops
  template: false
image: https://linktr.ee/_marketing/og/linktree-default.jpg
layout: provider
mcp_servers:
- description: Manage Linktree profiles, links, appearance, and analytics via the Model Context Protocol.
  name: Linktree MCP
  slug: linktree-mcp
modified: '2026-10-20'
name: Linktree
nav: Providers
network: true
overview: 'Linktree is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Media, Link-in-bio, Creator Economy, and Social Media.


  Linktree''s developer surface includes changelog, documentation, API reference, authentication, CLI, getting-started guide, support, and 50 more developer resources.'
plans:
- name: Linktree Plans Pricing
  plan_count: 5
  slug: linktree-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 0
  name: Linktree Rate Limits
  slug: linktree-rate-limits
scopes:
- name: Linktree Scopes
  scope_count: 30
  slug: linktree-scopes
  summary_line: 30 scopes · authorizationCode/clientCredentials/deviceCode
score:
  band: developing
  composite: 54.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.45
      facet: regulatory
      mean: 15.1
      score: 44.8
      weight: 0.15
    base: 49.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.13
  coverage:
    artifact_dirs: 37
    catalog_earned: 50.0
    catalog_earned_first_party: 12.0
    catalog_gap: 65.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 95.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 73.8
    discoverability: 83.3
    operational_transparency: 40.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 54.1
  provenance:
    agentic_access: first-party
    conformance: first-party
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 44.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/linktree/linktree-2026-07-25T225257.png
security:
- kind: authentication
  name: Linktree Authentication
  slug: linktree-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Linktree Domain Security
  slug: linktree-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Linktree Vulnerability Disclosure
  slug: linktree-vulnerability-disclosure
  summary_line: Bugcrowd
- kind: trust-center
  name: Linktree Trust Center
  slug: linktree-trust-center
  summary_line: GDPR
skill_count: 5
skills:
- name: linktree-audit-workspace
  slug: linktree-audit-workspace
  url: https://artifacts.apis.io/linktree/skills/linktree-audit-workspace.md
- name: linktree-manage-profile-links
  slug: linktree-manage-profile-links
  url: https://artifacts.apis.io/linktree/skills/linktree-manage-profile-links.md
- name: linktree-reply-to-inbox-messages
  slug: linktree-reply-to-inbox-messages
  url: https://artifacts.apis.io/linktree/skills/linktree-reply-to-inbox-messages.md
- name: linktree-report-profile-analytics
  slug: linktree-report-profile-analytics
  url: https://artifacts.apis.io/linktree/skills/linktree-report-profile-analytics.md
- name: linktree-update-profile-appearance
  slug: linktree-update-profile-appearance
  url: https://artifacts.apis.io/linktree/skills/linktree-update-profile-appearance.md
slug: linktree
tags:
- Company
- Media
- Link-in-bio
- Creator Economy
- Social Media
- Marketing
- Analytics
- MCP
- Agents
- Developer Tools
- Australia
website: https://linktr.ee/
---
