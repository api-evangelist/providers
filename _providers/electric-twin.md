---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/electric-twin/plans/electric-twin-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/electric-twin-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/electric-twin/conformance/electric-twin-conformance.yml
  title: ''
  type: Conformance
  url: conformance/electric-twin-conformance.yml
- group: agent
  href: https://artifacts.apis.io/electric-twin/llms/electric-twin-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/electric-twin-llms.txt
- group: other
  href: https://artifacts.apis.io/electric-twin/hosts/electric-twin-hosts.yml
  title: ''
  type: Hosts
  url: hosts/electric-twin-hosts.yml
- group: other
  href: https://artifacts.apis.io/electric-twin/vendors/electric-twin-vendors.yml
  title: ''
  type: Vendors
  url: vendors/electric-twin-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.electrictwin.com/platform/pricing-testing
- group: auth
  href: https://artifacts.apis.io/electric-twin/security/electric-twin-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/electric-twin-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.electrictwin.com/
- group: company
  title: ''
  type: Blog
  url: https://www.electrictwin.com/blog
- group: company
  title: ''
  type: Newsroom
  url: https://www.electrictwin.com/news
- group: start
  title: ''
  type: Login
  url: https://merlin.electrictwin.com/
- group: operate
  title: ''
  type: Support
  url: https://www.electrictwin.com/contact-us
- group: operate
  title: ''
  type: FAQ
  url: https://www.electrictwin.com/faq
- group: company
  title: ''
  type: Careers
  url: https://www.electrictwin.com/careers
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.electrictwin.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.electrictwin.com/legal/privacy
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.electrictwin.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/electric-twin/
created: '2026-12-15'
description: Electric Twin builds synthetic audiences for enterprise research. It turns a company's own customer data into AI-modelled audiences that teams can question for research-grade answers in seconds. Its platform covers audience discovery, a research agent, and message, creative, pricing, initial-concept and A/B testing. It sells to financial services, insurance, media, retail and telecom, and states its accuracy is validated with the LSE. Customers sign in at merlin.electrictwin.com. The company is backed by Atomico. Its public site does not document a developer API.
image: https://framerusercontent.com/assets/2j0lTSiEsZvaPhXWzbsKwRrMVmc.jpg
layout: provider
modified: '2026-12-15'
name: Electric Twin
nav: Providers
network: true
overview: 'Electric Twin is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Synthetic Audiences, Market Research, Artificial Intelligence, and Consumer Insights.


  Electric Twin''s developer surface includes pricing, engineering blog, support, FAQ, and 14 more developer resources.'
plans:
- name: Electric Twin Plans Pricing
  plan_count: 1
  slug: electric-twin-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 0
  name: Electric Twin Rate Limits
  slug: electric-twin-rate-limits
score:
  band: emerging
  composite: 20.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.64
      facet: regulatory
      mean: 15.1
      score: 19.4
      weight: 0.15
    base: 19.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.16
  coverage:
    artifact_dirs: 13
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 2.7
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.5
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Electric Twin Domain Security
  slug: electric-twin-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: electric-twin
tags:
- Company
- Synthetic Audiences
- Market Research
- Artificial Intelligence
- Consumer Insights
- Message Testing
- Pricing Research
website: https://www.electrictwin.com/
---
