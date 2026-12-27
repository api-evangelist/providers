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
api_count: 1
apis:
- description: Turnout provides advocacy services for Social Security Disability, Veterans Benefits, Education Advocacy, and Healthcare.
  name: Turnout API
  slug: turnout-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/turnout/llms/turnout-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/turnout-llms.txt
- group: other
  href: https://artifacts.apis.io/turnout/hosts/turnout-hosts.yml
  title: ''
  type: Hosts
  url: hosts/turnout-hosts.yml
- group: other
  href: https://artifacts.apis.io/turnout/vendors/turnout-vendors.yml
  title: ''
  type: Vendors
  url: vendors/turnout-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.turnout.co/terms-conditions
- group: start
  title: ''
  type: SignUp
  url: https://www.turnout.co/blog/sign-up-for-turnout-understand-attestation-for-ssa-benefits
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.turnout.co/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.turnout.co/blog
- group: auth
  href: https://artifacts.apis.io/turnout/security/turnout-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/turnout-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://turnout.co
coverage:
  checked: '2026-12-18'
  detail: Provider's documentation pages are rendered via JavaScript, preventing machine-readable spec discovery.
  evidence:
  - status: 200
    url: https://www.turnout.co/service/education-advocacy/consultation
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-17'
description: Turnout helps you navigate Social Security Disability, Veterans Benefits, Education Advocacy, and Healthcare with real advocacy support and AI. As a private company, Turnout provides personalized assistance, matching clients with expert advocates to guide them through complex benefit systems, ensuring they receive the support they need throughout the process.
image: https://www.turnout.co/assets/logos/favicon-turnout-logo.png
layout: provider
modified: '2026-12-17'
name: Turnout
nav: Providers
network: true
overview: 'Turnout is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Advocacy, Healthcare, Benefits, and Artificial Intelligence.


  Turnout''s developer surface includes signup flow, engineering blog, and 7 more developer resources.'
random_paper: 1
score:
  band: emerging
  composite: 11.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.59
      facet: regulatory
      mean: 12.1
      score: 8.2
      weight: 0.15
    base: 12.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.85
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Turnout Domain Security
  slug: turnout-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: turnout
tags:
- Company
- Advocacy
- Healthcare
- Benefits
- Artificial Intelligence
website: https://turnout.co
---
