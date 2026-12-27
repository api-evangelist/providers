---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Enapi's OCPI HUB endpoint for EV charging roaming. Implements the Open Charge Point Interface (OCPI) 2.1.1 / 2.2.1 / 2.3.0 across the Credentials, Locations, Tariffs, Tokens, Sessions, CDRs, Commands,
  name: Enapi OCPI Roaming API
  slug: enapi-ocpi-roaming-api
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://enapi.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.enapi.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.enapi.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.enapi.com/technical-documentation
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.enapi.com/getting-started
- group: start
  title: ''
  type: Login
  url: https://app.enapi.com/login
- group: start
  title: ''
  type: SignUp
  url: https://calendly.com/enapi/let-s-talk
- group: operate
  title: ''
  type: Support
  url: https://docs.enapi.com/security-compliance-and-slas/incident-management
- group: operate
  title: ''
  type: StatusPage
  url: https://status.enapi.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://enapi.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://enapi.com/privacy-policy
- group: auth
  title: ''
  type: Compliance
  url: https://docs.enapi.com/security-compliance-and-slas/compliance-and-data-residency
- group: agent
  href: https://artifacts.apis.io/enapi/llms/enapi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/enapi-llms.txt
- group: auth
  href: https://artifacts.apis.io/enapi/authentication/enapi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/enapi-authentication.yml
- group: design
  href: https://artifacts.apis.io/enapi/conventions/enapi-conventions.yml
  title: ''
  type: Conventions
  url: conventions/enapi-conventions.yml
- group: design
  href: https://artifacts.apis.io/enapi/conformance/enapi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/enapi-conformance.yml
- group: design
  href: https://artifacts.apis.io/enapi/lifecycle/enapi-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/enapi-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/enapi/sandbox/enapi-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/enapi-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/enapi/security/enapi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/enapi-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/enapi/terms/enapi-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/enapi-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/enapi/privacy/enapi-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/enapi-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/enapi/compliance/enapi-compliance.yml
  title: ''
  type: Attestations
  url: compliance/enapi-compliance.yml
created: '2026-07-17'
description: Enapi (ENAPI) operates a unified roaming and clearing platform for the electric vehicle charging industry, brokering transactions between Charge Point Operators (CPOs) and e-Mobility Service Providers (eMSPs). Rather than exposing a proprietary API, Enapi implements the open OCPI (Open Charge Point Interface) standard out-of-the-box across versions 2.1.1, 2.2.1, and 2.3.0, operating as an OCPI HUB that handles version interoperability, message routing, and endpoint fan-out on behalf of partners. Its three product lines are Roaming (peer-to-peer commercial connections while Enapi handles the technical integration), Technical (standardized OCPI onboarding with automated testing and a staging environment), and Financial CDR Clearing (real-time Charge Detail Record validation, dispute flagging, and settlement). As of early 2024 the platform connects over 700,000 charge points and works with most major eMSPs including partners such as TotalEnergies, ChargePoint, ubitricity, Plugsurfing,
  Monta, and Eneco.
image: https://enapi.com/media/pages/home/6908c67d54-1749641656/enapi_blue_inverse-web-1000x.png
layout: provider
modified: '2026-07-19'
name: Enapi
nav: Providers
network: true
overview: 'Enapi is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, EV Charging, OCPI, Roaming, and E-Mobility.


  Enapi''s developer surface includes documentation, API reference, getting-started guide, signup flow, support, authentication, sandbox, and 15 more developer resources.'
random_paper: 5
score:
  band: thin
  composite: 33.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.09
      facet: regulatory
      mean: 20.4
      score: 21.0
      weight: 0.15
    base: 33.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.52
  coverage:
    artifact_dirs: 13
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 60.5
    discoverability: 73.2
    operational_transparency: 19.0
  previous_composite: 33.5
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 21.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/enapi/enapi-2026-07-25T213259.png
security:
- kind: authentication
  name: Enapi Authentication
  slug: enapi-authentication
  summary_line: ocpi-token · 1 scheme
- kind: domain-security
  name: Enapi Domain Security
  slug: enapi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: enapi
tags:
- Company
- EV Charging
- OCPI
- Roaming
- E-Mobility
- Charge Point Operator
- eMSP
- Electric Vehicles
- CDR Clearing
- Interoperability
- Hub
website: https://enapi.com
---
