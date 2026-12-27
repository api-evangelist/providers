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
  href: https://artifacts.apis.io/caribooks-com/plans/caribooks-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/caribooks-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/caribooks-com/llms/caribooks-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/caribooks-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/caribooks-com/well-known/caribooks-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/caribooks-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/caribooks-com/hosts/caribooks-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/caribooks-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/caribooks-com/vendors/caribooks-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/caribooks-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://caribooks.com/en/terms
- group: operate
  title: ''
  type: Support
  url: https://caribooks.com/en/help
- group: auth
  title: ''
  type: Security
  url: https://caribooks.com/en/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://caribooks.com/en/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://caribooks.com/en/pricing
- group: start
  title: ''
  type: Login
  url: https://caribooks.com/en/login
- group: docs
  title: ''
  type: Documentation
  url: https://caribooks.com/en/guides
- group: start
  title: ''
  type: GettingStarted
  url: https://caribooks.com/en/setup
- group: auth
  href: https://artifacts.apis.io/caribooks-com/security/caribooks-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/caribooks-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://caribooks.com/
- group: commercial
  href: https://artifacts.apis.io/caribooks-com/terms/caribooks-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/caribooks-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/caribooks-com/privacy/caribooks-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/caribooks-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/caribooks-com/eligibility/caribooks-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/caribooks-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/caribooks-com/ai-preferences/caribooks-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/caribooks-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/caribooks-com/data-license/caribooks-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/caribooks-com-data-license.yml
coverage:
  checked: '2026-11-03'
  detail: Documentation pages are rendered via JavaScript, preventing machine-readable spec discovery.
  evidence:
  - status: 200
    url: https://caribooks.com/en/guides
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-03'
description: Caribooks provides AI-powered conversational access to QuickBooks data, enabling users to ask accounting questions in natural language, generate invoices, and retrieve financial reports. The service integrates with Claude, ChatGPT, and Microsoft Copilot, and offers tiered pricing for companies of various sizes.
image: https://caribooks.com/og-en.jpg
layout: provider
modified: '2026-11-03'
name: Peich Technologies Inc.
nav: Providers
network: true
overview: 'Peich Technologies Inc. is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Accounting, Artificial Intelligence, Integration, QuickBooks, and Software-as-a-Service.


  Peich Technologies Inc.''s developer surface includes support, pricing, documentation, getting-started guide, and 16 more developer resources.'
plans:
- name: Peich Technologies Inc. Plans Pricing
  plan_count: 4
  slug: caribooks-com-plans-pricing
random_paper: 1
score:
  band: thin
  composite: 27.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 27.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.23
  coverage:
    artifact_dirs: 13
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 27.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Peich Technologies Inc. Domain Security
  slug: caribooks-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: caribooks-com
tags:
- Accounting
- Artificial Intelligence
- Integration
- QuickBooks
- Software-as-a-Service
website: https://caribooks.com/
---
