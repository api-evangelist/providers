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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 3.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Alaan provides expense management, corporate cards, and business banking APIs as described in their developer documentation.
  name: Alaan API
  slug: alaan-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/alaan/plans/alaan-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/alaan-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/alaan/conformance/alaan-conformance.yml
  title: ''
  type: Conformance
  url: conformance/alaan-conformance.yml
- group: agent
  href: https://artifacts.apis.io/alaan/llms/alaan-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/alaan-llms.txt
- group: auth
  href: https://artifacts.apis.io/alaan/well-known/alaan-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/alaan-security.txt
- group: auth
  href: https://artifacts.apis.io/alaan/well-known/alaan-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/alaan-help-security.txt
- group: agent
  href: https://artifacts.apis.io/alaan/well-known/alaan-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/alaan-well-known.yml
- group: other
  href: https://artifacts.apis.io/alaan/hosts/alaan-hosts.yml
  title: ''
  type: Hosts
  url: hosts/alaan-hosts.yml
- group: other
  href: https://artifacts.apis.io/alaan/vendors/alaan-vendors.yml
  title: ''
  type: Vendors
  url: vendors/alaan-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.alaan.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.alaan.com/legal-notice
- group: auth
  title: ''
  type: Security
  url: https://www.alaan.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.alaan.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.alaan.com/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://www.alaan.com/get-started
- group: company
  title: ''
  type: Blog
  url: https://www.alaan.com/blog
- group: auth
  href: https://artifacts.apis.io/alaan/security/alaan-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/alaan-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/alaan/security/alaan-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/alaan-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.alaan.com/
coverage:
  checked: '2026-12-08'
  detail: The developer pages are JavaScript‑rendered and no machine‑readable OpenAPI or other contract could be retrieved.
  evidence:
  - status: 200
    url: https://www.alaan.com/get-started
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-08'
description: Alaan is an AI-native expense management platform serving businesses across the Middle East. It combines corporate cards, a business bank account, international transfers, expense tracking, and accounting automation into a single intelligent solution. Trusted by thousands of companies, Alaan leverages artificial intelligence to streamline finance workflows, provide real‑time spend insights, and reduce manual effort for finance teams.
image: https://cdn.prod.website-files.com/67e10dcaaf126c255a9bed2e/6837cbe3da0b6c0312cc406a_open-graph.jpg
layout: provider
modified: '2026-12-08'
name: Alaan
nav: Providers
network: true
overview: 'Alaan is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Expense Management, Artificial Intelligence, Corporate Cards, and Business Banking.


  Alaan''s developer surface includes pricing, getting-started guide, engineering blog, and 15 more developer resources.'
plans:
- name: Alaan Plans Pricing
  plan_count: 2
  slug: alaan-plans-pricing
random_paper: 29
score:
  band: emerging
  composite: 24.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.51
      facet: regulatory
      mean: 20.4
      score: 23.8
      weight: 0.15
    base: 23.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.01
  coverage:
    artifact_dirs: 12
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 75.0
    operational_transparency: 9.5
  previous_composite: 24.0
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 23.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Alaan Domain Security
  slug: alaan-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Alaan Vulnerability Disclosure
  slug: alaan-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: alaan
tags:
- Finance
- Expense Management
- Artificial Intelligence
- Corporate Cards
- Business Banking
- Company
website: https://www.alaan.com/
---
