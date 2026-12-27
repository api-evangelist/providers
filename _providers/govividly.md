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
- group: design
  href: https://artifacts.apis.io/govividly/conformance/govividly-conformance.yml
  title: ''
  type: Conformance
  url: conformance/govividly-conformance.yml
- group: agent
  href: https://artifacts.apis.io/govividly/llms/govividly-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/govividly-llms.txt
- group: agent
  href: https://artifacts.apis.io/govividly/well-known/govividly-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/govividly-well-known.yml
- group: other
  href: https://artifacts.apis.io/govividly/hosts/govividly-hosts.yml
  title: ''
  type: Hosts
  url: hosts/govividly-hosts.yml
- group: other
  href: https://artifacts.apis.io/govividly/vendors/govividly-vendors.yml
  title: ''
  type: Vendors
  url: vendors/govividly-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.govividly.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.govividly.com/pricing
- group: auth
  href: https://artifacts.apis.io/govividly/security/govividly-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/govividly-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.govividly.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.govividly.com/vividly-api
- group: docs
  title: ''
  type: APIReference
  url: https://www.govividly.com/vividly-api
- group: start
  title: ''
  type: GettingStarted
  url: https://www.govividly.com/vividly-mcp
- group: company
  title: ''
  type: Blog
  url: https://www.govividly.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.govividly.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.govividly.com/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://www.govividly.com/contact
- group: docs
  title: ''
  type: Documentation
  url: https://www.govividly.com/vividly-api
- group: docs
  title: ''
  type: APIReference
  url: https://www.govividly.com/vividly-api
- group: start
  title: ''
  type: GettingStarted
  url: https://www.govividly.com/vividly-mcp
- group: company
  title: ''
  type: Blog
  url: https://www.govividly.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.govividly.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.govividly.com/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://www.govividly.com/contact
coverage:
  checked: '2026-12-03'
  detail: The Vividly API documentation is HTML only and provides no machine‑readable OpenAPI, GraphQL, AsyncAPI, gRPC or WSDL specifications.
  evidence:
  - status: 200
    url: https://www.govividly.com/vividly-api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-02'
description: GoVividly provides AI‑driven trade promotion management software that helps brands plan, forecast, and optimize trade spend across retail channels. The platform integrates with ERP, POS, and accounting systems, offering real‑time insights, deduction management, cash application automation, and compliance reporting. It serves consumer goods, foodservice, and other CPG companies seeking to maximize ROI and streamline trade promotion processes.
layout: provider
modified: '2026-12-02'
name: GoVividly
nav: Providers
network: true
overview: 'GoVividly is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Trade Promotion Management, Deduction Management, Artificial Intelligence, Consumer Packaged Goods, and Finance.


  GoVividly''s developer surface includes pricing, documentation, API reference, getting-started guide, engineering blog, support, and 17 more developer resources.'
random_paper: 29
score:
  band: emerging
  composite: 21.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 21.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.03
  coverage:
    artifact_dirs: 11
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 51.8
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.0
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/govividly/govividly-2026-12-08T213010.png
security:
- kind: domain-security
  name: GoVividly Domain Security
  slug: govividly-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: govividly
tags:
- Trade Promotion Management
- Deduction Management
- Artificial Intelligence
- Consumer Packaged Goods
- Finance
- Sales
- ERP Integration
website: https://www.govividly.com/
---
