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
- description: API for SingleOps platform offering tree‑care business management functions.
  name: SingleOps API
  slug: singleops-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/singleops/plans/singleops-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/singleops-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/singleops/llms/singleops-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/singleops-llms.txt
- group: other
  href: https://artifacts.apis.io/singleops/hosts/singleops-hosts.yml
  title: ''
  type: Hosts
  url: hosts/singleops-hosts.yml
- group: other
  href: https://artifacts.apis.io/singleops/vendors/singleops-vendors.yml
  title: ''
  type: Vendors
  url: vendors/singleops-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://granum.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://granum.com/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://granum.com/lmn/pricing/
- group: company
  title: ''
  type: Newsroom
  url: https://granum.com/news/
- group: auth
  href: https://artifacts.apis.io/singleops/security/singleops-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/singleops-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://granum.com/singleops/
coverage:
  checked: '2026-12-17'
  detail: Provider documentation lists pricing but no machine‑readable API specification.
  evidence:
  - status: 0
    url: https://api.granum.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-17'
description: SingleOps provides arborist and tree‑care business management software, helping arborists organize jobs, track client expectations, and improve operational efficiency. The platform, part of Granum’s suite, offers tools for scheduling, invoicing, crew management, and reporting, tailored to the needs of tree‑care professionals.
image: https://granum.com/wp-content/uploads/2025/09/granum-launch-header-1.webp
layout: provider
modified: '2026-12-17'
name: SingleOps
nav: Providers
network: true
overview: 'SingleOps is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Tree Care, Business Management Software, Arborist Software, Operations Management, and Landscape Software.


  SingleOps'' developer surface includes pricing and 9 more developer resources.'
plans:
- name: SingleOps Plans Pricing
  plan_count: 3
  slug: singleops-plans-pricing
random_paper: 20
score:
  band: emerging
  composite: 16.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 16.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.17
  coverage:
    artifact_dirs: 9
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SingleOps Domain Security
  slug: singleops-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: singleops
tags:
- Tree Care
- Business Management Software
- Arborist Software
- Operations Management
- Landscape Software
website: https://granum.com/singleops/
---
