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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/illumora-io/plans/illumora-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/illumora-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/illumora-io/llms/illumora-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/illumora-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/illumora-io/well-known/illumora-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/illumora-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/illumora-io/hosts/illumora-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/illumora-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/illumora-io/vendors/illumora-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/illumora-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/illumora-io/security/illumora-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/illumora-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://illumora.io/
- group: start
  title: ''
  type: Login
  url: https://illumora.io/auth/login
- group: commercial
  title: ''
  type: Pricing
  url: https://illumora.io/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://illumora.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://illumora.io/terms
coverage:
  checked: '2026-11-12'
  detail: Main website renders with JavaScript, preventing machine-readable spec discovery.
  evidence:
  - status: 200
    url: https://illumora.io/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-12'
description: Illumora provides AI literacy content and a Prompt Studio for generating structured prompts, along with a Vault for storing prompts securely. The platform offers research‑backed prompts, model comparisons, and educational resources to help users understand and effectively use AI models. It aims to close the AI literacy gap by delivering a gallery‑style interface, curated techniques, and a living education layer around models and prompts, all without hype.
image: https://illumora.io/opengraph-image?5e994cce5da93f67
layout: provider
modified: '2026-11-12'
name: Illumora
nav: Providers
network: true
overview: 'Illumora is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Education, Prompt Engineering, Literacy, and Platform.


  Illumora''s developer surface includes pricing and 10 more developer resources.'
plans:
- name: Illumora Plans Pricing
  plan_count: 4
  slug: illumora-io-plans-pricing
random_paper: 10
score:
  band: emerging
  composite: 17.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 18.4
      score: 15.2
      weight: 0.15
    base: 17.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.4
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/illumora-io/illumora-io-2026-12-08T220023.png
security:
- kind: domain-security
  name: Illumora Domain Security
  slug: illumora-io-domain-security
  summary_line: TLSv1.3 · HSTS
slug: illumora-io
tags:
- Artificial Intelligence
- Education
- Prompt Engineering
- Literacy
- Platform
website: https://illumora.io/
---
