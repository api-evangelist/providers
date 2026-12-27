---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
  href: https://artifacts.apis.io/corgi-labs/plans/corgi-labs-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/corgi-labs-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/corgi-labs/llms/corgi-labs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/corgi-labs-llms.txt
- group: auth
  href: https://artifacts.apis.io/corgi-labs/well-known/corgi-labs-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/corgi-labs-docs-security.txt
- group: agent
  href: https://artifacts.apis.io/corgi-labs/well-known/corgi-labs-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/corgi-labs-well-known.yml
- group: other
  href: https://artifacts.apis.io/corgi-labs/hosts/corgi-labs-hosts.yml
  title: ''
  type: Hosts
  url: hosts/corgi-labs-hosts.yml
- group: other
  href: https://artifacts.apis.io/corgi-labs/vendors/corgi-labs-vendors.yml
  title: ''
  type: Vendors
  url: vendors/corgi-labs-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.corgilabs.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.corgilabs.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.corgilabs.ai/pricing
- group: start
  title: ''
  type: Login
  url: https://app.corgilabs.ai/auth/login
- group: docs
  title: ''
  type: Documentation
  url: https://docs.corgilabs.ai/
- group: auth
  href: https://artifacts.apis.io/corgi-labs/security/corgi-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/corgi-labs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.corgilabs.ai
coverage:
  checked: '2026-12-15'
  detail: Provider docs are public but no machine-readable OpenAPI/AsyncAPI/GraphQL spec was found despite probing known locations.
  evidence:
  - status: 530
    url: https://api.corgilabs.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-14'
description: Corgi Labs uses AI-powered payment intelligence and optimization for businesses selling to consumers. The platform helps merchants boost payment acceptance, reduce fraud, and increase revenue by applying custom machine‑learning models built from their own sales history. Founded in 2022 and backed by Y Combinator, Corgi Labs serves mid‑size and enterprise ecommerce and SaaS companies worldwide, offering false‑decline prevention, chargeback reduction, and real‑time fraud detection.
image: https://tcogpkjbcipaopdsvkgf.supabase.co/storage/v1/object/public/blog-images/1771093153774-corgi-Labs-OG.webp
layout: provider
modified: '2026-12-14'
name: Corgi Labs
nav: Providers
network: true
overview: 'Corgi Labs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Payments, Fraud Prevention, Revenue Recovery, E-Commerce, and Software-as-a-Service.


  Corgi Labs'' developer surface includes pricing, documentation, and 11 more developer resources.'
plans:
- name: Corgi Labs Plans Pricing
  plan_count: 4
  slug: corgi-labs-plans-pricing
random_paper: 35
score:
  band: emerging
  composite: 21.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 19.5
      score: 15.7
      weight: 0.15
    base: 22.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.48
  coverage:
    artifact_dirs: 8
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 66.1
    operational_transparency: 9.5
  previous_composite: 21.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 15.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Corgi Labs Domain Security
  slug: corgi-labs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: corgi-labs
tags:
- Payments
- Fraud Prevention
- Revenue Recovery
- E-Commerce
- Software-as-a-Service
- Financial Institutions
- Payment Optimization
- Analytics
website: https://www.corgilabs.ai
---
