---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Partner API for embedding cardless diesel and fuel payments in transportation software: a platform asks ONRAMP to authorize a fill, ONRAMP checks the fleet controls, the driver receives a one-time cod'
  name: ONRAMP Fuel Payments API
  slug: onramp-fuel-payments-api
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/onrampcard-com/well-known/onrampcard-com-intercom-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/onrampcard-com-intercom-security.txt
- group: start
  href: https://artifacts.apis.io/onrampcard-com/sandbox/onrampcard-com-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/onrampcard-com-sandbox.yml
- group: auth
  title: ''
  type: Security
  url: https://onrampfleet.com/security
- group: auth
  href: https://artifacts.apis.io/onrampcard-com/security/onrampcard-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/onrampcard-com-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/onrampcard-com/llms/onrampcard-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/onrampcard-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/onrampcard-com/well-known/onrampcard-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/onrampcard-com-security.txt
- group: auth
  href: https://artifacts.apis.io/onrampcard-com/well-known/onrampcard-com-developers-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/onrampcard-com-developers-security.txt
- group: agent
  href: https://artifacts.apis.io/onrampcard-com/well-known/onrampcard-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/onrampcard-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/onrampcard-com/hosts/onrampcard-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/onrampcard-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/onrampcard-com/vendors/onrampcard-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/onrampcard-com-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://onrampfleet.com/
- group: auth
  href: https://artifacts.apis.io/onrampcard-com/security/onrampcard-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/onrampcard-com-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://onrampfleet.com/developers/
- group: start
  title: ''
  type: Login
  url: https://developers.onrampmerchants.com/
- group: operate
  title: ''
  type: Support
  url: https://onrampfleet.com/faq
- group: operate
  title: ''
  type: HelpCenter
  url: https://intercom.help/onramp-29680ff84415
- group: commercial
  title: ''
  type: TermsOfService
  url: https://onrampfleet.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://onrampfleet.com/privacy-policy
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://onrampfleet.com/do-not-sell-or-share
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://onrampfleet.com/delete-account
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/onrampfleet/
created: '2026-12-23'
description: ONRAMP (Onramp Payments, Inc.) runs a cardless fleet fueling and commercial diesel payments platform for over-the-road trucking. Drivers pay for diesel, DEF and eligible purchases at contracted U.S. truck stops with short-lived one-time pump codes from the ONRAMP FuelPay app or through partner APIs, while fleets get spend controls, negotiated discounts, route pricing and IFTA-ready transaction data. Its APIs let TMS, telematics, in-dash, broker and fuel-program software authorize fuel payments and receive transaction records; the specifications live in a developer portal opened by reviewed access request.
image: https://onrampfleet.com/wp-content/uploads/2024/03/favicon.ico
layout: provider
modified: '2026-12-23'
name: Onramp Payments
nav: Providers
network: true
overview: 'Onramp Payments is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Payments, Fleet Management, Fuel, and Trucking.


  Onramp Payments'' developer surface includes sandbox, support, and 19 more developer resources.'
plans:
- name: Onramp Payments Plans Pricing
  plan_count: 0
  slug: onrampcard-com-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 0
  name: Onramp Payments Rate Limits
  slug: onrampcard-com-rate-limits
score:
  band: emerging
  composite: 21.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.25
      facet: regulatory
      mean: 19.5
      score: 27.8
      weight: 0.15
    base: 20.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.56
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 75.0
    operational_transparency: 9.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 27.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Onramp Payments Domain Security
  slug: onrampcard-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Onramp Payments Vulnerability Disclosure
  slug: onrampcard-com-vulnerability-disclosure
  summary_line: contact published
slug: onrampcard-com
tags:
- Company
- Payments
- Fleet Management
- Fuel
- Trucking
- Transportation
- Logistics
website: https://onrampfleet.com/
---
