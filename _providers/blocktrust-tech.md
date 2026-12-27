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
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/blocktrust-tech/plans/blocktrust-tech-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/blocktrust-tech-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/blocktrust-tech/hosts/blocktrust-tech-hosts.yml
  title: ''
  type: Hosts
  url: hosts/blocktrust-tech-hosts.yml
- group: other
  href: https://artifacts.apis.io/blocktrust-tech/vendors/blocktrust-tech-vendors.yml
  title: ''
  type: Vendors
  url: vendors/blocktrust-tech-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://blocktrust.tech/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://blocktrust.tech/pricing
- group: start
  title: ''
  type: Login
  url: https://blocktrust.tech/auth/signin
- group: auth
  href: https://artifacts.apis.io/blocktrust-tech/security/blocktrust-tech-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/blocktrust-tech-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://blocktrust.tech/
- group: other
  href: https://artifacts.apis.io/blocktrust-tech/privacy/blocktrust-tech-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/blocktrust-tech-privacy-policy.yml
coverage:
  checked: '2026-11-02'
  detail: Provider's website serves HTML pages rendered by JavaScript, with no machine‑readable OpenAPI, AsyncAPI, GraphQL or other contract discovered.
  evidence:
  - status: 200
    url: https://blocktrust.tech/pricing
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-02'
description: BLOCKTRUST provides a French digital identity certification solution that protects against identity theft and phishing. Leveraging blockchain on Polygon, it offers monthly subscription plans, customizable verification tools, and compliance with European data protection standards. The platform enables businesses and individuals to securely verify identities, reduce fraud, and integrate trusted digital credentials into their services.
image: https://blocktrust.tech/opengraph-image.png?3d8b2a1fdcf8777b
layout: provider
modified: '2026-11-02'
name: BLOCKTRUST
nav: Providers
network: true
overview: 'BLOCKTRUST is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Blockchain, B2B, Freelance, E-Commerce, and Trust Monitoring.


  BLOCKTRUST''s developer surface includes pricing and 8 more developer resources.'
plans:
- name: BLOCKTRUST Plans Pricing
  plan_count: 4
  slug: blocktrust-tech-plans-pricing
random_paper: 6
score:
  band: emerging
  composite: 15.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 16.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.09
  coverage:
    artifact_dirs: 8
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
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
  previous_composite: 15.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: BLOCKTRUST Domain Security
  slug: blocktrust-tech-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: blocktrust-tech
tags:
- Blockchain
- B2B
- Freelance
- E-Commerce
- Trust Monitoring
website: https://blocktrust.tech/
---
