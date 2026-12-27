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
  href: https://artifacts.apis.io/volante-technologies/llms/volante-technologies-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/volante-technologies-llms.txt
- group: other
  href: https://artifacts.apis.io/volante-technologies/hosts/volante-technologies-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/volante-technologies-hosts.yml
- group: other
  href: https://artifacts.apis.io/volante-technologies/vendors/volante-technologies-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/volante-technologies-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://www.volantetech.com/register-for-evolve-2023/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.volantetech.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.volantetech.com/news/
- group: company
  title: ''
  type: Blog
  url: https://www.volantetech.com/blog/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.volantetech.com/
- group: auth
  href: https://artifacts.apis.io/volante-technologies/security/volante-technologies-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/volante-technologies-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.volantetech.com
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://volantetech.com
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: Volante Technologies provides cloud‑based payments and financial messaging solutions for banks, market infrastructures, clearing houses and corporate treasuries worldwide. With a focus on secure, high‑throughput transaction processing, Volante enables real‑time payments, compliance reporting and treasury management across more than 150 institutions in 35 countries. Their platform supports ISO 20022, SWIFT and emerging fintech standards, offering APIs for payment initiation, status tracking, reconciliation and risk analytics.
image: https://www.volantetech.com/wp-content/uploads/2022/01/cropped-favicon.png
layout: provider
modified: '2026-12-24'
name: Volante Technologies
nav: Providers
network: true
overview: 'Volante Technologies is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Payments, Financial Services, Banking, and API Platform.


  Volante Technologies'' developer surface includes signup flow, engineering blog, documentation, and 7 more developer resources.'
random_paper: 10
score:
  band: minimal
  composite: 9.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.2
      facet: regulatory
      mean: 20.4
      score: 5.7
      weight: 0.15
    base: 11.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.65
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Volante Technologies Domain Security
  slug: volante-technologies-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: volante-technologies
tags:
- Company
- Payments
- Financial Services
- Banking
- API Platform
website: https://www.volantetech.com
---
