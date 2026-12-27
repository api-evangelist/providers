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
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: documented
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://proofdraw.com/api/v1
  baseurl_source: declared
  description: The Account API from ProofDraw — 2 operation(s) for account.
  name: ProofDraw Account API
  phrasing_intents:
  - id: getV1Me
    intent: Get my account, usage and limits
    question: What are my current usage limits and account details?
  - id: patchV1Me
    intent: Update my name, email or password
    question: How do I change my account email?
  - id: putV1MeProfile
    intent: Create or replace my business profile
    question: How do I add my company's website and contact details?
  phrasing_ops: 3
  slug: proofdraw-account-api
- baseURL: https://proofdraw.com/api/v1
  baseurl_source: declared
  description: The Auth API from ProofDraw — 2 operation(s) for auth.
  name: ProofDraw Auth API
  phrasing_intents:
  - id: postV1AuthLogin
    intent: Get a fresh API key from email and password
    question: How do I get a new API key when I know my email and password?
  - id: postV1AuthRegister
    intent: Create a free-tier account with an API key
    question: Can I sign up for a free account with a name, email and password?
  phrasing_ops: 2
  slug: proofdraw-auth-api
- baseURL: https://proofdraw.com/api/v1
  baseurl_source: declared
  description: The Draws API from ProofDraw — 6 operation(s) for draws.
  name: ProofDraw Draws API
  phrasing_intents:
  - id: getV1Draws
    intent: List my draws
    question: Which draws have I created recently?
  - id: postV1Draws
    intent: Create an open draw
    question: How do I create a draw that is still open to entries?
  - id: postV1DrawsInstant
    intent: Create, add entries and seal in one call
    question: Can I create a draw, add all entries and seal it in one request?
  - id: getV1DrawsById
    intent: Fetch a draw
    question: What are the details of a draw I created?
  - id: deleteV1DrawsById
    intent: Cancel an open draw
    question: Can I cancel a draw that hasn't been sealed yet?
  - id: postV1DrawsByIdEntries
    intent: Add entries to a draw
    question: How do I add many entries to a draw at once?
  - id: postV1DrawsByIdSeal
    intent: Seal a draw
    question: How do I freeze a draw's entry list and commit it?
  - id: postV1DrawsByIdResolve
    intent: Resolve a sealed draw
    question: How do I get the winner of a sealed draw right away?
  phrasing_ops: 8
  slug: proofdraw-draws-api
- baseURL: https://proofdraw.com/api/v1
  baseurl_source: declared
  conformant_ops: 1
  description: The System API from ProofDraw — 1 operation(s) for system.
  name: ProofDraw System API
  phrasing_intents:
  - id: getHealth
    intent: Check the service health
    question: Is the ProofDraw service up and responding?
  phrasing_ops: 1
  slug: proofdraw-system-api
- baseURL: https://proofdraw.com/api/v1
  baseurl_source: declared
  description: Public, unauthenticated artifacts used to verify a draw.
  name: ProofDraw Verification API
  phrasing_intents:
  - id: getListByHash
    intent: Download a sealed draw entry list
    question: How do I download the sealed entry list for a draw?
  - id: getListByHashOts
    intent: Download the OpenTimestamps proof for a sealed list
    question: Where is the OpenTimestamps proof for a sealed draw list?
  phrasing_ops: 2
  slug: proofdraw-verification-api
artifact_total: 17
asyncapis:
- description: ''
  name: Proofdraw Webhooks
  slug: proofdraw-webhooks
collections:
- collection_type: open
  name: ProofDraw API
  slug: open-proofdraw-api
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://proofdraw.com/api
- group: commercial
  title: MIT
  type: License
  url: https://github.com/proofdraw/verifier/blob/main/LICENSE
- group: other
  href: https://artifacts.apis.io/proofdraw/overlays/proofdraw-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/proofdraw-api-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://proofdraw.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://proofdraw.com/api
- group: docs
  title: ''
  type: Documentation
  url: https://proofdraw.com/api
- group: docs
  title: ''
  type: APIReference
  url: https://proofdraw.com/api
- group: operate
  title: ''
  type: Support
  url: https://proofdraw.com/contact
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/proofdraw
- group: start
  title: ''
  type: SignUp
  url: https://proofdraw.com/register
- group: start
  title: ''
  type: Login
  url: https://proofdraw.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://proofdraw.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://proofdraw.com/privacy
- group: other
  title: ''
  type: Whitepaper
  url: https://proofdraw.com/whitepaper
- group: company
  title: ''
  type: Twitter
  url: https://x.com/proofdraw
- group: company
  title: ''
  type: LinkedIn
  url: https://linkedin.com/company/proofdraw
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/proofdraw/verifier
- group: auth
  href: https://artifacts.apis.io/proofdraw/security/proofdraw-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/proofdraw-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/proofdraw/authentication/proofdraw-authentication.yml
  title: ''
  type: Authentication
  url: authentication/proofdraw-authentication.yml
- group: design
  href: https://artifacts.apis.io/proofdraw/conventions/proofdraw-conventions.yml
  title: ''
  type: Conventions
  url: conventions/proofdraw-conventions.yml
- group: design
  href: https://artifacts.apis.io/proofdraw/errors/proofdraw-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/proofdraw-problem-types.yml
- group: design
  href: https://artifacts.apis.io/proofdraw/lifecycle/proofdraw-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/proofdraw-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/proofdraw/conformance/proofdraw-conformance.yml
  title: ''
  type: Conformance
  url: conformance/proofdraw-conformance.yml
- group: design
  href: https://artifacts.apis.io/proofdraw/data-model/proofdraw-data-model.yml
  title: ''
  type: DataModel
  url: data-model/proofdraw-data-model.yml
- group: design
  href: https://artifacts.apis.io/proofdraw/asyncapi/proofdraw-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/proofdraw-webhooks.yml
- group: start
  href: https://artifacts.apis.io/proofdraw/sandbox/proofdraw-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/proofdraw-sandbox.yml
- group: commercial
  href: https://artifacts.apis.io/proofdraw/plans/proofdraw-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/proofdraw-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/proofdraw/rate-limits/proofdraw-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/proofdraw-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/proofdraw/llms/proofdraw-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/proofdraw-llms.txt
- group: agent
  href: https://artifacts.apis.io/proofdraw/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/proofdraw/security/proofdraw-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/proofdraw-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://proofdraw.com/contact
- group: commercial
  href: https://artifacts.apis.io/proofdraw/terms/proofdraw-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/proofdraw-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/proofdraw/privacy/proofdraw-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/proofdraw-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/proofdraw/eligibility/proofdraw-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/proofdraw-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/proofdraw/data-license/proofdraw-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/proofdraw-data-license.yml
created: '2026-07-13'
description: Provably-fair random selection REST API that seals entry lists with SHA-256 commitments bound to future drand (League of Entropy) randomness rounds, producing publicly verifiable draw receipts with client-side open-source verification. A draw is created, entries are added as opaque ticket ids, then sealed against a chosen future beacon round on the quicknet (3s) or classic (30s) chain; the canonical list file is hashed, mirrored to a public GitHub repository, and anchored with OpenTimestamps, so any entrant can re-derive the winner in their own browser from public sources alone. Serves giveaways, raffles and sweepstakes, non-profit draws, audit sample selection and task allocation, with HMAC-signed webhooks and bearer API-key authentication.
finops:
- has_sources: true
  method: derived
  name: ProofDraw Finops
  primary_unit: ''
  service_category: ''
  slug: proofdraw-finops
  template: true
image: https://proofdraw.com/og.png
layout: provider
modified: '2026-08-11'
name: ProofDraw
nav: Providers
network: true
overview: 'ProofDraw publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Account API, Auth API, Draws API, and 2 more. Tagged areas include Randomness, Provably Fair, Drand, Verifiable Randomness, and Cryptography.


  The ProofDraw catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  ProofDraw''s developer surface includes pricing, documentation, API reference, support, signup flow, authentication, sandbox, and 29 more developer resources.'
plans:
- name: ProofDraw Plans Pricing
  plan_count: 2
  slug: proofdraw-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 0
  name: ProofDraw Rate Limits
  slug: proofdraw-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: ProofDraw API Rules
  rule_count: 60
  severity_counts:
    error: 52
    hint: 0
    info: 5
    warn: 3
  slug: proofdraw-rules
score:
  band: developing
  composite: 44.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.82
      facet: regulatory
      mean: 15.1
      score: 27.2
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 41.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.95
  coverage:
    artifact_dirs: 34
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 47.9
    contract_governance: 18.2
    contract_quality: 55.9
    developer_ergonomics: 35.5
    discoverability: 66.1
    operational_transparency: 16.7
  previous_composite: 44.9
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/proofdraw/proofdraw-2026-08-17T081348.png
security:
- kind: authentication
  name: ProofDraw Authentication
  slug: proofdraw-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: ProofDraw Domain Security
  slug: proofdraw-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: ProofDraw Vulnerability Disclosure
  slug: proofdraw-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
skill_count: 3
skills:
- name: Run a verifiable draw
  slug: proofdraw-run-verifiable-draw
  url: https://artifacts.apis.io/proofdraw/skills/proofdraw-run-verifiable-draw.md
- name: Schedule a draw and collect the result asynchronously
  slug: proofdraw-schedule-a-draw
  url: https://artifacts.apis.io/proofdraw/skills/proofdraw-schedule-a-draw.md
- name: Independently verify a ProofDraw result
  slug: proofdraw-verify-a-draw
  url: https://artifacts.apis.io/proofdraw/skills/proofdraw-verify-a-draw.md
slug: proofdraw
tags:
- Randomness
- Provably Fair
- Drand
- Verifiable Randomness
- Cryptography
- raffle
- Giveaways
- Sweepstakes
- Lottery
- Verification
- Webhook
- REST API
website: https://proofdraw.com/
---
