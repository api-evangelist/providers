---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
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
- acting_count: 3
  human_in_the_loop: 0
  name: Sinch Verification API Agentic Access
  operation_count: 6
  slug: sinch-verify-agentic-access
  summary_line: 6 operations · 3 acting
api_count: 1
apis:
- baseURL: https://verification.api.sinch.com/verification/v1
  baseurl_source: declared
  description: Report the received code or caller ID to complete a verification.
  name: Sinch Verification API Report Verification API
  slug: sinch-verify-report-verification-api
- baseURL: https://verification.api.sinch.com/verification/v1
  baseurl_source: declared
  description: Initiate a phone number verification.
  name: Sinch Verification API Start Verification API
  slug: sinch-verify-start-verification-api
- baseURL: https://verification.api.sinch.com/verification/v1
  baseurl_source: declared
  description: Query the status of pending and completed verifications.
  name: Sinch Verification API Verification Status API
  slug: sinch-verify-verification-status-api
artifact_total: 14
collections:
- collection_type: open
  name: Sinch Verification Report Verification API
  slug: open-sinch-verify-report-verification-api
- collection_type: open
  name: Sinch Verification Report Verification Start Verification API
  slug: open-sinch-verify-start-verification-api
- collection_type: open
  name: Sinch Verification Report Verification Verification Status API
  slug: open-sinch-verify-verification-status-api
- collection_type: open
  name: Sinch Verification API
  slug: open-sinch-verify
common:
- group: company
  title: ''
  type: Blog
  url: https://sinch.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://sinch.com/blog/feed/
- group: agent
  href: https://artifacts.apis.io/sinch-verify/agentic-access/sinch-verify-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sinch-verify-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/sinch-verify/authentication/sinch-verify-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sinch-verify-authentication.yml
- group: auth
  href: https://artifacts.apis.io/sinch-verify/security/sinch-verify-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sinch-verify-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sinch
- group: company
  title: ''
  type: Website
  url: https://sinch.com/verification-api/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.sinch.com/docs/verification/introduction
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.sinch.com/
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.sinch.com/signup
- group: commercial
  href: https://artifacts.apis.io/sinch-verify/plans/sinch-verify-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sinch-verify-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sinch-verify/rate-limits/sinch-verify-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sinch-verify-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sinch-verify/finops/sinch-verify-finops.yml
  title: ''
  type: FinOps
  url: finops/sinch-verify-finops.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://sinch.com/pricing/
created: '2026-07-11'
description: 'The Sinch Verification API (Sinch Verify) is a dedicated phone number verification product for confirming that a user controls a given mobile number - the core of OTP, two-factor authentication (2FA), and anti-fraud sign-up flows. It supports four verification methods: SMS (one-time passcode), flash call (a missed call whose caller ID is the code), phone call / callout (a spoken or key-press code), and data (seamless / silent verification over the mobile data connection). A verification is started from your backend, the code or caller ID is reported back, and Sinch returns a pass/fail result; status can also be queried by id, by phone number, or by a custom reference. This entry is the product-specific treatment of the Verification API; the parent company Sinch is a global CPaaS provider (SMS, Voice, Email, Verification, Conversation) cataloged separately under the "sinch" provider entry.'
finops:
- has_sources: true
  method: generated
  name: Sinch Verification API Finops
  primary_unit: ''
  service_category: Identity and Verification
  slug: sinch-verify-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sinch-verify.png
layout: provider
modified: '2026-10-06'
name: Sinch Verification API
nav: Providers
network: true
overview: 'Sinch Verification API publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Report Verification API, Start Verification API, and Verification Status API. Tagged areas include Number Verification, Phone Verification, OTP, 2FA, and CPaaS.


  The Sinch Verification API catalog on APIs.io includes 1 Spectral governance ruleset.


  Sinch Verification API''s developer surface includes engineering blog, authentication, documentation, signup flow, pricing, and 9 more developer resources.'
plans:
- name: Sinch Verification API Plans Pricing
  plan_count: 3
  slug: sinch-verify-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 3
  name: Sinch Verification API Rate Limits
  slug: sinch-verify-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Sinch Verification API API Rules
  rule_count: 61
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 1
  slug: sinch-verify-rules
score:
  band: thin
  composite: 31.6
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
    base: 34.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.62
  coverage:
    artifact_dirs: 14
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 13.6
    contract_quality: 56.4
    developer_ergonomics: 40.7
    discoverability: 66.1
    operational_transparency: 7.1
  previous_composite: 31.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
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
screenshot: https://apis.io/screenshots/sinch-verify/sinch-verify-2026-09-02T155607.png
security:
- kind: authentication
  name: Sinch Verification API Authentication
  slug: sinch-verify-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Sinch Verification API Domain Security
  slug: sinch-verify-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sinch-verify
tags:
- Number Verification
- Phone Verification
- OTP
- 2FA
- CPaaS
- SMS Verification
- Flash Call
- Two-Factor Authentication
- Identity Verification
- Sinch
website: https://sinch.com/verification-api/
---
