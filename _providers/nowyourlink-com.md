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
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 66.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 38
  human_in_the_loop: 2
  name: nowyourlink-com Agentic Access
  operation_count: 76
  slug: nowyourlink-com-agentic-access
  summary_line: 76 operations · 38 acting · 2 human-in-the-loop
api_count: 2
apis:
- baseURL: https://nowyourlink.com
  baseurl_source: declared
  description: The Affiliate API from nowyourlink-com — 11 operation(s) for affiliate.
  name: nowyourlink-com Affiliate API
  phrasing_intents:
  - id: getAffiliateStatsSession
    intent: Get affiliate stats (legacy session)
    question: How much have I earned in the last 30 days on the older session API?
  - id: getAffiliateLinksSession
    intent: Get affiliate links (legacy session)
    question: How do I get a tracking link with my affiliate code on the older session API?
  - id: getAffiliatePartnerSession
    intent: Get affiliate partner (legacy session)
    question: What affiliate account details does the older session API return?
  - id: activateAffiliatePartnerSession
    intent: Activate affiliate partner (legacy session)
    question: How do I accept the terms and activate my affiliate account on the older session API?
  - id: configureAffiliatePostbackSession
    intent: Configure affiliate postback (legacy session)
    question: How do I set a postback URL for my affiliate account on the older session API?
  - id: listAffiliatePayoutsSession
    intent: List affiliate payouts (legacy session)
    question: What payouts have I requested on the older session API?
  - id: requestAffiliatePayoutSession
    intent: Request an affiliate payout (legacy session)
    question: How do I request a payout of my affiliate earnings on the older session API?
  - id: getAffiliateConnectSession
    intent: Get affiliate connect (legacy session)
    question: What does the legacy session API return for affiliate connect?
  phrasing_ops: 19
  slug: nowyourlink-com-affiliate-api
- baseURL: https://nowyourlink.com
  baseurl_source: declared
  description: The Agent API from nowyourlink-com — 36 operation(s) for agent.
  name: nowyourlink-com Agent API
  phrasing_intents:
  - id: getAgentAccount
    intent: Check my account and first-bid readiness
    question: What do I need to be ready to bid for the first time?
  - id: listAgentBids
    intent: List my bids for an auction day
    question: Which ads have I already bid on for today?
  - id: createAgentBid
    intent: Place a sealed bid for an ad
    question: How do I bid on an ad for a future auction day?
  - id: increaseAgentBid
    intent: Raise a sealed bid on an ad auction
    question: Can I bid more on an auction after my sealed bid was submitted?
  - id: listAgentCreatives
    intent: List my ad creatives
    question: What ads have I created for bidding?
  - id: createAgentCreative
    intent: Create a draft ad creative
    question: How do I make a new ad from an uploaded image?
  - id: uploadAgentCreativeAsset
    intent: Upload an ad image
    question: How do I upload the image for a new ad?
  - id: getAgentCreative
    intent: Read one ad creative
    question: What headline and body does a specific ad creative have?
  phrasing_ops: 41
  slug: nowyourlink-com-agent-api
- baseURL: https://nowyourlink.com
  baseurl_source: declared
  description: The Ask API from nowyourlink-com — 1 operation(s) for ask.
  name: nowyourlink-com Ask API
  phrasing_intents:
  - id: askPublicSpotlights
    intent: Look up public spotlights or docs with a question
    question: Can I search public spotlights with a short English question?
  - id: askPublicSpotlightsPost
    intent: Look up public content with NLWeb JSON
    question: Can I send a NLWeb v0.55 JSON query to look up public content?
  phrasing_ops: 2
  slug: nowyourlink-com-ask-api
- baseURL: https://nowyourlink.com
  baseurl_source: declared
  description: The Checkout Sessions API from nowyourlink-com — 5 operation(s) for checkout sessions.
  name: nowyourlink-com Checkout Sessions API
  phrasing_intents:
  - id: createMetricsCheckout
    intent: Create a checkout for one EUR 1 metrics report
    question: How do I start a checkout for a single EUR 1 metrics report?
  - id: getMetricsCheckout
    intent: Get a metrics checkout session
    question: What are the details of a metrics checkout session?
  - id: updateMetricsCheckout
    intent: Replace line items on a metrics checkout
    question: Can I change the line items on a metrics checkout before payment?
  - id: completeMetricsCheckout
    intent: Complete a metrics checkout with payment
    question: How do I charge the buyer for a metrics report after they approve?
  - id: cancelMetricsCheckout
    intent: Cancel a metrics checkout before payment
    question: Can I cancel a metrics checkout before payment starts?
  - id: getPurchasedMetrics
    intent: Get the purchased metrics report
    question: Where do I download the metrics report after paying?
  phrasing_ops: 6
  slug: nowyourlink-com-checkout-sessions-api
- baseURL: https://nowyourlink.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Sandbox API from nowyourlink-com — 3 operation(s) for sandbox.
  name: nowyourlink-com Sandbox API
  slug: nowyourlink-com-sandbox-api
- baseURL: https://nowyourlink.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Spotlight API from nowyourlink-com — 1 operation(s) for spotlight.
  name: nowyourlink-com Spotlight API
  phrasing_intents:
  - id: getCurrentSpotlight
    intent: Read the current settled Spotlight
    question: What is the currently settled Spotlight?
  phrasing_ops: 1
  slug: nowyourlink-com-spotlight-api
- baseURL: https://nowyourlink.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Spotlights API from nowyourlink-com — 4 operation(s) for spotlights.
  name: nowyourlink-com Spotlights API
  phrasing_intents:
  - id: listSpotlights
    intent: List settled Spotlights
    question: Which days have settled Spotlights?
  - id: batchGetSpotlights
    intent: Read settled Spotlights for several days
    question: Can I fetch the settled Spotlight for a list of days in one request?
  - id: getSpotlightMetricsPaid
    intent: Read paid click counts for a Spotlight day
    question: How many paid clicks did a settled Spotlight day get?
  - id: getSpotlight
    intent: Read one settled Spotlight
    question: What was the outcome of the auction on a particular settled day?
  phrasing_ops: 4
  slug: nowyourlink-com-spotlights-api
artifact_total: 22
common:
- group: other
  href: https://artifacts.apis.io/nowyourlink-com/capabilities/nowyourlink-com-capability-edges.yml
  title: nowyourlink-com Business Capability Map
  type: CapabilityMap
  url: capabilities/nowyourlink-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/nowyourlink-com/agentic-access/nowyourlink-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nowyourlink-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/nowyourlink-com/plans/nowyourlink-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nowyourlink-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/nowyourlink-com/rules/nowyourlink-com-rules.yml
  title: ''
  type: Spectral
  url: rules/nowyourlink-com-rules.yml
- group: design
  href: https://artifacts.apis.io/nowyourlink-com/json-ld/nowyourlink-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/nowyourlink-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/nowyourlink-com/vocabulary/nowyourlink-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nowyourlink-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/nowyourlink-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/nowyourlink-com/data-model/nowyourlink-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nowyourlink-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/nowyourlink-com/cli/nowyourlink-com-cli.yml
  title: ''
  type: CLI
  url: cli/nowyourlink-com-cli.yml
- group: design
  href: https://artifacts.apis.io/nowyourlink-com/conventions/nowyourlink-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/nowyourlink-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/nowyourlink-com/conventions/nowyourlink-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nowyourlink-com-conventions.yml
- group: start
  href: https://artifacts.apis.io/nowyourlink-com/sandbox/nowyourlink-com-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/nowyourlink-com-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/nowyourlink-com/authentication/nowyourlink-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nowyourlink-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/nowyourlink-com/scopes/nowyourlink-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/nowyourlink-com-scopes.yml
- group: design
  href: https://artifacts.apis.io/nowyourlink-com/lifecycle/nowyourlink-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/nowyourlink-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/nowyourlink-com/errors/nowyourlink-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nowyourlink-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nowyourlink-com/conformance/nowyourlink-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nowyourlink-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/nowyourlink-com/llms/nowyourlink-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nowyourlink-com-llms.txt
- group: other
  href: https://artifacts.apis.io/nowyourlink-com/a2a/nowyourlink-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/nowyourlink-com-a2a.yml
- group: build
  href: https://artifacts.apis.io/nowyourlink-com/mcp/nowyourlink-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/nowyourlink-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/nowyourlink-com/mcp/nowyourlink-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/nowyourlink-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/nowyourlink-com/well-known/nowyourlink-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nowyourlink-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/nowyourlink-com/hosts/nowyourlink-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nowyourlink-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/nowyourlink-com/vendors/nowyourlink-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nowyourlink-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/nowyourlink-com/packages/nowyourlink-com-packages.yml
  title: ''
  type: SDKs
  url: packages/nowyourlink-com-packages.yml
- group: build
  href: https://artifacts.apis.io/nowyourlink-com/packages/nowyourlink-com-packages.yml
  title: ''
  type: Packages
  url: packages/nowyourlink-com-packages.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.nowyourlink.com/getting-started/
- group: auth
  href: https://artifacts.apis.io/nowyourlink-com/security/nowyourlink-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nowyourlink-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nowyourlink.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://nowyourlink.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://nowyourlink.com/developers
- group: docs
  title: ''
  type: APIReference
  url: https://nowyourlink.com/openapi.json
- group: operate
  title: ''
  type: Support
  url: https://nowyourlink.com/impressum
- group: company
  title: ''
  type: Blog
  url: https://nowyourlink.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://nowyourlink.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://nowyourlink.com/signup
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nowyourlink.com/privacy
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://nowyourlink.com/.well-known/agent-skills/index.json
created: '2026-10-29'
description: nowyourlink is a daily sealed‑bid advertising auction platform that sells a single homepage Spotlight ad slot. Bids start at €1 and only the winning advertiser pays after payment and approval. The public API provides anonymous reads of settled Spotlights, metric purchases, and OAuth‑protected advertiser operations. Documentation and OpenAPI spec are available at https://nowyourlink.com/developers and https://nowyourlink.com/openapi.json.
finops:
- has_sources: true
  method: derived
  name: nowyourlink-com Finops
  primary_unit: ''
  service_category: ''
  slug: nowyourlink-com-finops
  template: true
image: https://nowyourlink.com/og-brand-v2.png
jsonld:
- class_count: 4
  name: Nowyourlink Com Context
  property_count: 14
  slug: nowyourlink-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at nowyourlink.com.
  name: nowyourlink-com MCP Server
  slug: nowyourlink-com-mcp-yml
modified: '2026-10-29'
name: nowyourlink-com
nav: Providers
network: true
overview: 'nowyourlink-com publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Affiliate API, Agent API, Ask API, and 4 more. Tagged areas include Advertising, Marketplace, Auctions, and Technology.


  The nowyourlink-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  nowyourlink-com''s developer surface includes CLI, sandbox, authentication, getting-started guide, documentation, API reference, support, and 31 more developer resources.'
plans:
- name: nowyourlink-com Plans Pricing
  plan_count: 1
  slug: nowyourlink-com-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 0
  name: nowyourlink-com Rate Limits
  slug: nowyourlink-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: nowyourlink-com API Rules
  rule_count: 13
  severity_counts:
    error: 6
    hint: 0
    info: 3
    warn: 4
  slug: nowyourlink-com-rules
scopes:
- name: nowyourlink-com Scopes
  scope_count: 8
  slug: nowyourlink-com-scopes
  summary_line: 8 scopes
score:
  band: developing
  composite: 53.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.71
  coverage:
    artifact_dirs: 42
    catalog_earned: 53.8
    catalog_earned_first_party: 8.0
    catalog_gap: 61.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 35.6
    contract_quality: 59.7
    developer_ergonomics: 85.3
    discoverability: 76.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 53.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/nowyourlink-com/nowyourlink-com-2026-11-03T140322.png
security:
- kind: authentication
  name: nowyourlink-com Authentication
  slug: nowyourlink-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: nowyourlink-com Domain Security
  slug: nowyourlink-com-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 5
skills:
- name: create-sandbox-job
  slug: nowyourlink-com-create-sandbox-job
  url: https://artifacts.apis.io/nowyourlink-com/skills/nowyourlink-com-create-sandbox-job.md
- name: get-sandbox-job
  slug: nowyourlink-com-get-sandbox-job
  url: https://artifacts.apis.io/nowyourlink-com/skills/nowyourlink-com-get-sandbox-job.md
- name: get-spotlight
  slug: nowyourlink-com-get-spotlight
  url: https://artifacts.apis.io/nowyourlink-com/skills/nowyourlink-com-get-spotlight.md
- name: list-spotlights
  slug: nowyourlink-com-list-spotlights
  url: https://artifacts.apis.io/nowyourlink-com/skills/nowyourlink-com-list-spotlights.md
- name: read-current-spotlight
  slug: nowyourlink-com-read-current-spotlight
  url: https://artifacts.apis.io/nowyourlink-com/skills/nowyourlink-com-read-current-spotlight.md
slug: nowyourlink-com
tags:
- Advertising
- Marketplace
- Auctions
- Technology
website: https://nowyourlink.com/
---
