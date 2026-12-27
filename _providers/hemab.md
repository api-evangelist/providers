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
- group: other
  href: https://artifacts.apis.io/hemab/hosts/hemab-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hemab-hosts.yml
- group: other
  href: https://artifacts.apis.io/hemab/vendors/hemab-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hemab-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hemab.com/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hemab.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/hemab/security/hemab-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hemab-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.hemab.com
coverage:
  checked: '2026-12-03'
  detail: GraphQL endpoint https://ir.hemab.com/graphql returns 403, indicating authentication is required.
  evidence:
  - status: 403
    url: https://ir.hemab.com/graphql
  reason: auth-required
  state: gated
created: '2026-12-03'
description: Hemab is a bleeding disorder focused biopharmaceutical company developing targeted therapies for conditions such as Glanzmann Thrombasthenia, Von Willebrand Disease, and FVII Deficiency. The firm aims to address unmet medical needs for patients with severe bleeding disorders, emphasizing innovative research, clinical trials, and patient support. Hemab’s mission is to improve outcomes and quality of life for individuals worldwide affected by these rare blood coagulation disorders.
image: https://cdn.prod.website-files.com/683e244b9c2c9828c10be2ed/6845ff8d80d87325799bb7af_Vvj_PFLrmBQ.jpg
layout: provider
modified: '2026-12-03'
name: Hemab
nav: Providers
network: true
overview: Hemab is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Bleeding Disorders, Therapeutics, Clinical Trials, Patient Advocacy, and Healthcare Providers.
random_paper: 29
score:
  band: minimal
  composite: 7.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 8.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.58
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hemab/hemab-2026-12-08T214336.png
security:
- kind: domain-security
  name: Hemab Domain Security
  slug: hemab-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hemab
tags:
- Bleeding Disorders
- Therapeutics
- Clinical Trials
- Patient Advocacy
- Healthcare Providers
- Research
website: https://www.hemab.com
---
