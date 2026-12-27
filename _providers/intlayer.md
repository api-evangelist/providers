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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: false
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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 30.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Backend API for the hosted Intlayer CMS at back.intlayer.org — dictionaries, projects, organizations, environments and tags. Secured with OAuth 2.0 client_credentials (per-project access keys issued a
  name: Intlayer CMS API
  slug: intlayer-cms-api
artifact_total: 7
common:
- group: auth
  href: https://artifacts.apis.io/intlayer/security/intlayer-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/intlayer-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/intlayer/plans/intlayer-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/intlayer-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/intlayer/rate-limits/intlayer-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/intlayer-rate-limits.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://app.intlayer.org/pricing
- group: company
  title: ''
  type: BlogRSS
  url: https://intlayer.org/feed.xml
- group: company
  title: ''
  type: Website
  url: https://intlayer.org
- group: docs
  title: ''
  type: Documentation
  url: https://intlayer.org/doc/
- group: start
  title: ''
  type: GettingStarted
  url: https://intlayer.org/doc/get-started
- group: company
  title: ''
  type: Blog
  url: https://intlayer.org/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aymericzip/intlayer
- group: commercial
  title: ''
  type: Pricing
  url: https://intlayer.org/pricing
- group: start
  title: ''
  type: Login
  url: https://app.intlayer.org
- group: commercial
  title: ''
  type: TermsOfService
  url: https://intlayer.org/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://intlayer.org/privacy-notice
- group: agent
  href: https://artifacts.apis.io/intlayer/llms/intlayer-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/intlayer-llms.txt
- group: agent
  href: https://artifacts.apis.io/intlayer/mcp/intlayer-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/intlayer-mcp.yml
- group: agent
  href: https://artifacts.apis.io/intlayer/well-known/intlayer-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/intlayer-well-known.yml
- group: build
  href: https://artifacts.apis.io/intlayer/packages/intlayer-packages.yml
  title: ''
  type: Packages
  url: packages/intlayer-packages.yml
- group: build
  href: https://artifacts.apis.io/intlayer/packages/intlayer-packages.yml
  title: ''
  type: SDKs
  url: packages/intlayer-packages.yml
- group: design
  href: https://artifacts.apis.io/intlayer/conformance/intlayer-conformance.yml
  title: ''
  type: Conformance
  url: conformance/intlayer-conformance.yml
- group: agent
  href: https://artifacts.apis.io/intlayer/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/intlayer/cli/intlayer-cli.yml
  title: ''
  type: CLI
  url: cli/intlayer-cli.yml
- group: commercial
  href: https://artifacts.apis.io/intlayer/plans/intlayer-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/intlayer-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/intlayer/changelog/intlayer-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/intlayer-changelog.yml
- group: auth
  href: https://artifacts.apis.io/intlayer/security/intlayer-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/intlayer-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/intlayer/terms/intlayer-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/intlayer-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/intlayer/privacy/intlayer-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/intlayer-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/intlayer/eligibility/intlayer-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/intlayer-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/intlayer/data-license/intlayer-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/intlayer-data-license.yml
created: '2026-08-26'
description: Intlayer is an internationalisation (i18n) framework for modern web applications, providing one way to manage multilingual content across React, Next.js, Vue, Svelte, Solid, Nuxt and Astro. Beyond the open-source (Apache-2.0) framework it operates a hosted CMS API at back.intlayer.org secured with OAuth 2.0 client credentials, publishes an RFC 9727 API catalog, a machine-readable agent authentication guide (auth.md), and ships an official MCP server both hosted (mcp.intlayer.org) and as a stdio package (@intlayer/mcp), alongside extensive documentation written for agents as well as humans.
finops:
- has_sources: true
  method: derived
  name: Intlayer Finops
  primary_unit: subscription
  service_category: ''
  slug: intlayer-finops
  template: false
image: https://intlayer.org/github-social-preview.png
layout: provider
mcp_servers:
- description: Official Intlayer MCP server, shipped both as a hosted remote server (Streamable HTTP at https://mcp.intlayer.org — public, no authentication, free to use, with a stated concurrent connection limit) a
  name: Intlayer MCP Server
  slug: intlayer-mcp-server
modified: '2026-10-06'
name: Intlayer
nav: Providers
network: true
overview: 'Intlayer is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include i18n, Internationalization, Localization, React, and Next.js.


  Intlayer''s developer surface includes pricing, documentation, getting-started guide, engineering blog, CLI, changelog, and 23 more developer resources.'
plans:
- name: Intlayer Plans Pricing
  plan_count: 3
  slug: intlayer-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 0
  name: Intlayer Rate Limits
  slug: intlayer-rate-limits
score:
  band: developing
  composite: 42.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.04
      facet: regulatory
      mean: 15.1
      score: 22.0
      weight: 0.15
    base: 40.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.99
  coverage:
    artifact_dirs: 28
    catalog_earned: 52.0
    catalog_earned_first_party: 12.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 58.1
    discoverability: 85.0
    operational_transparency: 19.0
  previous_composite: 42.0
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/intlayer/intlayer-2026-09-02T145917.png
security:
- kind: authentication
  name: Intlayer Authentication
  slug: intlayer-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Intlayer Domain Security
  slug: intlayer-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: intlayer
tags:
- i18n
- Internationalization
- Localization
- React
- Next.js
- CMS
- MCP
website: https://intlayer.org
---
