---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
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
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: hosted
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 12.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Remote Model Context Protocol server (Streamable HTTP, no authentication) that lets an AI assistant analyze a website, recommend a plan, start a sign-up confirmed by the user by e-mail, add the domain
  name: CookiePilot MCP Server
  slug: cookiepilot-mcp-server
- description: 'Client-side window.CookiePilot object and consent events exposed by the cookiepilot.js banner script: read and update consent, accept or reject all, open the preferences modal, and listen to cookiepil'
  name: CookiePilot JavaScript API
  slug: cookiepilot-javascript-api
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/cookiepilot-io/plans/cookiepilot-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cookiepilot-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/cookiepilot-io/components/cookiepilot-io-components.yml
  title: ''
  type: Components
  url: components/cookiepilot-io-components.yml
- group: design
  href: https://artifacts.apis.io/cookiepilot-io/conventions/cookiepilot-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/cookiepilot-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/cookiepilot-io/conventions/cookiepilot-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cookiepilot-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/cookiepilot-io/authentication/cookiepilot-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cookiepilot-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/cookiepilot-io/conformance/cookiepilot-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cookiepilot-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/cookiepilot-io/llms/cookiepilot-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cookiepilot-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/cookiepilot-io/mcp/cookiepilot-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cookiepilot-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/cookiepilot-io/hosts/cookiepilot-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/cookiepilot-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/cookiepilot-io/integrations/cookiepilot-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/cookiepilot-io-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/cookiepilot-io/packages/cookiepilot-io-packages.yml
  title: ''
  type: SDKs
  url: packages/cookiepilot-io-packages.yml
- group: build
  href: https://artifacts.apis.io/cookiepilot-io/packages/cookiepilot-io-packages.yml
  title: ''
  type: Packages
  url: packages/cookiepilot-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/cookiepilot-io/security/cookiepilot-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cookiepilot-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cookiepilot.io/
- group: docs
  title: ''
  type: Documentation
  url: https://cookiepilot.io/en/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://cookiepilot.io/en/installation
- group: commercial
  title: ''
  type: Pricing
  url: https://cookiepilot.io/en/pricing
- group: company
  title: ''
  type: Blog
  url: https://cookiepilot.io/en/blog
- group: operate
  title: ''
  type: Support
  url: https://cookiepilot.io/en/contact
- group: start
  title: ''
  type: Login
  url: https://app.cookiepilot.io/
- group: start
  title: ''
  type: SignUp
  url: https://app.cookiepilot.io/register
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cookiepilot.io/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cookiepilot.io/en/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mlcode-it
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://cookiepilot.io/en/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://cookiepilot.io/en/privacy
created: '2026-12-24'
description: 'CookiePilot is a European consent management platform (CMP) from CLEVER AGENT sp. z o.o. (Kleosin, Poland): a cookie consent banner with Google Consent Mode v2, tracker blocking, a consent log with proof of consent and exports, and a daily cookie scan, aimed at GDPR, ePrivacy and the Polish PKE. Sites install it with a CDN script, an npm package for React/Next.js/Vue/Nuxt, a WordPress plugin, a PrestaShop module or a Google Tag Manager template, and AI assistants can set it up end to end through a public remote MCP server that needs no authentication.'
image: https://cookiepilot.io/opengraph-image
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.cookiepilot.io over streamable HTTP; 11 tools listed.
  name: CookiePilot MCP server
  slug: cookiepilot
modified: '2026-12-24'
name: CookiePilot
nav: Providers
network: true
overview: 'CookiePilot is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consent Management, Cookies, GDPR, and Privacy.


  CookiePilot''s developer surface includes authentication, documentation, getting-started guide, pricing, engineering blog, support, signup flow, and 19 more developer resources.'
plans:
- name: CookiePilot Plans Pricing
  plan_count: 3
  slug: cookiepilot-io-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 0
  name: CookiePilot Rate Limits
  slug: cookiepilot-io-rate-limits
score:
  band: thin
  composite: 33.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.82
      facet: regulatory
      mean: 15.1
      score: 27.2
      weight: 0.15
    base: 31.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.76
  coverage:
    artifact_dirs: 15
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 46.5
    discoverability: 75.0
    operational_transparency: 4.8
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: CookiePilot Authentication
  slug: cookiepilot-io-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: CookiePilot Domain Security
  slug: cookiepilot-io-domain-security
  summary_line: TLSv1.3 · HSTS
slug: cookiepilot-io
tags:
- Company
- Consent Management
- Cookies
- GDPR
- Privacy
- Google Consent Mode
- MCP
- Compliance
website: https://cookiepilot.io/
---
