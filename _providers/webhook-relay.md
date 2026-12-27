---
access_model:
  confidence: high
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: documented
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 42.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for managing tunnels, webhooks, tokens, and functions.
  name: Webhook Relay API
  slug: webhook-relay-api
- baseURL: https://my.webhookrelay.com
  baseurl_source: declared
  description: Input and output grouping. Bucket allows to have multiple endpoints for the same destination or multiple destinations for fan-out style webhook forwarding.
  name: Webhook Relay Buckets API
  phrasing_intents:
  - id: getV1Buckets
    intent: List all buckets
    question: Which buckets have I created?
  - id: postV1Buckets
    intent: Create a bucket
    question: How do I create a new bucket to receive webhooks?
  - id: putV1BucketsByBucketID
    intent: Update a bucket
    question: How do I rename an existing bucket?
  - id: getV1BucketsByBucketID
    intent: Get bucket details
    question: What are the details of one bucket?
  - id: deleteV1BucketsByBucketID
    intent: Delete a bucket
    question: How do I delete a bucket I no longer need?
  phrasing_ops: 5
  slug: webhook-relay-buckets-api
- baseURL: https://my.webhookrelay.com
  baseurl_source: declared
  description: The Domains API from Webhook Relay — 2 operation(s) for domains.
  name: Webhook Relay Domains API
  phrasing_intents:
  - id: getV1Domains
    intent: List my domain reservations
    question: Which custom domains have I reserved?
  - id: postV1Domains
    intent: Reserve a custom domain
    question: How do I reserve a custom domain for my tunnels?
  - id: deleteV1DomainsByDomainID
    intent: Delete a domain reservation
    question: How do I delete a custom domain reservation?
  phrasing_ops: 3
  slug: webhook-relay-domains-api
- baseURL: https://my.webhookrelay.com
  baseurl_source: declared
  description: Webhook Relay Functions provide an easy way to extract values from webhooks and transform HTTP requests before passing them to their final destination. Function can be reused by any number of Inputs a
  name: Webhook Relay Functions API
  phrasing_intents:
  - id: getV1Functions
    intent: List all functions
    question: Which functions have I created?
  - id: postV1Functions
    intent: Create a function
    question: How do I create a new function?
  - id: putV1FunctionsByFunctionID
    intent: Update a function
    question: How do I change a function's payload?
  - id: getV1FunctionsByFunctionID
    intent: Get a function's details
    question: What driver and payload does a function use?
  - id: deleteV1FunctionsByFunctionID
    intent: Delete a function
    question: How do I delete a function?
  phrasing_ops: 5
  slug: webhook-relay-functions-api
- baseURL: https://my.webhookrelay.com
  baseurl_source: declared
  description: 'Inputs are your public endpoints. Each input serves as an inbox that you can supply to your webhooks producer (ie: Github, Docker, IFTTT)'
  name: Webhook Relay Inputs API
  phrasing_intents:
  - id: postV1BucketsByBucketIDInputs
    intent: Create a bucket input
    question: How do I get a public endpoint for a bucket?
  - id: putV1BucketsByBucketIDInputsByInputID
    intent: Update an input's response
    question: How do I change the response body or status code of an existing input?
  - id: deleteV1BucketsByBucketIDInputsByInputID
    intent: Delete an input
    question: How do I delete a bucket input?
  phrasing_ops: 3
  slug: webhook-relay-inputs-api
- baseURL: https://my.webhookrelay.com
  baseurl_source: declared
  description: Webhook logs hold the status of received and forwarded webhooks. You can use this API group to resend webhooks to one or more destinations
  name: Webhook Relay Logs API
  phrasing_intents:
  - id: getV1Logs
    intent: List webhook relay logs
    question: Which webhook requests has my relay received over a date range?
  - id: postV1LogsByLogIDAction
    intent: Resend a relay log
    question: How do I resend a single webhook relay log to its destinations?
  phrasing_ops: 2
  slug: webhook-relay-logs-api
- baseURL: https://my.webhookrelay.com
  baseurl_source: declared
  description: Outputs are destinations, where your webhooks will be forwarded. Public destinations do not require agents to be running. Internal outputs will not work without an agent.
  name: Webhook Relay Outputs API
  phrasing_intents:
  - id: postV1BucketsByBucketIDOutputs
    intent: Create an output to forward webhooks
    question: How do I forward webhooks from a bucket to a destination?
  - id: putV1BucketsByBucketIDOutputsByOutputID
    intent: Update an output's destination or rules
    question: Can I change where an existing output forwards webhooks?
  - id: deleteV1BucketsByBucketIDOutputsByOutputID
    intent: Delete an output
    question: How do I remove an output from a bucket?
  phrasing_ops: 3
  slug: webhook-relay-outputs-api
- baseURL: https://my.webhookrelay.com
  baseurl_source: declared
  description: Token key & secret pairs are used to authenticate your API calls or for agents to subscribe to webhook forwarding or open tunnels.
  name: Webhook Relay Tokens API
  phrasing_intents:
  - id: getV1Tokens
    intent: List authentication tokens
    question: Which API tokens are registered for my account?
  - id: postV1Tokens
    intent: Create an authentication token
    question: How do I generate a new token to access the API?
  - id: putV1TokensByTokenID
    intent: Update an authentication token
    question: Can I rename or change the scopes of an existing token?
  - id: deleteV1TokensByTokenID
    intent: Delete an authentication token
    question: How do I revoke an old token?
  phrasing_ops: 4
  slug: webhook-relay-tokens-api
- baseURL: https://my.webhookrelay.com
  baseurl_source: declared
  description: Tunnels allow remote access to internal web services such as local Wordpress, Jekyll or Hexo. Recommended `crypto` options are `flexible` or `tls-pass-through`.
  name: Webhook Relay Tunnels API
  phrasing_intents:
  - id: getV1Tunnels
    intent: List all tunnels
    question: Which tunnels are running on my account?
  - id: postV1Tunnels
    intent: Create a tunnel to a destination
    question: How do I tunnel traffic to a server behind my firewall?
  - id: getV1TunnelsByTunnelID
    intent: Get a tunnel's details
    question: What destination and region does a specific tunnel use?
  - id: putV1TunnelsByTunnelID
    intent: Update a tunnel's settings
    question: How do I change the destination of an existing tunnel?
  - id: deleteV1TunnelsByTunnelID
    intent: Delete a tunnel
    question: How do I remove a tunnel I no longer need?
  phrasing_ops: 5
  slug: webhook-relay-tunnels-api
artifact_total: 16
common:
- group: design
  href: https://artifacts.apis.io/webhook-relay/rules/webhook-relay-rules.yml
  title: ''
  type: Spectral
  url: rules/webhook-relay-rules.yml
- group: design
  href: https://artifacts.apis.io/webhook-relay/vocabulary/webhook-relay-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/webhook-relay-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/webhook-relay/rate-limits/webhook-relay-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/webhook-relay-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/webhook-relay/plans/webhook-relay-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/webhook-relay-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/webhook-relay/data-model/webhook-relay-data-model.yml
  title: ''
  type: DataModel
  url: data-model/webhook-relay-data-model.yml
- group: build
  href: https://artifacts.apis.io/webhook-relay/cli/webhook-relay-cli.yml
  title: ''
  type: CLI
  url: cli/webhook-relay-cli.yml
- group: auth
  href: https://artifacts.apis.io/webhook-relay/authentication/webhook-relay-authentication.yml
  title: ''
  type: Authentication
  url: authentication/webhook-relay-authentication.yml
- group: design
  href: https://artifacts.apis.io/webhook-relay/errors/webhook-relay-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/webhook-relay-problem-types.yml
- group: design
  href: https://artifacts.apis.io/webhook-relay/conformance/webhook-relay-conformance.yml
  title: ''
  type: Conformance
  url: conformance/webhook-relay-conformance.yml
- group: agent
  href: https://artifacts.apis.io/webhook-relay/llms/webhook-relay-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/webhook-relay-llms.txt
- group: auth
  href: https://artifacts.apis.io/webhook-relay/well-known/webhook-relay-my-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/webhook-relay-my-security.txt
- group: auth
  href: https://artifacts.apis.io/webhook-relay/well-known/webhook-relay-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/webhook-relay-api-security.txt
- group: agent
  href: https://artifacts.apis.io/webhook-relay/well-known/webhook-relay-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/webhook-relay-well-known.yml
- group: other
  href: https://artifacts.apis.io/webhook-relay/hosts/webhook-relay-hosts.yml
  title: ''
  type: Hosts
  url: hosts/webhook-relay-hosts.yml
- group: other
  href: https://artifacts.apis.io/webhook-relay/vendors/webhook-relay-vendors.yml
  title: ''
  type: Vendors
  url: vendors/webhook-relay-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://webhookrelay.com/webhooks/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://webhookrelay.com/tos/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.webhookrelay.com/status
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://webhookrelay.com/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://webhookrelay.com/pricing/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/webhookrelay
- group: operate
  title: ''
  type: ChangeLog
  url: https://webhookrelay.com/changelog/
- group: company
  title: ''
  type: Blog
  url: https://webhookrelay.com/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://webhookrelay.com/docs/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.webhookrelay.com/
- group: docs
  title: ''
  type: APIReference
  url: https://webhookrelay.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/webhook-relay/security/webhook-relay-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/webhook-relay-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://webhookrelay.com
- group: commercial
  href: https://artifacts.apis.io/webhook-relay/terms/webhook-relay-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/webhook-relay-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/webhook-relay/privacy/webhook-relay-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/webhook-relay-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/webhook-relay/eligibility/webhook-relay-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/webhook-relay-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/webhook-relay/ai-preferences/webhook-relay-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/webhook-relay-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/webhook-relay/data-license/webhook-relay-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/webhook-relay-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/webhookrelay/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/webhookrelay/hermes-webhookrelay
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/webhookrelay/agent-server-harness
created: '2026-10-13'
description: Webhook Relay provides a webhook gateway and forwarding service that enables developers to receive, transform, and reliably deliver webhooks to any destination, including private on‑prem servers, without exposing them to the internet. It offers persistent public URLs, durable retries, scheduling, email‑to‑webhook, custom domains, and a rich CLI, Docker image, and Kubernetes operator. Free tier with no credit card required and paid plans starting at $9.99/month, SOC 2 Type II compliance, and enterprise self‑hosted options.
finops:
- has_sources: true
  method: derived
  name: Webhook Relay Finops
  primary_unit: subscription
  service_category: ''
  slug: webhook-relay-finops
  template: false
image: https://webhookrelay.com/images/og-card.jpg
layout: provider
modified: '2026-10-13'
name: Webhook Relay
nav: Providers
network: true
overview: 'Webhook Relay publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Buckets API, Domains API, Functions API, and 6 more. Tagged areas include Company, Webhook, API Gateway, Integration, and Developer Tools.


  The Webhook Relay catalog on APIs.io includes 1 Spectral governance ruleset.


  Webhook Relay''s developer surface includes CLI, authentication, pricing, changelog, engineering blog, getting-started guide, documentation, and 29 more developer resources.'
plans:
- name: Webhook Relay Plans Pricing
  plan_count: 5
  slug: webhook-relay-plans-pricing
- name: Webhook Relay Price Estimates
  plan_count: 0
  slug: webhook-relay-price-estimates
random_paper: 17
rate_limits:
- limit_count: 1
  name: Webhook Relay Rate Limits
  slug: webhook-relay-rate-limits
rules:
- authorship: generated
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: Webhook Relay API Rules
  rule_count: 9
  severity_counts:
    error: 7
    hint: 0
    info: 1
    warn: 1
  slug: webhook-relay-rules
score:
  band: strong
  composite: 57.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.38
      facet: regulatory
      mean: 15.1
      score: 24.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.81
  coverage:
    artifact_dirs: 33
    catalog_earned: 65.8
    catalog_earned_first_party: 20.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 35.6
    contract_quality: 45.7
    developer_ergonomics: 48.1
    discoverability: 83.9
    operational_transparency: 69.0
  previous_composite: 57.8
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/webhook-relay/webhook-relay-2026-11-03T150150.png
security:
- kind: authentication
  name: Webhook Relay Authentication
  slug: webhook-relay-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Webhook Relay Domain Security
  slug: webhook-relay-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: webhook-relay
tags:
- Company
- Webhook
- API Gateway
- Integration
- Developer Tools
website: https://webhookrelay.com
---
