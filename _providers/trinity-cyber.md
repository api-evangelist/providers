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
- description: Trinity Cyber provides AI‑accelerated threat defense, cloud firewall, zero‑trust network access and managed platform services.
  name: Trinity Cyber API
  slug: trinity-cyber-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/trinity-cyber/plans/trinity-cyber-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/trinity-cyber-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/trinity-cyber/hosts/trinity-cyber-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/trinity-cyber-hosts.yml
- group: other
  href: https://artifacts.apis.io/trinity-cyber/vendors/trinity-cyber-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/trinity-cyber-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.trinitycyber.com/terms-and-conditions
- group: operate
  title: ''
  type: Support
  url: https://support.trinitycyber.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.trinitycyber.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.trinitycyber.com/company/news
- group: other
  title: ''
  type: Leadership
  url: https://www.trinitycyber.com/company/leadership
- group: auth
  href: https://artifacts.apis.io/trinity-cyber/security/trinity-cyber-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trinity-cyber-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.trinitycyber.com/
- group: company
  title: ''
  type: Blog
  url: https://www.trinitycyber.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.trinitycyber.com/privacy-policy
- group: other
  title: ''
  type: Image
  url: https://www.trinitycyber.com/hubfs/Trinity-Logo-Main.png
coverage:
  checked: '2026-12-23'
  detail: Pricing page provides subscription info but no machine‑readable API specification.
  evidence:
  - status: 200
    url: https://www.trinitycyber.com/pricing
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-23'
description: Trinity Cyber is a global cybersecurity platform offering Full Content Inspection (FCI) to stop threats before they reach networks. It provides AI‑accelerated threat defense, cloud firewall, zero‑trust network access, and managed platform services, protecting millions of users and billions of assets worldwide.
image: https://www.trinitycyber.com/hubfs/Featured%20Image.jpg
layout: provider
modified: '2026-12-23'
name: Trinity Cyber
nav: Providers
network: true
overview: 'Trinity Cyber is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Network Security, Full Content Inspection, AI Threat Defense, Cloud Firewall, and Zero Trust Network Access.


  Trinity Cyber''s developer surface includes support, pricing, engineering blog, and 10 more developer resources.'
plans:
- name: Trinity Cyber Plans Pricing
  plan_count: 5
  slug: trinity-cyber-plans-pricing
random_paper: 5
score:
  band: emerging
  composite: 15.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 15.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.33
  coverage:
    artifact_dirs: 8
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 60.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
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
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Trinity Cyber Domain Security
  slug: trinity-cyber-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: trinity-cyber
tags:
- Network Security
- Full Content Inspection
- AI Threat Defense
- Cloud Firewall
- Zero Trust Network Access
- Managed Security Service
website: https://www.trinitycyber.com/
---
