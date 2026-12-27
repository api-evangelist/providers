---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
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
    consent_identity: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://onrampfleet.com/
- group: company
  title: ''
  type: About
  url: https://onrampfleet.com/about
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://onrampfleet.com/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://onrampfleet.com/login
- group: auth
  href: https://artifacts.apis.io/onramp-payments/security/onramp-payments-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/onramp-payments-domain-security.yml
- group: other
  href: https://artifacts.apis.io/onramp-payments/privacy/onramp-payments-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/onramp-payments-privacy-policy.yml
created: '2026-07-17'
description: Onramp Payments, Inc. (ONRAMP) is a fintech company building modern payments infrastructure for the commercial trucking and fleet industry. Founded by logistics and payments veterans and backed by Canaan Partners, the company operates an enterprise-grade digital platform that replaces legacy card-based fleet payment systems. For carriers it offers cardless fuel payments at the pump, administrative spend controls, and maintenance payment solutions; for merchants it provides digital payment acceptance, pricing controls, and fraud prevention that work both in-store and at fuel pumps; and for partners it offers API integrations, broker solutions, and Transportation Management System (TMS) connections. The company markets itself as the easiest, most secure payments platform for carriers and merchants and has raised roughly $21M from investors including Canaan Partners, CEAS Investments, Contour Venture Partners, Javelin Venture Partners, and RedBlue Capital. As of this enrichment
  pass ONRAMP publishes no public developer portal, API reference, SDKs, or OpenAPI, so this profile captures verified company identity and probed domain-security posture only.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/onramp-payments.png
layout: provider
modified: '2026-07-20'
name: Onramp Payments
nav: Providers
network: true
overview: Onramp Payments is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Payments, Fintech, Trucking, and Fleet Management.
random_paper: 19
score:
  band: minimal
  composite: 7.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.8
      facet: regulatory
      mean: 19.5
      score: 7.5
      weight: 0.15
    base: 9.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.7
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 7.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 7.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/onramp-payments/onramp-payments-2026-08-07T190408.png
security:
- kind: domain-security
  name: Onramp Payments Domain Security
  slug: onramp-payments-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: onramp-payments
tags:
- Company
- Payments
- Fintech
- Trucking
- Fleet Management
- Fuel Payments
- Transportation
- Payment Processing
website: https://onrampfleet.com/
---
