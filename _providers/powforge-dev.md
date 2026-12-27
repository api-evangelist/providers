---
access_model:
  confidence: high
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
  - rate-limits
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 8.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: HTTP endpoints behind the self-hosted proof-of-work CAPTCHA widget. The README lists GET /api/challenge (get a new PoW challenge), POST /api/verify (submit a solution and get a token) and POST /api/to
  name: PowForge CAPTCHA API
  slug: powforge-captcha-api
- description: HTTP lookup for the Depth-of-Identity score of a Nostr public key. The Depth page documents it as "GET relay.powforge.dev/api/identity/:pubkey". No machine-readable contract is published.
  name: PowForge Depth-of-Identity API
  slug: powforge-depth-of-identity-api
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/powforge-dev/rate-limits/powforge-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/powforge-dev-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/powforge-dev/plans/powforge-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/powforge-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/powforge-dev/components/powforge-dev-components.yml
  title: ''
  type: Components
  url: components/powforge-dev-components.yml
- group: design
  href: https://artifacts.apis.io/powforge-dev/conventions/powforge-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/powforge-dev-conventions.yml
- group: auth
  href: https://artifacts.apis.io/powforge-dev/authentication/powforge-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/powforge-dev-authentication.yml
- group: design
  href: https://artifacts.apis.io/powforge-dev/conformance/powforge-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/powforge-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/powforge-dev/mcp/powforge-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/powforge-dev-mcp.yml
- group: other
  href: https://artifacts.apis.io/powforge-dev/hosts/powforge-dev-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/powforge-dev-hosts.yml
- group: build
  href: https://artifacts.apis.io/powforge-dev/integrations/powforge-dev-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/powforge-dev-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/powforge-dev/packages/powforge-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/powforge-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/powforge-dev/packages/powforge-dev-packages.yml
  title: ''
  type: Packages
  url: packages/powforge-dev-packages.yml
- group: company
  title: ''
  type: Website
  url: https://powforge.dev/
- group: auth
  href: https://artifacts.apis.io/powforge-dev/security/powforge-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/powforge-dev-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://powforge.dev/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://powforge.dev/onboard/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/zekebuilds-lab
- group: other
  title: ''
  type: Whitepaper
  url: https://powforge.dev/whitepaper/
coverage:
  checked: '2026-12-24'
  detail: PowForge documents its CAPTCHA endpoints (/api/challenge, /api/verify, /api/token/verify on captcha.powforge.dev) only as a markdown table in the zekebuilds-lab/captcha README and its identity lookup only as one line on powforge.dev/depth/; no OpenAPI, AsyncAPI or other contract is published on powforge.dev, its subhosts or its GitHub org.
  evidence:
  - status: 200
    url: https://powforge.dev/captcha/
  - status: 200
    url: https://powforge.dev/depth/
  - status: 404
    url: https://powforge.dev/openapi.json
  - status: 200
    url: https://github.com/zekebuilds-lab/captcha
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-24'
description: PowForge (powforge.dev) runs self-hosted, open-source bot protection and anti-spam services built on proof-of-work. Visitors and AI agents prove they are real by having the browser compute a small SHA-256 hash, or by paying a few sats over Bitcoin Lightning (L402). There are no accounts, cookies or tracking. The tools include a privacy CAPTCHA that replaces reCAPTCHA, a Bot Shield page gate, a spam-free pastebin, a Nostr relay that bots cannot write to, a pay-per-question Sat Oracle and a Sat Image generator. PowForge also offers Depth-of-Identity, a decentralized identity score with no KYC, and a suite of npm MCP packages (@powforge/mcp-identity and others) that let agent builders price tool calls by identity score.
layout: provider
mcp_servers:
- description: PowForge publishes its MCP servers as npm packages that run locally over stdio (npx). They are listed in the official MCP registry under the io.github.zekebuilds-lab namespace. None of the registry en
  name: PowForge MCP servers
  slug: powforge-mcp-servers
modified: '2026-12-24'
name: PowForge
nav: Providers
network: true
overview: 'PowForge is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Bot Protection, CAPTCHA, Proof of Work, and Anti-Spam.


  PowForge''s developer surface includes authentication, engineering blog, getting-started guide, and 14 more developer resources.'
plans:
- name: PowForge Plans Pricing
  plan_count: 2
  slug: powforge-dev-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 1
  name: PowForge Rate Limits
  slug: powforge-dev-rate-limits
score:
  band: emerging
  composite: 20.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    base: 21.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.47
  coverage:
    artifact_dirs: 14
    catalog_earned: 51.0
    catalog_earned_first_party: 16.0
    catalog_gap: 64.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 41.9
    discoverability: 61.7
    operational_transparency: 23.8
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: PowForge Authentication
  slug: powforge-dev-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: PowForge Domain Security
  slug: powforge-dev-domain-security
  summary_line: TLSv1.3 · HSTS
slug: powforge-dev
tags:
- Company
- Bot Protection
- CAPTCHA
- Proof of Work
- Anti-Spam
- Lightning Network
- Nostr
- Decentralized Identity
- MCP
- AI Agents
website: https://powforge.dev/
---
