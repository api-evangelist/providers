---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 1
  name: Prelude Agentic Access
  operation_count: 7
  slug: prelude-so-agentic-access
  summary_line: 7 operations · 6 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.prelude.dev/v2
  baseurl_source: declared
  description: Phone number intelligence - line type, carrier, and flags.
  name: Prelude Lookup API
  slug: prelude-so-lookup-api
- baseURL: https://api.prelude.dev/v2
  baseurl_source: declared
  description: Send transactional messages over SMS, RCS, and WhatsApp.
  name: Prelude Transactional API
  slug: prelude-so-transactional-api
- baseURL: https://api.prelude.dev/v2
  baseurl_source: declared
  description: Create and check one-time passcode (OTP) verifications.
  name: Prelude Verification API
  slug: prelude-so-verification-api
- baseURL: https://api.prelude.dev/v2
  baseurl_source: declared
  description: Anti-fraud risk prediction and outcome feedback.
  name: Prelude Watch API
  slug: prelude-so-watch-api
artifact_total: 16
collections:
- collection_type: open
  name: Prelude Lookup API
  slug: open-prelude-so-lookup-api
- collection_type: open
  name: Prelude Lookup Transactional API
  slug: open-prelude-so-transactional-api
- collection_type: open
  name: Prelude Lookup Verification API
  slug: open-prelude-so-verification-api
- collection_type: open
  name: Prelude Lookup Watch API
  slug: open-prelude-so-watch-api
- collection_type: open
  name: Prelude API v2
  slug: open-prelude-so
common:
- group: auth
  href: https://artifacts.apis.io/prelude-so/security/prelude-so-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/prelude-so-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/prelude-so/agentic-access/prelude-so-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/prelude-so-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/prelude-so/authentication/prelude-so-authentication.yml
  title: ''
  type: Authentication
  url: authentication/prelude-so-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/prelude-so
- group: company
  title: ''
  type: Website
  url: https://prelude.so
- group: docs
  title: ''
  type: Documentation
  url: https://docs.prelude.so
- group: commercial
  href: https://artifacts.apis.io/prelude-so/plans/prelude-so-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/prelude-so-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/prelude-so/rate-limits/prelude-so-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/prelude-so-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/prelude-so/finops/prelude-so-finops.yml
  title: ''
  type: FinOps
  url: finops/prelude-so-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://prelude.so/blog
created: '2026-07-11'
description: Prelude is a phone and email verification API - "the trust layer between your signups and your business." Its Verify API creates and checks one-time passcodes (OTP) across SMS, WhatsApp, RCS, Viber, and voice in 230+ countries, with smart multi-provider routing and built-in anti-fraud. Alongside Verify, Prelude offers Notify (transactional messaging), Lookup / Intel (phone number intelligence - line type, carrier, ported and temporary flags, CNAM), and Watch (anti-fraud risk prediction and feedback). The public REST API v2 lives at https://api.prelude.dev/v2 with Bearer API-key auth and official SDKs for Python, Node.js, Java, and Go. Prelude positions itself as a developer-first alternative to Twilio Verify.
finops:
- has_sources: true
  method: generated
  name: Prelude Finops
  primary_unit: ''
  service_category: Identity and Anti-Fraud
  slug: prelude-so-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/prelude-so.png
layout: provider
modified: '2026-07-11'
name: Prelude
nav: Providers
network: true
overview: 'Prelude publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Lookup API, Transactional API, Verification API, and 1 more. Tagged areas include Number Verification, Phone Verification, OTP, Authentication, and Fraud Prevention.


  The Prelude catalog on APIs.io includes 1 Spectral governance ruleset.


  Prelude''s developer surface includes authentication, documentation, engineering blog, and 7 more developer resources.'
plans:
- name: Prelude Plans Pricing
  plan_count: 3
  slug: prelude-so-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 3
  name: Prelude Rate Limits
  slug: prelude-so-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Prelude API Rules
  rule_count: 61
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 1
  slug: prelude-so-rules
score:
  band: thin
  composite: 28.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.05
      facet: regulatory
      mean: 20.4
      score: 6.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.54
  coverage:
    artifact_dirs: 15
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 58.3
    developer_ergonomics: 31.4
    discoverability: 66.1
    operational_transparency: 7.1
  previous_composite: 28.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 6.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/prelude-so/prelude-so-2026-10-11T112838.png
security:
- kind: authentication
  name: Prelude Authentication
  slug: prelude-so-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Prelude Domain Security
  slug: prelude-so-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: prelude-so
tags:
- Number Verification
- Phone Verification
- OTP
- Authentication
- Fraud Prevention
- Two-Factor Authentication
- SMS
- Phone Number Lookup
website: https://prelude.so
---
