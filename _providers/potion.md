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
    markdown_negotiation: true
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
  score: 3.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/potion/plans/potion-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/potion-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/potion/conformance/potion-conformance.yml
  title: ''
  type: Conformance
  url: conformance/potion-conformance.yml
- group: other
  href: https://artifacts.apis.io/potion/hosts/potion-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/potion-hosts.yml
- group: build
  href: https://artifacts.apis.io/potion/integrations/potion-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/potion-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/potion/security/potion-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/potion-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.potion.ai
- group: start
  title: ''
  type: Login
  url: https://vft.potion.ai
- group: start
  title: ''
  type: SignUp
  url: https://vft.potion.ai/signup
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.potion.ai/privacy-policy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.potion.ai/privacy-policy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://www.potion.ai/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.potion.ai/terms-and-conditions
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/potionai
coverage:
  checked: '2026-12-23'
  detail: Potion AI lists "API access" (and its Ingredient Vault page mentions a "Potion API") only as a feature of the Premium Plan behind a "Contact us" mailto, with no public API reference, docs host or contract on www.potion.ai.
  evidence:
  - status: 200
    url: https://www.potion.ai/
  - status: 200
    url: https://www.potion.ai/ingredient-vault
  - status: 404
    url: https://www.potion.ai/docs
  reason: sales-gate
  state: gated
created: '2026-12-23'
description: Potion AI offers an AI‑powered platform for the beauty industry that provides ingredient management, formulation, and compliance tools. It enables cosmetic formulators and brands to search a database of over 80,000 raw materials, reverse‑engineer products, and generate starter formulas using generative AI. The service includes a free discovery platform and paid private‑cloud offerings for enterprise security and advanced features.
image: https://framerusercontent.com/images/indzcToEq94k36Zj8IAbvuMLM.png
layout: provider
modified: '2026-12-23'
name: Potion AI
nav: Providers
network: true
overview: 'Potion AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Beauty, Ingredient Management, Formulation, Compliance, and AI Platform.


  Potion AI''s developer surface includes signup flow and 12 more developer resources.'
plans:
- name: Potion AI Plans Pricing
  plan_count: 2
  slug: potion-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 0
  name: Potion AI Rate Limits
  slug: potion-rate-limits
score:
  band: emerging
  composite: 17.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.32
      facet: regulatory
      mean: 15.1
      score: 23.9
      weight: 0.15
    base: 15.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.26
  coverage:
    artifact_dirs: 9
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 44.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Potion AI Domain Security
  slug: potion-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: potion
tags:
- Beauty
- Ingredient Management
- Formulation
- Compliance
- AI Platform
website: https://www.potion.ai
---
