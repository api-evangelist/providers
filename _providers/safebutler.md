---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/safebutler/plans/safebutler-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/safebutler-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/safebutler/hosts/safebutler-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/safebutler-hosts.yml
- group: auth
  href: https://artifacts.apis.io/safebutler/security/safebutler-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/safebutler-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.safebutler.com
- group: company
  title: ''
  type: Blog
  url: https://www.safebutler.com/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.safebutler.com/policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.safebutler.com/terms
- group: operate
  title: ''
  type: Support
  url: https://www.safebutler.com/faq
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/safebutler
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://www.safebutler.com/policy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.safebutler.com/policy
coverage:
  checked: '2026-12-23'
  detail: SafeButler is a consumer insurance price-comparison website; its own site links no developer, docs or partner pages (/developers and /llms.txt return 404), and api.safebutler.com only mirrors the marketing homepage.
  evidence:
  - status: 200
    url: https://www.safebutler.com
  - status: 404
    url: https://www.safebutler.com/developers
  - status: 404
    url: https://www.safebutler.com/llms.txt
  - status: 200
    url: https://api.safebutler.com/
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: SafeButler is a free insurance price‑comparison service that searches hundreds of carriers to provide instant quotes for renters, homeowners, auto, pet, life, and travel insurance, including bundles. It presents the carrier’s own price without fees, commissions, or mark‑ups and helps consumers save time and money while selecting coverage. The service is aimed at individuals looking to compare and purchase insurance policies directly through the platform.
image: https://static.safebutler.com/static/favicons/apple-touch-icon.png
layout: provider
modified: '2026-12-23'
name: SafeButler
nav: Providers
network: true
overview: 'SafeButler is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Insurance Comparison, Renters Insurance, Home Insurance, Auto Insurance, and Pet Insurance.


  SafeButler''s developer surface includes engineering blog, support, and 9 more developer resources.'
plans:
- name: SafeButler Plans Pricing
  plan_count: 1
  slug: safebutler-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 0
  name: SafeButler Rate Limits
  slug: safebutler-rate-limits
score:
  band: emerging
  composite: 13.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.2
      facet: regulatory
      mean: 16.6
      score: 15.3
      weight: 0.15
    base: 13.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.45
  coverage:
    artifact_dirs: 8
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 4.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 15.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SafeButler Domain Security
  slug: safebutler-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: safebutler
tags:
- Insurance Comparison
- Renters Insurance
- Home Insurance
- Auto Insurance
- Pet Insurance
- Life Insurance
- Travel Insurance
website: https://www.safebutler.com
---
