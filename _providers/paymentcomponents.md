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
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    error_semantics: documented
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
  score: 7.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Payments orchestration lowers costs, reduces regulatory burdens, eliminates unnecessary chargebacks, and creates fast, ...
  name: Payment Components API
  slug: payment-components-api
artifact_total: 5
common:
- group: other
  href: https://artifacts.apis.io/paymentcomponents/vendors/paymentcomponents-vendors.yml
  title: ''
  type: Vendors
  url: vendors/paymentcomponents-vendors.yml
- group: auth
  href: https://artifacts.apis.io/paymentcomponents/authentication/paymentcomponents-authentication.yml
  title: ''
  type: Authentication
  url: authentication/paymentcomponents-authentication.yml
- group: design
  href: https://artifacts.apis.io/paymentcomponents/errors/paymentcomponents-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/paymentcomponents-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/paymentcomponents/llms/paymentcomponents-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/paymentcomponents-llms.txt
- group: other
  href: https://artifacts.apis.io/paymentcomponents/hosts/paymentcomponents-hosts.yml
  title: ''
  type: Hosts
  url: hosts/paymentcomponents-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.aciworldwide.com/terms-of-use
- group: operate
  title: ''
  type: Support
  url: https://www.aciworldwide.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.aciworldwide.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.aciworldwide.com/newsroom
- group: company
  title: ''
  type: Blog
  url: https://www.aciworldwide.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.aciworldwide.com/tutorials/mp-guide/quick-start-guide
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aciworldwide.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/PaymentComponents
- group: auth
  href: https://artifacts.apis.io/paymentcomponents/security/paymentcomponents-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/paymentcomponents-domain-security.yml
coverage:
  checked: '2026-10-29'
  detail: Documentation is public HTML but provides no machine‑readable OpenAPI, AsyncAPI, GraphQL, or other contract.
  evidence:
  - status: 200
    url: https://docs.aciworldwide.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-28'
description: 'Payment Components is a company surfaced via the API Evangelist harvest backlog (source: g2-catalog) and added to the network as a stub for full-pipeline profiling.'
image: https://www.aciworldwide.com/wp-content/uploads/2024/07/ACI-Worldwide-Blue-No-Tagline.png
layout: provider
modified: '2026-10-28'
name: Payment Components
nav: Providers
network: true
overview: 'Payment Components is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  Payment Components'' developer surface includes authentication, support, engineering blog, getting-started guide, documentation, and 9 more developer resources.'
plans:
- name: Payment Components Plans Pricing
  plan_count: 0
  slug: paymentcomponents-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 0
  name: Payment Components Rate Limits
  slug: paymentcomponents-rate-limits
score:
  band: emerging
  composite: 16.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 16.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.92
  coverage:
    artifact_dirs: 22
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 16.9
  provenance:
    conformance: unknown
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/paymentcomponents/paymentcomponents-2026-11-03T141023.png
security:
- kind: authentication
  name: Payment Components Authentication
  slug: paymentcomponents-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Payment Components Domain Security
  slug: paymentcomponents-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: paymentcomponents
tags:
- Company
---
