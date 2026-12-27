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
- description: Source Defense provides client‑side security and data protection platform APIs, but no machine‑readable contract was found on their site.
  name: Source Defense API
  slug: source-defense-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/source-defense/plans/source-defense-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/source-defense-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/source-defense/llms/source-defense-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/source-defense-llms.txt
- group: other
  href: https://artifacts.apis.io/source-defense/hosts/source-defense-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/source-defense-hosts.yml
- group: other
  href: https://artifacts.apis.io/source-defense/vendors/source-defense-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/source-defense-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sourcedefense.com/terms-of-use/
- group: start
  title: ''
  type: SignUp
  url: https://sourcedefense.com/resources/register-source-defense-prevalent-cyber-academy/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sourcedefense.com/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://pricing.sourcedefense.com/
- group: company
  title: ''
  type: Newsroom
  url: https://sourcedefense.com/company/press/
- group: other
  title: ''
  type: Leadership
  url: https://sourcedefense.com/company/leadership/
- group: company
  title: ''
  type: Blog
  url: https://sourcedefense.com/resources/blog/
- group: auth
  href: https://artifacts.apis.io/source-defense/security/source-defense-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/source-defense-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sourcedefense.com/
coverage:
  checked: '2026-12-22'
  detail: No OpenAPI or other machine‑readable contract was found on sourcedefense.com or its pricing subdomain despite probing common spec URLs.
  evidence:
  - status: error
    url: https://sourcedefense.com/openapi.json
  - status: error
    url: https://pricing.sourcedefense.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-22'
description: Source Defense provides client‑side security and data protection software that helps merchants, acquirers, payment service providers, and e‑commerce platforms prevent digital skimming, Magecart and other script‑based attacks while supporting PCI DSS 4.0.1 compliance. The platform offers proactive protection, real‑time threat visibility, and portfolio‑wide solutions for regulated industries.
image: https://sourcedefense.com/wp-content/uploads/2026/08/Source-Defense-OpenGraph-Image.jpg
layout: provider
modified: '2026-12-22'
name: Source Defense
nav: Providers
network: true
overview: 'Source Defense is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Client-Side Security, Data Protection, PCI DSS Compliance, Digital Skimming Prevention, and Merchant Acquirers.


  Source Defense''s developer surface includes signup flow, pricing, engineering blog, and 10 more developer resources.'
plans:
- name: Source Defense Plans Pricing
  plan_count: 3
  slug: source-defense-plans-pricing
random_paper: 32
score:
  band: emerging
  composite: 18.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.6
      facet: regulatory
      mean: 19.5
      score: 8.8
      weight: 0.15
    base: 19.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.99
  coverage:
    artifact_dirs: 9
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 67.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 8.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Source Defense Domain Security
  slug: source-defense-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: source-defense
tags:
- Client-Side Security
- Data Protection
- PCI DSS Compliance
- Digital Skimming Prevention
- Merchant Acquirers
- Payment Service Providers
- E‑commerce Platforms
website: https://sourcedefense.com/
---
