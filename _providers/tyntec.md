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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: tyntec Agentic Access
  operation_count: 10
  slug: tyntec-agentic-access
  summary_line: 10 operations · 3 acting
api_count: 1
apis:
- description: Programmatic two-factor authentication and one-time passwords. Send an OTP to a recipient number (POST /otp), validate the code the user enters (POST /otp/{otp-id}/validate returning VERIFIED, EXPIRED
  name: tyntec 2FA Authentication API
  slug: tyntec-2fa-authentication-api
- description: Send and receive text messages over tyntec's global A2P SMS network. Send via POST /messaging/v1/sms, retrieve delivery status via GET /messaging/v1/messages/{requestId}, receive inbound SMS by webhoo
  name: tyntec SMS API
  slug: tyntec-sms-api
- description: One API for WhatsApp Business, Viber, and SMS. Send single (POST /messages) or bulk (POST /bulks) messages, track delivery status and events, upload and manage media, configure WhatsApp accounts / tem
  name: tyntec Conversations API
  slug: tyntec-conversations-api
- baseURL: https://api.tyntec.com/verify/v1
  baseurl_source: declared
  description: HLR reachability/roaming and global number portability lookups (NIS).
  name: tyntec Number Information API
  slug: tyntec-number-information-api
- baseURL: https://api.tyntec.com/verify/v1
  baseurl_source: declared
  description: Validate a phone number against reusable criteria templates (Verify API).
  name: tyntec Number Verification API
  slug: tyntec-number-verification-api
- baseURL: https://api.tyntec.com/verify/v1
  baseurl_source: declared
  description: Health and version metadata.
  name: tyntec Service API
  slug: tyntec-service-api
- baseURL: https://api.tyntec.com/verify/v1
  baseurl_source: declared
  description: Create and manage the criteria templates numbers are checked against.
  name: tyntec Verify Templates API
  slug: tyntec-verify-templates-api
artifact_total: 19
collections:
- collection_type: open
  name: tyntec Phone Number Intelligence Number Information API
  slug: open-tyntec-number-information-api
- collection_type: open
  name: tyntec Phone Number Intelligence Number Information Number Verification API
  slug: open-tyntec-number-verification-api
- collection_type: open
  name: tyntec Phone Number Intelligence API
  slug: open-tyntec-number-verification
- collection_type: open
  name: tyntec Phone Number Intelligence Number Information Service API
  slug: open-tyntec-service-api
- collection_type: open
  name: tyntec Phone Number Intelligence Number Information Verify Templates API
  slug: open-tyntec-verify-templates-api
common:
- group: other
  href: https://artifacts.apis.io/tyntec/capabilities/tyntec-capability-edges.yml
  title: tyntec Business Capability Map
  type: CapabilityMap
  url: capabilities/tyntec-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/tyntec/api-collection/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/tyntec/api-collection/releases
- group: agent
  href: https://artifacts.apis.io/tyntec/agentic-access/tyntec-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tyntec-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/tyntec/security/tyntec-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tyntec-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/tyntec/authentication/tyntec-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tyntec-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tyntec
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tyntec
- group: company
  title: ''
  type: Website
  url: https://www.tyntec.com
- group: docs
  title: ''
  type: Documentation
  url: https://api.tyntec.com/reference/
- group: commercial
  href: https://artifacts.apis.io/tyntec/plans/tyntec-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tyntec-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/tyntec/rate-limits/tyntec-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tyntec-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tyntec/finops/tyntec-finops.yml
  title: ''
  type: FinOps
  url: finops/tyntec-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.tyntec.com/blog
created: '2026-07-11'
description: tyntec is a CPaaS (Communications Platform as a Service) provider whose api.tyntec.com REST APIs let businesses verify, authenticate, and engage mobile consumers worldwide. The platform covers phone number verification and number information (Verify API plus HLR lookup and global number portability), SMS messaging, WhatsApp Business and other chat-app channels via the Conversations API, and two-factor authentication / one-time passwords via the 2FA API. tyntec is an authorized WhatsApp Business Solution Provider. All APIs authenticate with an account API key sent in the apikey request header; tyntec publishes OpenAPI definitions for them in the public tyntec/api-collection GitHub repository.
finops:
- has_sources: true
  method: generated
  name: tyntec Finops
  primary_unit: ''
  service_category: Communications and Messaging
  slug: tyntec-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tyntec.png
layout: provider
modified: '2026-07-11'
name: tyntec
nav: Providers
network: true
overview: 'tyntec publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Number Information API, Number Verification API, Service API, and 4 more. Tagged areas include Number Verification, CPaaS, SMS, WhatsApp, and Phone Number Intelligence.


  The tyntec catalog on APIs.io includes 1 Spectral governance ruleset.


  tyntec''s developer surface includes authentication, documentation, engineering blog, and 11 more developer resources.'
plans:
- name: tyntec Plans Pricing
  plan_count: 2
  slug: tyntec-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 4
  name: tyntec Rate Limits
  slug: tyntec-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: tyntec API Rules
  rule_count: 60
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 1
  slug: tyntec-rules
score:
  band: emerging
  composite: 17.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.63
      facet: regulatory
      mean: 20.4
      score: 9.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 19.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.37
  coverage:
    artifact_dirs: 17
    catalog_earned: 46.5
    catalog_earned_first_party: 0.0
    catalog_gap: 68.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 3.7
    developer_ergonomics: 31.4
    discoverability: 66.1
    operational_transparency: 26.2
  previous_composite: 17.4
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
    score: 9.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/tyntec/tyntec-2026-09-02T164655.png
security:
- kind: authentication
  name: tyntec Authentication
  slug: tyntec-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: tyntec Domain Security
  slug: tyntec-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: tyntec
tags:
- Number Verification
- CPaaS
- SMS
- WhatsApp
- Phone Number Intelligence
- HLR Lookup
- Two-Factor Authentication
- OTP
- Messaging
- Number Portability
website: https://www.tyntec.com
---
