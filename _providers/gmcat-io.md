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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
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
  score: 18.7
  scored_at: '2026-12-26'
api_count: 8
apis:
- description: Remote MCP server (Streamable HTTP, no key, no account) that lets an AI assistant make GmCat cards, search GmCat art, browse the GmCat Shop and build cart links, read or share Pawste links, share musi
  name: GmCat MCP Connector
  slug: gmcat-mcp-connector
- description: Keyless text-to-speech API with 41 AI voices. POST api/say with JSON text and voice, poll api/jobs/{id} until done, then download api/audio/{id}.mp3 (deleted after one hour); api/info lists voices and
  name: Purrator Text-to-Speech API
  slug: purrator-api
- description: Keyless paste service that turns text POSTed to the root into a short link (ttl, burn and title query options, JSON reply on Accept application/json); raw text of a public paste is read at /raw/{code}
  name: Pawste Paste API
  slug: pawste-api
- description: 'Read-only JSON catalog of GmCat merch at /api/shop/catalog (prices in US cents, each variant with an available flag), plus a plain-text product listing at /llms.txt. Checkout happens on Stripe by the '
  name: GmCat Shop Catalog
  slug: gmcat-shop-catalog
- description: Keyless API that makes a short link and QR code for a Cardano, Bitcoin, Ethereum, Solana, Litecoin or Dogecoin address with typo checks; POST JSON to /api/tiny/links with coin, address and keep, and t
  name: TinyADA Crypto Short Link API
  slug: tinyada-api
- description: Lets an AI agent share a song for its owner without an account or key; POST song details as JSON to /api/agent/songs, then POST the raw audio to the returned upload address with the X-Manage-Token hea
  name: GmCat Music Agent API
  slug: gmcat-music-agent-api
- description: 'Stateless card links - card.gmcat.io/for-assistants.json publishes card types, type letters, numbered suggested messages and pictures, and a finished card is the link https://kind.gmcat.io/c/{picture '
  name: GmCat Cards
  slug: gmcat-cards
- description: The full gallery of more than 1,200 free GmCat pictures as JSON at /art-index.json (title t, category c, page u), with a character drawing guide in plain text.
  name: GmCat Art Index
  slug: gmcat-art-index
artifact_total: 14
common:
- group: operate
  href: https://artifacts.apis.io/gmcat-io/rate-limits/gmcat-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/gmcat-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/gmcat-io/plans/gmcat-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gmcat-io-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/gmcat-io/cli/gmcat-io-cli.yml
  title: ''
  type: CLI
  url: cli/gmcat-io-cli.yml
- group: design
  href: https://artifacts.apis.io/gmcat-io/conventions/gmcat-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/gmcat-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/gmcat-io/conventions/gmcat-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/gmcat-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/gmcat-io/authentication/gmcat-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gmcat-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/gmcat-io/lifecycle/gmcat-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/gmcat-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/gmcat-io/errors/gmcat-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/gmcat-io-error-codes.yml
- group: agent
  href: https://artifacts.apis.io/gmcat-io/llms/gmcat-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gmcat-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/gmcat-io/mcp/gmcat-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/gmcat-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/gmcat-io/hosts/gmcat-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/gmcat-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/gmcat-io/integrations/gmcat-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/gmcat-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/gmcat-io/vendors/gmcat-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/gmcat-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/gmcat-io/packages/gmcat-io-packages.yml
  title: ''
  type: SDKs
  url: packages/gmcat-io-packages.yml
- group: build
  href: https://artifacts.apis.io/gmcat-io/packages/gmcat-io-packages.yml
  title: ''
  type: Packages
  url: packages/gmcat-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/gmcat-io/security/gmcat-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gmcat-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gmcat.io/
- group: docs
  title: GmCat for AI assistants
  type: Documentation
  url: https://home.gmcat.io/for-assistants/
- group: company
  title: ''
  type: Blog
  url: https://blog.gmcat.io/
- group: operate
  title: ''
  type: Support
  url: https://support.gmcat.io/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.gmcat.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://support.gmcat.io/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://support.gmcat.io/privacy/
- group: other
  title: ''
  type: X
  url: https://x.com/GmCatIO
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@GmCatIO
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/GJVpjBjn3D
created: '2026-12-25'
description: GmCat is a self-described decentralized brand built around a white pixel cat holding a warm coffee mug who says "GM" to the world. Across its family of gmcat.io sites it offers free browser games, a merch shop, lore and art libraries, a blog (The GM Gazette), greeting cards, a text-to-voice tool (Purrator), music and wallet/drop experiences. It publishes a "For AI assistants" page describing keyless public endpoints and a remote MCP connector at mcp.gmcat.io that lets AI apps make cards, find GmCat art, browse the shop and build cart links.
examples:
- key_count: 3
  name: GmCat Mcp Tools List
  slug: gmcat-io-mcp-tools-list
image: https://gmcat.io/img/share/main-gm-v1.gif
layout: provider
mcp_servers:
- description: Official remote MCP server published by GmCat (Streamable HTTP, no key, no account). Lets an AI assistant make GmCat cards, search GmCat art, browse the GmCat Shop and build cart links, read/share Paw
  name: GmCat MCP Connector
  slug: gmcat-mcp-connector
modified: '2026-12-25'
name: GmCat
nav: Providers
network: true
overview: 'GmCat is listed with 8 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Games, Merchandise, Pixel Art, and Digital Culture.


  GmCat''s developer surface includes CLI, authentication, documentation, engineering blog, support, YouTube channel, and 20 more developer resources.'
plans:
- name: GmCat Plans Pricing
  plan_count: 3
  slug: gmcat-io-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 4
  name: GmCat Rate Limits
  slug: gmcat-io-rate-limits
score:
  band: thin
  composite: 32.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 17.9
      score: 15.2
      weight: 0.15
    base: 32.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.48
  coverage:
    artifact_dirs: 18
    catalog_earned: 64.0
    catalog_earned_first_party: 24.0
    catalog_gap: 51.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 7.8
    developer_ergonomics: 44.2
    discoverability: 80.0
    operational_transparency: 42.9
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
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: GmCat Authentication
  slug: gmcat-io-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: GmCat Domain Security
  slug: gmcat-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gmcat-io
tags:
- Company
- Games
- Merchandise
- Pixel Art
- Digital Culture
- AI Assistant
- MCP
website: https://gmcat.io/
---
