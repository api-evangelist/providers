---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
api_count: 1
apis:
- description: ValidateThat provides a platform for card sorting, tree testing, and surveys via a web interface. No public machine‑readable API contract was found.
  name: ValidateThat API
  slug: validatethat-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/validatethat-io/plans/validatethat-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/validatethat-io-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://validatethat.io/security
- group: agent
  href: https://artifacts.apis.io/validatethat-io/llms/validatethat-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/validatethat-io-llms.txt
- group: auth
  href: https://artifacts.apis.io/validatethat-io/well-known/validatethat-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/validatethat-io-security.txt
- group: auth
  href: https://artifacts.apis.io/validatethat-io/well-known/validatethat-io-lab-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/validatethat-io-lab-security.txt
- group: agent
  href: https://artifacts.apis.io/validatethat-io/well-known/validatethat-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/validatethat-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/validatethat-io/hosts/validatethat-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/validatethat-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/validatethat-io/vendors/validatethat-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/validatethat-io-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://validatethat.io/howto/how-to-validate-your-apps-onboarding-flow
- group: auth
  href: https://artifacts.apis.io/validatethat-io/security/validatethat-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/validatethat-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/validatethat-io/security/validatethat-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/validatethat-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/validatethat-io/security/validatethat-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/validatethat-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://validatethat.io/
- group: docs
  title: ''
  type: Documentation
  url: https://validatethat.io/guides
- group: commercial
  title: ''
  type: Pricing
  url: https://validatethat.io/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://validatethat.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://validatethat.io/terms
- group: auth
  title: ''
  type: Security
  url: https://validatethat.io/security
- group: operate
  title: ''
  type: Contact
  url: https://validatethat.io/contact
coverage:
  checked: '2026-11-27'
  detail: No public OpenAPI, AsyncAPI, GraphQL, or other contract was discovered despite documentation pages.
  evidence:
  - status: 307
    url: https://validatethat.io/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-27'
description: ValidateThat provides a platform for card sorting, tree testing, and surveys to help researchers and product teams gather user insights. The service offers tools to create studies, collect responses, and analyze results with visualizations such as similarity matrices and dendrograms. It supports free trials, flexible pricing, and integrates with AI providers for advanced analysis, aiming to simplify user experience research without requiring coding expertise.
layout: provider
modified: '2026-11-27'
name: ValidateThat
nav: Providers
network: true
overview: 'ValidateThat is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Card Sorting, Tree Testing, Surveys, User Research, and Product Design.


  ValidateThat''s developer surface includes getting-started guide, documentation, pricing, and 16 more developer resources.'
plans:
- name: ValidateThat Plans Pricing
  plan_count: 4
  slug: validatethat-io-plans-pricing
random_paper: 16
score:
  band: emerging
  composite: 24.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.55
      facet: regulatory
      mean: 19.5
      score: 23.2
      weight: 0.15
    base: 24.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.8
  coverage:
    artifact_dirs: 9
    catalog_earned: 42.0
    catalog_earned_first_party: 12.0
    catalog_gap: 73.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 60.7
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 23.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ValidateThat Domain Security
  slug: validatethat-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: ValidateThat Vulnerability Disclosure
  slug: validatethat-io-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: ValidateThat Trust Center
  slug: validatethat-io-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, GDPR
slug: validatethat-io
tags:
- Card Sorting
- Tree Testing
- Surveys
- User Research
- Product Design
website: https://validatethat.io/
---
