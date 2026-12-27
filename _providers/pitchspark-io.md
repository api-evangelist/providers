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
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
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
  score: 17.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Remote MCP server (Streamable HTTP, stateless JSON-RPC over POST) that lets AI assistants and agents search, browse and filter the scored pre-seed and seed startup pitches listed on PitchSpark by sect
  name: PitchSpark MCP Server
  slug: pitchspark-mcp-server
- description: 'Public, keyless HTTP feed of every currently listed (approved) PitchSpark pitch, served by GET https://pitchspark.io/api/functions/pitchPages as HTML, as plain text (format=txt, one Markdown line per '
  name: PitchSpark Pitch Listings
  slug: pitchspark-pitch-listings
artifact_total: 9
common:
- group: operate
  href: https://artifacts.apis.io/pitchspark-io/rate-limits/pitchspark-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pitchspark-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/pitchspark-io/plans/pitchspark-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pitchspark-io-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/pitchspark-io/changelog/pitchspark-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/pitchspark-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/pitchspark-io/conventions/pitchspark-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/pitchspark-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/pitchspark-io/conventions/pitchspark-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pitchspark-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/pitchspark-io/security/pitchspark-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/pitchspark-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/pitchspark-io/authentication/pitchspark-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pitchspark-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/pitchspark-io/scopes/pitchspark-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/pitchspark-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/pitchspark-io/lifecycle/pitchspark-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/pitchspark-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/pitchspark-io/errors/pitchspark-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/pitchspark-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/pitchspark-io/conformance/pitchspark-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pitchspark-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pitchspark-io/llms/pitchspark-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pitchspark-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/pitchspark-io/mcp/pitchspark-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pitchspark-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/pitchspark-io/well-known/pitchspark-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pitchspark-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/pitchspark-io/hosts/pitchspark-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pitchspark-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/pitchspark-io/vendors/pitchspark-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/pitchspark-io-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://pitchspark.io/
- group: company
  title: ''
  type: About
  url: https://pitchspark.io/about
- group: docs
  title: ''
  type: Documentation
  url: https://pitchspark.io/ai-connector
- group: agent
  title: ''
  type: LLMsTxt
  url: https://pitchspark.io/llms.txt
- group: commercial
  title: ''
  type: Pricing
  url: https://pitchspark.io/pricing
- group: operate
  title: ''
  type: HelpCenter
  url: https://pitchspark.io/faq
- group: operate
  title: ''
  type: Support
  url: https://pitchspark.io/Contact
- group: start
  title: ''
  type: SignUp
  url: https://pitchspark.io/signup
- group: operate
  title: ''
  type: Community
  url: https://pitchspark.io/community
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pitchspark.io/TermsOfService
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pitchspark.io/PrivacyPolicy
- group: auth
  href: https://artifacts.apis.io/pitchspark-io/security/pitchspark-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/pitchspark-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/pitchspark-io/security/pitchspark-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pitchspark-io-domain-security.yml
created: '2026-12-25'
description: PitchSpark (pitchspark.io) is a pre-seed and seed startup deal-flow marketplace. Founders get a free 0-100 pitch score across six dimensions (problem clarity, solution fit, market evidence, business model, team narrative, communication) plus a virtual roast from investor personas, then list their pitch as a Spark Card that angels, scouts, syndicate leads and micro-VCs can browse and filter; investors make first contact. PitchSpark also runs a public MCP server (streamable HTTP) that lets AI assistants search listed pitches by sector, stage, region, raise size, traction and score, and publishes plain-text and JSON pitch listings.
image: https://media.base44.com/images/public/697254add6e65846f07cb450/f327844de529fb744aeb287acfe9dd2b_og-score-your-pitch.png/v1/fill/w_1200,h_630/f327844de529fb744aeb287acfe9dd2b_og-score-your-pitch.png
layout: provider
mcp_servers:
- description: Remote MCP server at pitchspark.io requiring an API key; 14 tools listed.
  name: PitchSpark MCP Server
  slug: pitchspark-mcp-server
modified: '2026-12-25'
name: PitchSpark
nav: Providers
network: true
overview: 'PitchSpark is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Startups, Venture Capital, Deal Flow, and Pitch Decks.


  PitchSpark''s developer surface includes changelog, authentication, documentation, pricing, support, signup flow, and 23 more developer resources.'
plans:
- name: PitchSpark Plans Pricing
  plan_count: 4
  slug: pitchspark-io-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 11
  name: PitchSpark Rate Limits
  slug: pitchspark-io-rate-limits
scopes:
- name: PitchSpark Scopes
  scope_count: 5
  slug: pitchspark-io-scopes
  summary_line: 5 scopes
score:
  band: thin
  composite: 37.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.34
      facet: regulatory
      mean: 15.1
      score: 37.4
      weight: 0.15
    base: 33.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.3
  coverage:
    artifact_dirs: 18
    catalog_earned: 61.0
    catalog_earned_first_party: 24.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 75.0
    operational_transparency: 52.4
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
    score: 37.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: PitchSpark Authentication
  slug: pitchspark-io-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: PitchSpark Domain Security
  slug: pitchspark-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: PitchSpark Vulnerability Disclosure
  slug: pitchspark-io-vulnerability-disclosure
  summary_line: no policy recorded
slug: pitchspark-io
tags:
- Company
- Startups
- Venture Capital
- Deal Flow
- Pitch Decks
- Fundraising
- Investor
- MCP
- Artificial Intelligence
website: https://pitchspark.io/
---
