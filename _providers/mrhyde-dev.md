---
access_model:
  confidence: high
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - rate-limits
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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 19.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote, stateless MCP server (streamable HTTP, JSON responses, no sessions, no key or sign-up) that lets AI agents search the Meme Studio catalog of meme templates, use their own photo, write captions
  name: Meme Studio MCP Server
  slug: meme-studio-mcp-server
artifact_total: 8
common:
- group: operate
  href: https://artifacts.apis.io/mrhyde-dev/rate-limits/mrhyde-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mrhyde-dev-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/mrhyde-dev/plans/mrhyde-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mrhyde-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/mrhyde-dev/conventions/mrhyde-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mrhyde-dev-conventions.yml
- group: auth
  href: https://artifacts.apis.io/mrhyde-dev/security/mrhyde-dev-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/mrhyde-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mrhyde-dev/authentication/mrhyde-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mrhyde-dev-authentication.yml
- group: design
  href: https://artifacts.apis.io/mrhyde-dev/lifecycle/mrhyde-dev-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/mrhyde-dev-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/mrhyde-dev/errors/mrhyde-dev-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/mrhyde-dev-error-codes.yml
- group: agent
  href: https://artifacts.apis.io/mrhyde-dev/llms/mrhyde-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mrhyde-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/mrhyde-dev/mcp/mrhyde-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/mrhyde-dev-mcp.yml
- group: auth
  href: https://artifacts.apis.io/mrhyde-dev/well-known/mrhyde-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mrhyde-dev-security.txt
- group: auth
  href: https://artifacts.apis.io/mrhyde-dev/well-known/mrhyde-dev-openwall-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mrhyde-dev-openwall-security.txt
- group: auth
  href: https://artifacts.apis.io/mrhyde-dev/well-known/mrhyde-dev-mrhyde-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mrhyde-dev-mrhyde-security.txt
- group: auth
  href: https://artifacts.apis.io/mrhyde-dev/well-known/mrhyde-dev-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mrhyde-dev-api-security.txt
- group: agent
  href: https://artifacts.apis.io/mrhyde-dev/well-known/mrhyde-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mrhyde-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/mrhyde-dev/hosts/mrhyde-dev-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/mrhyde-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/mrhyde-dev/vendors/mrhyde-dev-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/mrhyde-dev-vendors.yml
- group: build
  href: https://artifacts.apis.io/mrhyde-dev/packages/mrhyde-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/mrhyde-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/mrhyde-dev/packages/mrhyde-dev-packages.yml
  title: ''
  type: Packages
  url: packages/mrhyde-dev-packages.yml
- group: auth
  href: https://artifacts.apis.io/mrhyde-dev/security/mrhyde-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mrhyde-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mrhyde-dev/security/mrhyde-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mrhyde-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://memes.mrhyde.dev/en/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/MrHydeDev
created: '2026-12-24'
description: Meme Studio is a browser-based meme editor built by independent software engineer MrHydeDev (mrhyde.dev). It lets people make memes from a large catalog of templates and GIFs or their own photo, add free text and images and a watermark, with editing done locally so nothing leaves the user's machine. It also publishes a remote MCP server (dev.mrhyde/memes in the official MCP Registry) so AI agents can generate memes and get the finished image.
image: https://memes.mrhyde.dev/og.png
json_schemas:
- name: Mrhyde Dev Mcp Tools List
  property_count: 0
  slug: mrhyde-dev-mcp-tools-list
layout: provider
mcp_servers:
- description: Remote MCP server at memes.mrhyde.dev over streamable HTTP; 5 tools listed.
  name: Meme Studio MCP Server
  slug: dev-mrhyde-memes
modified: '2026-12-24'
name: Meme Studio
nav: Providers
network: true
overview: 'Meme Studio is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Memes, Image Editing, Generative Media, and MCP.


  Meme Studio''s developer surface includes authentication and 21 more developer resources.'
plans:
- name: Meme Studio Plans Pricing
  plan_count: 1
  slug: mrhyde-dev-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 1
  name: Meme Studio Rate Limits
  slug: mrhyde-dev-rate-limits
score:
  band: emerging
  composite: 24.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.48
      facet: regulatory
      mean: 17.9
      score: 21.1
      weight: 0.15
    base: 23.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.44
  coverage:
    artifact_dirs: 16
    catalog_earned: 58.4
    catalog_earned_first_party: 16.0
    catalog_gap: 56.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 8.6
    developer_ergonomics: 27.9
    discoverability: 85.0
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 21.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Meme Studio Authentication
  slug: mrhyde-dev-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Meme Studio Domain Security
  slug: mrhyde-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Meme Studio Vulnerability Disclosure
  slug: mrhyde-dev-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: mrhyde-dev
tags:
- Company
- Memes
- Image Editing
- Generative Media
- MCP
- Creative Tools
website: https://memes.mrhyde.dev/en/
---
