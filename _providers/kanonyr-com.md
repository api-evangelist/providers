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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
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
  score: 2.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Kanonyr Agentic Access
  operation_count: 2
  slug: kanonyr-com-agentic-access
  summary_line: 2 operations · 1 acting
api_count: 1
apis:
- description: Public API providing access to KANONYR data such as K-Score, audits, and agent checks.
  name: KANONYR Public API
  slug: public
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/kanonyr-com/agentic-access/kanonyr-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/kanonyr-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/kanonyr-com/plans/kanonyr-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kanonyr-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/kanonyr-com/rules/kanonyr-com-rules.yml
  title: ''
  type: Spectral
  url: rules/kanonyr-com-rules.yml
- group: design
  href: https://artifacts.apis.io/kanonyr-com/vocabulary/kanonyr-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/kanonyr-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/kanonyr-com/conformance/kanonyr-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kanonyr-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/kanonyr-com/llms/kanonyr-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kanonyr-com-llms.txt
- group: other
  href: https://artifacts.apis.io/kanonyr-com/hosts/kanonyr-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kanonyr-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/kanonyr-com/vendors/kanonyr-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kanonyr-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kanonyr.com/en/legal/terms/
- group: start
  title: ''
  type: SignUp
  url: https://kanonyr.com/signup?hl=en
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kanonyr.com/en/legal/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://kanonyr.com/en/pricing/
- group: company
  title: ''
  type: Newsroom
  url: https://kanonyr.com/en/news/
- group: auth
  href: https://artifacts.apis.io/kanonyr-com/security/kanonyr-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kanonyr-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kanonyr.com/
created: '2026-11-13'
description: Kanonyr provides AI‑driven visibility into how businesses appear in large language model answers. Founded by Anthony Joly in 2025 under Sagitech, the platform lets small‑business owners track and improve their presence across AI services like ChatGPT, Claude, Gemini, Mistral and Perplexity. Users can run free analyses, create AI Passports, and automate updates via WordPress, Shopify or SDK integrations. Pricing tiers (Starter, Pro, Agency) offer varying tracking capacities, and the service emphasizes transparent permissions and trust through detailed legal documentation.
image: https://kanonyr.com/og-default-en.png
layout: provider
modified: '2026-11-13'
name: Kanonyr
nav: Providers
network: true
overview: 'Kanonyr is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Business Visibility, Analytics, Software-as-a-Service, and Marketing.


  The Kanonyr catalog on APIs.io includes 1 Spectral governance ruleset.


  Kanonyr''s developer surface includes signup flow, pricing, and 13 more developer resources.'
plans:
- name: Kanonyr Plans Pricing
  plan_count: 3
  slug: kanonyr-com-plans-pricing
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 66
  extends:
  - spectral:oas
  name: Kanonyr API Rules
  rule_count: 25
  severity_counts:
    error: 23
    hint: 0
    info: 1
    warn: 1
  slug: kanonyr-com-rules
score:
  band: emerging
  composite: 22.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.44
      facet: regulatory
      mean: 15.1
      score: 12.2
      weight: 0.15
    base: 22.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.05
  coverage:
    artifact_dirs: 15
    catalog_earned: 54.8
    catalog_earned_first_party: 12.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.0
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kanonyr-com/kanonyr-com-2026-12-08T222422.png
security:
- kind: domain-security
  name: Kanonyr Domain Security
  slug: kanonyr-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: kanonyr-com
tags:
- Artificial Intelligence
- Business Visibility
- Analytics
- Software-as-a-Service
- Marketing
website: https://kanonyr.com/
---
