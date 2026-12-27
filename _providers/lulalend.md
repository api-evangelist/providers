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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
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
  score: 6.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Lulalend provides loan services; API documentation is not publicly machine-readable.
  name: Lulalend API
  slug: lulalend-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/lulalend/vendors/lulalend-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/lulalend-vendors.yml
- group: agent
  href: https://artifacts.apis.io/lulalend/llms/lulalend-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lulalend-llms.txt
- group: agent
  href: https://artifacts.apis.io/lulalend/well-known/lulalend-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lulalend-well-known.yml
- group: operate
  title: ''
  type: Support
  url: https://support.lula.co.za/
- group: start
  title: ''
  type: SignUp
  url: https://secure.lula.co.za/signup/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lula.co.za/privacy-policy/
- group: other
  href: https://artifacts.apis.io/lulalend/hosts/lulalend-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/lulalend-hosts.yml
- group: auth
  href: https://artifacts.apis.io/lulalend/security/lulalend-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lulalend-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lula.co.za
coverage:
  checked: '2026-12-18'
  detail: Probed common OpenAPI URLs on apply.lula.co.za and received 404 responses; no spec found.
  evidence:
  - status: 404
    url: https://apply.lula.co.za/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-06'
description: Lula provides digital business funding to South African small and medium enterprises. It offers a cash‑flow facility, fixed‑term loans up to R5 million, and secured funding between R5 million and R20 million, with repayment terms from 3 to 36 months. Applicants must have at least one year of trading, be a registered business, and generate monthly revenue of R40 000 or more.
image: https://www.lula.co.za/wp-content/uploads/2026/06/845Wordpress-Marketing-Website-Meta-LOGO_Web-logo-1200x630-1.jpg
layout: provider
modified: '2026-12-06'
name: Lulalend
nav: Providers
network: true
overview: 'Lulalend is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Business Funding, SME Finance, Working Capital, Secured Funding, and Fintech.


  Lulalend''s developer surface includes support, signup flow, and 7 more developer resources.'
random_paper: 9
score:
  band: minimal
  composite: 10.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 15.1
      score: 12.6
      weight: 0.15
    base: 11.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.82
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 10.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lulalend/lulalend-2026-12-08T225521.png
security:
- kind: domain-security
  name: Lulalend Domain Security
  slug: lulalend-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: lulalend
tags:
- Business Funding
- SME Finance
- Working Capital
- Secured Funding
- Fintech
website: https://lula.co.za
---
