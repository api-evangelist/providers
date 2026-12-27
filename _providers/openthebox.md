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
- group: agent
  href: https://artifacts.apis.io/openthebox/llms/openthebox-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/openthebox-llms.txt
- group: other
  href: https://artifacts.apis.io/openthebox/hosts/openthebox-hosts.yml
  title: ''
  type: Hosts
  url: hosts/openthebox-hosts.yml
- group: other
  href: https://artifacts.apis.io/openthebox/vendors/openthebox-vendors.yml
  title: ''
  type: Vendors
  url: vendors/openthebox-vendors.yml
- group: auth
  href: https://artifacts.apis.io/openthebox/security/openthebox-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openthebox-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://openthebox.com/
- group: company
  title: ''
  type: Blog
  url: https://openthebox.com/en/resources/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://openthebox.com/en/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://openthebox.com/en/terms-and-conditions/09-2026
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://openthebox.com/en/privacy-statement/09-2026
- group: operate
  title: ''
  type: Contact
  url: https://openthebox.com/en/contact
- group: commercial
  href: https://artifacts.apis.io/openthebox/terms/openthebox-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/openthebox-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/openthebox/privacy/openthebox-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/openthebox-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/openthebox/eligibility/openthebox-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/openthebox-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/openthebox/ai-preferences/openthebox-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/openthebox-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/openthebox/data-license/openthebox-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/openthebox-data-license.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://openthebox.com/
  reason: no-developer-program
  state: none
created: '2026-10-21'
description: Openthebox provides AI‑powered Belgian company intelligence, offering ownership and deal sourcing data for financial services professionals. Its platform delivers real‑time insights into private markets, banking, private equity and M&A, helping advisors strengthen client relationships and accelerate growth through data‑driven analysis.
layout: provider
modified: '2026-10-21'
name: openthebox
nav: Providers
network: true
overview: 'openthebox is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Finance, Data, and Intelligence.


  openthebox''s developer surface includes engineering blog, pricing, and 13 more developer resources.'
random_paper: 4
score:
  band: emerging
  composite: 13.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 13.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.95
  coverage:
    artifact_dirs: 16
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 51.8
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/openthebox/openthebox-2026-11-03T140656.png
security:
- kind: domain-security
  name: openthebox Domain Security
  slug: openthebox-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: openthebox
tags:
- Company
- Artificial Intelligence
- Finance
- Data
- Intelligence
website: https://openthebox.com/
---
