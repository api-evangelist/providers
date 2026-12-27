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
- group: agent
  href: https://artifacts.apis.io/prophet/llms/prophet-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/prophet-llms.txt
- group: other
  href: https://artifacts.apis.io/prophet/hosts/prophet-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/prophet-hosts.yml
- group: other
  href: https://artifacts.apis.io/prophet/vendors/prophet-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/prophet-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/forgeglobal
- group: auth
  href: https://artifacts.apis.io/prophet/security/prophet-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/prophet-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://prophet.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://prophet.com/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://prophet.com/terms-of-use/
- group: commercial
  title: ''
  type: Pricing
  url: https://prophet.com/de/2020/05/pricing-quick-check-pricing-optimierung-wenn-nicht-jetzt-wann-dann/
- group: other
  title: ''
  type: Leadership
  url: https://prophet.com/about/leadership/
coverage:
  checked: '2026-12-20'
  detail: Prophet is a consulting firm with no public API surface.
  evidence:
  - status: 200
    url: https://prophet.com/
  reason: not-a-software-company
  state: none
created: '2026-12-20'
description: Prophet is a business transformation consulting firm that provides strategic advisory services, data-driven insights, and technology implementation to help organizations navigate change and achieve growth. The company focuses on helping clients with digital transformation, customer experience, and operational excellence, offering expertise across industries such as finance, healthcare, and retail. Prophet’s services include market research, brand strategy, and organizational design, aiming to drive measurable impact and sustainable performance for its customers.
image: https://prophet.com/wp-content/uploads/2021/01/Prophet_Featuredimage_0121.png
layout: provider
modified: '2026-12-20'
name: Prophet
nav: Providers
network: true
overview: 'Prophet is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Consulting, Business Transformation, Digital Strategy, Data Analytics, and Customer Experience.


  Prophet''s developer surface includes pricing and 9 more developer resources.'
random_paper: 10
score:
  band: minimal
  composite: 10.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 11.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.44
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Prophet Domain Security
  slug: prophet-domain-security
  summary_line: TLSv1.3 · DMARC
slug: prophet
tags:
- Consulting
- Business Transformation
- Digital Strategy
- Data Analytics
- Customer Experience
- Company
website: https://prophet.com/
---
