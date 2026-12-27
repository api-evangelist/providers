---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/incomechecker-com/plans/incomechecker-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/incomechecker-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/incomechecker-com/llms/incomechecker-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/incomechecker-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/incomechecker-com/well-known/incomechecker-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/incomechecker-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/incomechecker-com/hosts/incomechecker-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/incomechecker-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/incomechecker-com/vendors/incomechecker-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/incomechecker-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://incomechecker.com/terms
- group: auth
  title: ''
  type: Security
  url: https://incomechecker.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://incomechecker.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://incomechecker.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://incomechecker.com/blog
- group: auth
  href: https://artifacts.apis.io/incomechecker-com/security/incomechecker-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/incomechecker-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/incomechecker-com/security/incomechecker-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/incomechecker-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://incomechecker.com/
coverage:
  checked: '2026-11-12'
  detail: Documentation pages exist but no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL contracts were found despite probing known locations.
  evidence:
  - status: no-response
    url: https://api.incomechecker.com/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-12'
description: IncomeChecker provides free financial tools and income verification services, offering document checkers for bank statements, pay stubs, invoices, and utility bills. Based in Detroit, Michigan, the platform helps organizations quickly verify income information with simple, trustworthy tools and offers pricing plans for businesses. The service includes a range of calculators, budgeting trackers, and rental verification solutions, aiming to simplify income verification for both consumers and enterprises.
layout: provider
modified: '2026-11-12'
name: IncomeChecker
nav: Providers
network: true
overview: 'IncomeChecker is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Income Verification, Document checkers, Financial Calculators, Rent affordability, and Lending tools.


  IncomeChecker''s developer surface includes pricing, engineering blog, and 11 more developer resources.'
plans:
- name: IncomeChecker Plans Pricing
  plan_count: 3
  slug: incomechecker-com-plans-pricing
random_paper: 4
score:
  band: emerging
  composite: 17.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.84
      facet: regulatory
      mean: 15.1
      score: 20.7
      weight: 0.15
    base: 17.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.94
  coverage:
    artifact_dirs: 11
    catalog_earned: 37.0
    catalog_earned_first_party: 12.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 51.8
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 17.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/incomechecker-com/incomechecker-com-2026-12-08T220318.png
security:
- kind: domain-security
  name: IncomeChecker Domain Security
  slug: incomechecker-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: IncomeChecker Vulnerability Disclosure
  slug: incomechecker-com-vulnerability-disclosure
  summary_line: no policy recorded
slug: incomechecker-com
tags:
- Income Verification
- Document checkers
- Financial Calculators
- Rent affordability
- Lending tools
- Budgeting tools
website: https://incomechecker.com/
---
