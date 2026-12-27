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
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: most
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Castle's REST API for real-time fraud and abuse detection. The Risk API scores authenticated user events (login, transaction, profile update), the Filter API scores anonymous/pre-authentication events
  name: Castle API
  slug: castle-api
artifact_total: 10
asyncapis:
- description: ''
  name: Castle Webhooks
  slug: castle-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/castle/plans/castle-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/castle-plans-pricing.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.castle.io/rss/
- group: auth
  href: https://artifacts.apis.io/castle/security/castle-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/castle-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/castle/security/castle-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/castle-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://castle.io
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.castle.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.castle.io/
- group: docs
  title: ''
  type: APIReference
  url: https://reference.castle.io
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.castle.io/docs/integration-guide
- group: operate
  title: ''
  type: Support
  url: https://castle.io/contact
- group: company
  title: ''
  type: Blog
  url: https://blog.castle.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/castle
- group: commercial
  title: ''
  type: Pricing
  url: https://castle.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.castle.io/signup/new
- group: start
  title: ''
  type: Login
  url: https://dashboard.castle.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://blog.castle.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://blog.castle.io/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.castle.io
- group: auth
  href: https://artifacts.apis.io/castle/security/castle-trust-center.yml
  title: ''
  type: Compliance
  url: security/castle-trust-center.yml
- group: build
  href: https://artifacts.apis.io/castle/packages/castle-packages.yml
  title: ''
  type: Packages
  url: packages/castle-packages.yml
- group: build
  href: https://artifacts.apis.io/castle/packages/castle-packages.yml
  title: ''
  type: SDKs
  url: packages/castle-packages.yml
- group: agent
  href: https://artifacts.apis.io/castle/llms/castle-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/castle-llms.txt
- group: auth
  href: https://artifacts.apis.io/castle/authentication/castle-authentication.yml
  title: ''
  type: Authentication
  url: authentication/castle-authentication.yml
- group: design
  href: https://artifacts.apis.io/castle/conventions/castle-conventions.yml
  title: ''
  type: Conventions
  url: conventions/castle-conventions.yml
- group: start
  href: https://artifacts.apis.io/castle/sandbox/castle-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/castle-sandbox.yml
- group: design
  href: https://artifacts.apis.io/castle/lifecycle/castle-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/castle-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/castle/changelog/castle-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/castle-changelog.yml
- group: design
  href: https://artifacts.apis.io/castle/conformance/castle-conformance.yml
  title: ''
  type: Conformance
  url: conformance/castle-conformance.yml
- group: design
  href: https://artifacts.apis.io/castle/errors/castle-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/castle-problem-types.yml
- group: design
  href: https://artifacts.apis.io/castle/data-model/castle-data-model.yml
  title: ''
  type: DataModel
  url: data-model/castle-data-model.yml
- group: design
  href: https://artifacts.apis.io/castle/components/castle-components.yml
  title: ''
  type: Components
  url: components/castle-components.yml
- group: agent
  href: https://artifacts.apis.io/castle/mcp/castle-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/castle-mcp.yml
- group: design
  href: https://artifacts.apis.io/castle/asyncapi/castle-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/castle-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/castle/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/castle/compliance/castle-compliance.yml
  title: ''
  type: Attestations
  url: compliance/castle-compliance.yml
created: '2026-07-17'
description: Castle is a fraud and account-abuse prevention platform that stops bots, credential stuffing, account takeover, and multi-accounting through behavioral analysis and device fingerprinting — without CAPTCHAs or puzzles for legitimate users. Developers integrate a client-side SDK (browser and mobile) that generates a short-lived request token, then call Castle's backend Risk API and Filter API to score authentication and transaction events in real time. Castle returns machine-learning risk scores and signals (bot, proxy/VPN, residential proxy, impossible travel, device reputation) that drive a policy rules engine, Lists, and webhooks. It serves security and trust-and-safety teams across gaming, fintech, marketplaces, and SaaS.
finops:
- has_sources: true
  method: derived
  name: Castle Finops
  primary_unit: subscription
  service_category: ''
  slug: castle-finops
  template: false
image: https://castle.io/og.png
layout: provider
modified: '2026-10-06'
name: Castle
nav: Providers
network: true
overview: 'Castle is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Fraud Prevention, Bot Detection, and Device Fingerprinting.


  The Castle catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Castle''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 28 more developer resources.'
plans:
- name: Castle Plans Pricing
  plan_count: 3
  slug: castle-plans-pricing
- name: Castle Price Estimates
  plan_count: 0
  slug: castle-price-estimates
random_paper: 36
score:
  band: developing
  composite: 50.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 15.1
      score: 18.1
      weight: 0.15
    base: 49.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.43
  coverage:
    artifact_dirs: 28
    catalog_earned: 52.0
    catalog_earned_first_party: 12.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 62.8
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 64.5
    discoverability: 73.2
    operational_transparency: 40.5
  previous_composite: 50.4
  provenance:
    conformance: first-party
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/castle/castle-2026-07-25T204740.png
security:
- kind: authentication
  name: Castle Authentication
  slug: castle-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Castle Domain Security
  slug: castle-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Castle Trust Center
  slug: castle-trust-center
  summary_line: SOC 2, GDPR
skill_count: 2
skills:
- name: Protect a login with Castle Risk API
  slug: castle-protect-login
  url: https://artifacts.apis.io/castle/skills/castle-protect-login.md
- name: Screen a signup with Castle Filter API
  slug: castle-screen-registration
  url: https://artifacts.apis.io/castle/skills/castle-screen-registration.md
slug: castle
tags:
- Company
- Security
- Fraud Prevention
- Bot Detection
- Device Fingerprinting
- Account Takeover
- Risk Scoring
- Identity
website: https://castle.io
---
