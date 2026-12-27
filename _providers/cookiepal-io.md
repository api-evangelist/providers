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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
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
  score: 28.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Remote Model Context Protocol server for CookiePal. Tools plan and store local page checks for cookies set before consent, connect a CookiePal account, list and add domains, return the banner install '
  name: CookiePal MCP Server
  slug: cookiepal-mcp-server
artifact_total: 16
common:
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.cookiepal.io/
- group: operate
  href: https://artifacts.apis.io/cookiepal-io/rate-limits/cookiepal-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cookiepal-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cookiepal-io/plans/cookiepal-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cookiepal-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/cookiepal-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/cookiepal-io/cli/cookiepal-io-cli.yml
  title: ''
  type: CLI
  url: cli/cookiepal-io-cli.yml
- group: design
  href: https://artifacts.apis.io/cookiepal-io/conventions/cookiepal-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cookiepal-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/cookiepal-io/authentication/cookiepal-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cookiepal-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/cookiepal-io/scopes/cookiepal-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/cookiepal-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/cookiepal-io/conformance/cookiepal-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cookiepal-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/cookiepal-io/llms/cookiepal-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cookiepal-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/cookiepal-io/well-known/cookiepal-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cookiepal-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/cookiepal-io/hosts/cookiepal-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/cookiepal-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/cookiepal-io/integrations/cookiepal-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/cookiepal-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/cookiepal-io/vendors/cookiepal-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/cookiepal-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/cookiepal-io/packages/cookiepal-io-packages.yml
  title: ''
  type: SDKs
  url: packages/cookiepal-io-packages.yml
- group: build
  href: https://artifacts.apis.io/cookiepal-io/packages/cookiepal-io-packages.yml
  title: ''
  type: Packages
  url: packages/cookiepal-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/cookiepal-io/security/cookiepal-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cookiepal-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cookiepal.io/
- group: docs
  title: ''
  type: Documentation
  url: https://cookiepal.io/help-guide
- group: company
  title: ''
  type: Blog
  url: https://cookiepal.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://cookiepal.io/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cookiepal.io/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.cookiepal.io/terms-and-conditions
- group: start
  title: ''
  type: SignUp
  url: https://app.cookiepal.io/sign-up
- group: start
  title: ''
  type: Login
  url: https://app.cookiepal.io/sign-in
- group: operate
  title: ''
  type: Support
  url: https://cookiepal.io/support
- group: operate
  title: ''
  type: Contact
  url: https://cookiepal.io/contact-us
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cookiepal
- group: company
  title: ''
  type: About
  url: https://cookiepal.io/about-us
- group: other
  title: ''
  type: Subprocessors
  url: https://cookiepal.io/legal/sub-processors
- group: other
  title: ''
  type: DataResidency
  url: https://cookiepal.io/plugin-privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://cookiepal.io/plugin-privacy
created: '2026-12-24'
description: CookiePal is a consent management platform from CookiePal Limited (UK) for website cookie banners, cookie scanning, consent records and Google Consent Mode v2, distributed as a WordPress plugin, a Shopify app and a Google Tag Manager template. For AI agents it runs a hosted remote MCP server at mcp.cookiepal.io (OAuth 2 with PKCE) for account, domain, banner and scan-report management, and an official Claude Code, Codex and Cursor plugin with published agent skills that run page checks and crawls locally on the user's machine.
image: https://cookiepal.io/images/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.cookiepal.io over streamable HTTP requiring OAuth; 17 tools listed.
  name: CookiePal MCP Server
  slug: cookiepal
modified: '2026-12-24'
name: CookiePal
nav: Providers
network: true
overview: 'CookiePal is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consent Management, Cookies, Privacy, and GDPR.


  CookiePal''s developer surface includes CLI, authentication, documentation, engineering blog, pricing, signup flow, support, and 25 more developer resources.'
plans:
- name: CookiePal Plans Pricing
  plan_count: 5
  slug: cookiepal-io-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 2
  name: CookiePal Rate Limits
  slug: cookiepal-io-rate-limits
scopes:
- name: CookiePal Scopes
  scope_count: 4
  slug: cookiepal-io-scopes
  summary_line: 4 scopes
score:
  band: developing
  composite: 43.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.93
      facet: regulatory
      mean: 15.1
      score: 41.3
      weight: 0.15
    base: 39.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.47
  coverage:
    artifact_dirs: 17
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 72.1
    discoverability: 75.0
    operational_transparency: 23.8
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: CookiePal Authentication
  slug: cookiepal-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: CookiePal Domain Security
  slug: cookiepal-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 9
skills:
- name: banner-settings
  slug: cookiepal-io-banner-settings
  url: https://artifacts.apis.io/cookiepal-io/skills/cookiepal-io-banner-settings.md
- name: check-gcm
  slug: cookiepal-io-check-gcm
  url: https://artifacts.apis.io/cookiepal-io/skills/cookiepal-io-check-gcm.md
- name: check-one-page
  slug: cookiepal-io-check-one-page
  url: https://artifacts.apis.io/cookiepal-io/skills/cookiepal-io-check-one-page.md
- name: connect-account
  slug: cookiepal-io-connect-account
  url: https://artifacts.apis.io/cookiepal-io/skills/cookiepal-io-connect-account.md
- name: detect-stack
  slug: cookiepal-io-detect-stack
  url: https://artifacts.apis.io/cookiepal-io/skills/cookiepal-io-detect-stack.md
- name: install-banner
  slug: cookiepal-io-install-banner
  url: https://artifacts.apis.io/cookiepal-io/skills/cookiepal-io-install-banner.md
- name: match-site-design
  slug: cookiepal-io-match-site-design
  url: https://artifacts.apis.io/cookiepal-io/skills/cookiepal-io-match-site-design.md
- name: run-scan
  slug: cookiepal-io-run-scan
  url: https://artifacts.apis.io/cookiepal-io/skills/cookiepal-io-run-scan.md
- name: verify-installation
  slug: cookiepal-io-verify-installation
  url: https://artifacts.apis.io/cookiepal-io/skills/cookiepal-io-verify-installation.md
slug: cookiepal-io
tags:
- Company
- Consent Management
- Cookies
- Privacy
- GDPR
- MCP
- Compliance
- Google Consent Mode
website: https://cookiepal.io/
---
