---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 2
  name: disban-io Agentic Access
  operation_count: 16
  slug: disban-io-agentic-access
  summary_line: 16 operations · 10 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://disban.io
  baseurl_source: declared
  description: The Auth API from disban-io — 5 operation(s) for auth.
  name: disban-io Auth API
  phrasing_intents:
  - id: countAccountSessions
    intent: Count my active browser sessions
    question: How many browser sessions are still active on my account?
  - id: manageAccount
    intent: Sign out of all sessions or delete my account
    question: How do I sign out of every browser session at once?
  - id: requestEmailCode
    intent: Request a one-time code for signup or login
    question: How do I get a one-time code to sign up with my email?
  - id: verifyEmailCode
    intent: Verify a one-time code and start a session
    question: How do I sign in with the code I received by email?
  - id: logout
    intent: Sign out of my browser session
    question: How do I sign out of the browser I'm using right now?
  phrasing_ops: 5
  slug: disban-io-auth-api
- baseURL: https://disban.io
  baseurl_source: declared
  description: The Batch API from disban-io — 1 operation(s) for batch.
  name: disban-io Batch API
  phrasing_intents:
  - id: checkBatch
    intent: Check a batch of email domains
    question: How do I check a batch of email domains for validity?
  phrasing_ops: 1
  slug: disban-io-batch-api
- baseURL: https://disban.io
  baseurl_source: declared
  description: The Check API from disban-io — 1 operation(s) for check.
  name: disban-io Check API
  phrasing_intents:
  - id: checkDomain
    intent: Check whether an email domain is disposable
    question: Is this email address disposable or a real domain?
  phrasing_ops: 1
  slug: disban-io-check-api
- baseURL: https://disban.io
  baseurl_source: declared
  description: The Features API from disban-io — 1 operation(s) for features.
  name: disban-io Features API
  phrasing_intents:
  - id: getAccountFeatures
    intent: Read my release flags and plan limits
    question: Which release flags are enabled for my account?
  phrasing_ops: 1
  slug: disban-io-features-api
- baseURL: https://disban.io
  baseurl_source: declared
  description: The Keys API from disban-io — 2 operation(s) for keys.
  name: disban-io Keys API
  phrasing_intents:
  - id: listKeys
    intent: List my API keys
    question: Which API keys have I issued?
  - id: createKey
    intent: Issue a new API key
    question: How do I get a new API key for my account?
  - id: revokeKey
    intent: Revoke an API key
    question: How do I revoke an old API key?
  phrasing_ops: 3
  slug: disban-io-keys-api
- baseURL: https://disban.io
  baseurl_source: declared
  conformant_ops: 1
  description: The Plans API from disban-io — 1 operation(s) for plans.
  name: disban-io Plans API
  phrasing_intents:
  - id: listPlans
    intent: List available plans and availability
    question: Which plans are available and what is their availability?
  phrasing_ops: 1
  slug: disban-io-plans-api
- baseURL: https://disban.io
  baseurl_source: declared
  description: The Referrals API from disban-io — 1 operation(s) for referrals.
  name: disban-io Referrals API
  phrasing_intents:
  - id: getReferrals
    intent: View my referral link and reward counts
    question: What is my referral link and how many rewards have I earned?
  phrasing_ops: 1
  slug: disban-io-referrals-api
- baseURL: https://disban.io
  baseurl_source: declared
  description: The Subscription API from disban-io — 1 operation(s) for subscription.
  name: disban-io Subscription API
  phrasing_intents:
  - id: getSubscription
    intent: Check my plan and usage
    question: Which plan am I on and how many checks have I used this month?
  - id: changePlan
    intent: Change my plan
    question: How do I switch to a different plan?
  phrasing_ops: 2
  slug: disban-io-subscription-api
- baseURL: https://disban.io
  baseurl_source: declared
  description: The Webhooks API from disban-io — 1 operation(s) for webhooks.
  name: disban-io Webhooks API
  phrasing_intents:
  - id: receiveChecks
    intent: Check email domains for disban
    question: How do I push email domains to be checked for disban?
  phrasing_ops: 1
  slug: disban-io-webhooks-api
artifact_total: 24
common:
- group: other
  href: https://artifacts.apis.io/disban-io/capabilities/disban-io-capability-edges.yml
  title: disban-io Business Capability Map
  type: CapabilityMap
  url: capabilities/disban-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/disban-io/agentic-access/disban-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/disban-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/disban-io/rate-limits/disban-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/disban-io-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/disban-io/rules/disban-io-rules.yml
  title: ''
  type: Spectral
  url: rules/disban-io-rules.yml
- group: design
  href: https://artifacts.apis.io/disban-io/json-ld/disban-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/disban-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/disban-io/vocabulary/disban-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/disban-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/disban-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/disban-io/data-model/disban-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/disban-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/disban-io/cli/disban-io-cli.yml
  title: ''
  type: CLI
  url: cli/disban-io-cli.yml
- group: auth
  href: https://artifacts.apis.io/disban-io/authentication/disban-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/disban-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/disban-io/errors/disban-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/disban-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/disban-io/conformance/disban-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/disban-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/disban-io/llms/disban-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/disban-io-llms.txt
- group: build
  href: https://artifacts.apis.io/disban-io/mcp/disban-io-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/disban-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/disban-io/mcp/disban-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/disban-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/disban-io/hosts/disban-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/disban-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/disban-io/vendors/disban-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/disban-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/disban-io/packages/disban-io-packages.yml
  title: ''
  type: SDKs
  url: packages/disban-io-packages.yml
- group: build
  href: https://artifacts.apis.io/disban-io/packages/disban-io-packages.yml
  title: ''
  type: Packages
  url: packages/disban-io-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://disban.io/terms
- group: start
  title: ''
  type: Login
  url: https://disban.io/login
- group: auth
  href: https://artifacts.apis.io/disban-io/security/disban-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/disban-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://disban.io/
- group: docs
  title: ''
  type: Documentation
  url: https://disban.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://disban.io/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://disban.io/signup
- group: operate
  title: ''
  type: Support
  url: https://disban.io/support
- group: company
  title: ''
  type: Blog
  url: https://disban.io/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://disban.io/privacy
- group: commercial
  href: https://artifacts.apis.io/disban-io/terms/disban-io-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/disban-io-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/disban-io/privacy/disban-io-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/disban-io-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/disban-io/eligibility/disban-io-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/disban-io-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/disban-io/ai-preferences/disban-io-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/disban-io-ai-preferences.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://disban.io/.well-known/agent-skills/index.json
created: '2026-10-30'
description: Disban provides an email‑domain classification API that helps developers detect disposable, free, alias, testing, parked or unknown email domains during user sign‑up flows. The service offers a free beta with 2,000 checks per month and supports GET requests without authentication for limited usage. It supplies SDKs for npm and PyPI, and an MCP server for batch checks. Disban aims to improve signup security and reduce fraud by filtering low‑quality email addresses.
image: https://disban.io/og.png
json_schemas:
- name: Account
  property_count: 1
  slug: disban-io-account
- name: Key
  property_count: 6
  slug: disban-io-key
- name: Offer
  property_count: 6
  slug: disban-io-offer
- name: Plan
  property_count: 6
  slug: disban-io-plan
- name: Subscription
  property_count: 10
  slug: disban-io-subscription
- name: Verdict
  property_count: 26
  slug: disban-io-verdict
jsonld:
- class_count: 7
  name: Disban Io Context
  property_count: 56
  slug: disban-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at disban.io.
  name: disban-io MCP Server
  slug: disban-io-mcp-yml
modified: '2026-10-30'
name: disban-io
nav: Providers
network: true
overview: 'disban-io publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Auth API, Batch API, Check API, and 6 more. Tagged areas include Company, Email, Disposable Email, Security, and Fraud Prevention.


  The disban-io catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  disban-io''s developer surface includes CLI, authentication, documentation, API reference, getting-started guide, support, engineering blog, and 27 more developer resources.'
plans:
- name: disban-io Plans Pricing
  plan_count: 0
  slug: disban-io-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 4
  name: disban-io Rate Limits
  slug: disban-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: disban-io API Rules
  rule_count: 14
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 3
  slug: disban-io-rules
score:
  band: developing
  composite: 52.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.53
  coverage:
    artifact_dirs: 40
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 22.0
    contract_quality: 67.1
    developer_ergonomics: 69.1
    discoverability: 75.0
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/disban-io/disban-io-2026-11-03T130749.png
security:
- kind: authentication
  name: disban-io Authentication
  slug: disban-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: disban-io Domain Security
  slug: disban-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: check-email-domain
  slug: disban-io-check-email-domain
  url: https://artifacts.apis.io/disban-io/skills/disban-io-check-email-domain.md
slug: disban-io
tags:
- Company
- Email
- Disposable Email
- Security
- Fraud Prevention
website: https://disban.io/
---
