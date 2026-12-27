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
  href: https://artifacts.apis.io/cleoai/hosts/cleoai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cleoai-hosts.yml
- group: other
  href: https://artifacts.apis.io/cleoai/vendors/cleoai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cleoai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/cleoai/security/cleoai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cleoai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://equityzen.com/company/cleoai
- group: docs
  title: ''
  type: Documentation
  url: https://cleoai.io
- group: start
  title: ''
  type: GettingStarted
  url: https://cleoai.io/getting-started
- group: commercial
  title: ''
  type: Pricing
  url: https://cleoai.io/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cleoai.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cleoai.io/privacy
- group: commercial
  href: https://artifacts.apis.io/cleoai/terms/cleoai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cleoai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cleoai/privacy/cleoai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cleoai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cleoai/eligibility/cleoai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cleoai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cleoai/ai-preferences/cleoai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cleoai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cleoai/data-license/cleoai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cleoai-data-license.yml
coverage:
  checked: '2026-10-09'
  detail: The API reference page returns HTML shells for /openapi.json and /openapi.yaml, providing no machine‑readable spec.
  evidence:
  - status: 200
    url: https://cleoai.io/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-08'
description: 'Cleoai provides AI-powered customer support agents that automate ticket handling, email responses, and even code bug fixes. Their platform offers two main agents: a Support Agent for handling customer inquiries and an AI Engineer that can understand and patch software code. Built for SaaS companies, support teams, and agencies, CleoAI integrates with email inboxes, knowledge bases, and GitHub repositories to streamline support workflows, reduce response times, and improve customer satisfaction.'
layout: provider
modified: '2026-10-08'
name: Cleoai
nav: Providers
network: true
overview: 'Cleoai is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Customer Service, Software-as-a-Service, and Automation.


  Cleoai''s developer surface includes documentation, getting-started guide, pricing, and 11 more developer resources.'
random_paper: 21
score:
  band: minimal
  composite: 5.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.95
      facet: regulatory
      mean: 15.1
      score: 2.1
      weight: 0.15
    base: 7.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.49
  coverage:
    artifact_dirs: 13
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: venue_as_website
  previous_composite: 5.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cleoai/cleoai-2026-11-03T124356.png
security:
- kind: domain-security
  name: Cleoai Domain Security
  slug: cleoai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: cleoai
tags:
- Company
- Artificial Intelligence
- Customer Service
- Software-as-a-Service
- Automation
website: https://equityzen.com/company/cleoai
---
