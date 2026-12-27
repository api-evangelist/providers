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
  href: https://artifacts.apis.io/visuary-ai/llms/visuary-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/visuary-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/visuary-ai/hosts/visuary-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/visuary-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/visuary-ai/vendors/visuary-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/visuary-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://visuary.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://visuary.ai/privacy
- group: start
  title: ''
  type: Login
  url: https://visuary.ai/login
- group: auth
  href: https://artifacts.apis.io/visuary-ai/security/visuary-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/visuary-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://visuary.ai/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://visuary.ai/
  reason: no-developer-program
  state: none
created: '2026-11-28'
description: Visuary AI provides actuarial-grade decision intelligence for brokers, carriers, and distribution partners navigating the ICHRA and ACA individual health insurance markets. By modeling contributions, plan costs, and employee selections, the platform delivers comprehensive analytics that go beyond premium comparisons, helping users make data-driven choices for both employers and employees.
image: https://visuary.ai/og-image.png
layout: provider
modified: '2026-11-28'
name: Visuary AI
nav: Providers
network: true
overview: Visuary AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include ICHRA, ACA, Decision Intelligence, Actuarial Modeling, and API Integration.
random_paper: 34
score:
  band: minimal
  composite: 10.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.04
      facet: regulatory
      mean: 16.6
      score: 9.7
      weight: 0.15
    base: 11.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.05
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 9.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Visuary AI Domain Security
  slug: visuary-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: visuary-ai
tags:
- ICHRA
- ACA
- Decision Intelligence
- Actuarial Modeling
- API Integration
- Benefits Distribution
- Health Insurance
website: https://visuary.ai/
---
