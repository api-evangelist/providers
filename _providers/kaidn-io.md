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
    agent_skills: documented
    agentic_access: derived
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
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 16
  human_in_the_loop: 0
  name: Kaidn Agentic Access
  operation_count: 25
  slug: kaidn-io-agentic-access
  summary_line: 25 operations · 16 acting
api_count: 1
apis:
- baseURL: https://api.kaidn.io
  baseurl_source: declared
  description: The same checks over many rows at once.
  name: Kaidn Bulk API
  slug: kaidn-io-bulk-api
- baseURL: https://api.kaidn.io
  baseurl_source: declared
  description: Look up a single email, IP or phone.
  name: Kaidn Checks API
  slug: kaidn-io-checks-api
- baseURL: https://api.kaidn.io
  baseurl_source: declared
  description: Per-tenant weights and thresholds.
  name: Kaidn Config API
  slug: kaidn-io-config-api
- baseURL: https://api.kaidn.io
  baseurl_source: declared
  description: Read back what was scored.
  name: Kaidn Events API
  slug: kaidn-io-events-api
- baseURL: https://api.kaidn.io
  baseurl_source: declared
  description: Your own allowlists and blocklists.
  name: Kaidn Lists API
  slug: kaidn-io-lists-api
- baseURL: https://api.kaidn.io
  baseurl_source: declared
  description: Erasure and suppression, for GDPR requests.
  name: Kaidn Privacy API
  slug: kaidn-io-privacy-api
- baseURL: https://api.kaidn.io
  baseurl_source: declared
  description: Score an event and record its outcome.
  name: Kaidn Scoring API
  slug: kaidn-io-scoring-api
- baseURL: https://api.kaidn.io
  baseurl_source: declared
  description: Health and metadata.
  name: Kaidn Service API
  slug: kaidn-io-service-api
artifact_total: 20
common:
- group: agent
  href: https://artifacts.apis.io/kaidn-io/agentic-access/kaidn-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/kaidn-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/kaidn-io/rate-limits/kaidn-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/kaidn-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/kaidn-io/plans/kaidn-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kaidn-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/kaidn-io/rules/kaidn-io-rules.yml
  title: ''
  type: Spectral
  url: rules/kaidn-io-rules.yml
- group: design
  href: https://artifacts.apis.io/kaidn-io/vocabulary/kaidn-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/kaidn-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/kaidn-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/kaidn-io/conventions/kaidn-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/kaidn-io-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://kaidn.io/trust
- group: operate
  href: https://artifacts.apis.io/kaidn-io/lifecycle/kaidn-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/kaidn-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/kaidn-io/lifecycle/kaidn-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/kaidn-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/kaidn-io/errors/kaidn-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/kaidn-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/kaidn-io/conformance/kaidn-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kaidn-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/kaidn-io/overlays/kaidn-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/kaidn-io-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/kaidn-io/llms/kaidn-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kaidn-io-llms.txt
- group: build
  href: https://artifacts.apis.io/kaidn-io/mcp/kaidn-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/kaidn-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/kaidn-io/mcp/kaidn-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/kaidn-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/kaidn-io/hosts/kaidn-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/kaidn-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/kaidn-io/vendors/kaidn-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/kaidn-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/kaidn-io/packages/kaidn-io-packages.yml
  title: ''
  type: Packages
  url: packages/kaidn-io-packages.yml
- group: build
  title: ''
  type: SDKs
  url: https://www.npmjs.com/package/@kaidn/sdk
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.kaidn.io</code
- group: auth
  href: https://artifacts.apis.io/kaidn-io/authentication/kaidn-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kaidn-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/kaidn-io/security/kaidn-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/kaidn-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/kaidn-io/security/kaidn-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kaidn-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kaidn.io/
- group: docs
  title: ''
  type: Documentation
  url: https://kaidn.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://kaidn.io/docs/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://kaidn.io/docs/quickstart
- group: company
  title: ''
  type: Blog
  url: https://kaidn.io/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/kaidn-io
- group: commercial
  title: ''
  type: Pricing
  url: https://kaidn.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://kaidn.io/register
- group: start
  title: ''
  type: Login
  url: https://kaidn.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kaidn.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kaidn.io/privacy
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/kaidn-212654/kaidn-api/overview
- group: agent
  title: ''
  type: LLMsTxt
  url: https://kaidn.io/llms.txt
- group: company
  title: ''
  type: Twitter
  url: https://x.com/kaidnio
created: '2026-12-25'
description: Kaidn is a fraud and abuse scoring API for online businesses. A single keyed call to POST /v1/score on https://api.kaidn.io scores signups, logins, trials, cashouts and redemptions and returns a score, an allow/review/block verdict and plain-English reasons. Signals include IP intelligence (datacenter, proxy, VPN, Tor, ASN classification), device fingerprinting with JA4 TLS capture, disposable and risky email detection, velocity, device reuse and anti-detect browser detection. Deterministic rules decide the score while AI writes the explanations. Kaidn offers browser and Node.js SDKs on npm, an MCP server, a Postman workspace, a free tier and self-serve onboarding.
image: https://kaidn.io/opengraph-image?e12bcda24ea2e539
layout: provider
mcp_servers:
- description: Official Kaidn MCP server (@kaidn/mcp, MIT, repo github.com/Kaidn-io/kaidn-mcp) that connects Claude, Cursor or any MCP client to a Kaidn tenant for fraud investigation and triage. The provider states
  name: Kaidn MCP server
  slug: kaidn-mcp-server
modified: '2026-12-25'
name: Kaidn
nav: Providers
network: true
overview: 'Kaidn publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Bulk API, Checks API, Config API, and 5 more. Tagged areas include Company, Fraud Prevention, Risk Scoring, Device Fingerprinting, and IP Intelligence.


  The Kaidn catalog on APIs.io includes 1 Spectral governance ruleset.


  Kaidn''s developer surface includes authentication, documentation, API reference, getting-started guide, engineering blog, pricing, signup flow, and 31 more developer resources.'
plans:
- name: Kaidn Plans Pricing
  plan_count: 5
  slug: kaidn-io-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 1
  name: Kaidn Rate Limits
  slug: kaidn-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Kaidn API Rules
  rule_count: 62
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 3
  slug: kaidn-io-rules
score:
  band: strong
  composite: 56.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.83
  coverage:
    artifact_dirs: 24
    catalog_earned: 62.8
    catalog_earned_first_party: 20.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 58.0
    developer_ergonomics: 64.5
    discoverability: 71.7
    operational_transparency: 31.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 8
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Kaidn Authentication
  slug: kaidn-io-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Kaidn Domain Security
  slug: kaidn-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Kaidn Trust Center
  slug: kaidn-io-trust-center
  summary_line: GDPR
skill_count: 4
skills:
- name: erase-a-data-subject
  slug: kaidn-io-erase-a-data-subject
  url: https://artifacts.apis.io/kaidn-io/skills/kaidn-io-erase-a-data-subject.md
- name: investigate-a-flagged-event
  slug: kaidn-io-investigate-a-flagged-event
  url: https://artifacts.apis.io/kaidn-io/skills/kaidn-io-investigate-a-flagged-event.md
- name: score-an-event-and-close-the-loop
  slug: kaidn-io-score-an-event-and-close-the-loop
  url: https://artifacts.apis.io/kaidn-io/skills/kaidn-io-score-an-event-and-close-the-loop.md
- name: screen-an-identifier
  slug: kaidn-io-screen-an-identifier
  url: https://artifacts.apis.io/kaidn-io/skills/kaidn-io-screen-an-identifier.md
slug: kaidn-io
tags:
- Company
- Fraud Prevention
- Risk Scoring
- Device Fingerprinting
- IP Intelligence
- Email Verification
- Account Takeover
- Security
- MCP
website: https://kaidn.io/
---
