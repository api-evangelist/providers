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
  href: https://artifacts.apis.io/the-trade-lab/hosts/the-trade-lab-hosts.yml
  title: ''
  type: Hosts
  url: hosts/the-trade-lab-hosts.yml
- group: other
  href: https://artifacts.apis.io/the-trade-lab/vendors/the-trade-lab-vendors.yml
  title: ''
  type: Vendors
  url: vendors/the-trade-lab-vendors.yml
- group: auth
  href: https://artifacts.apis.io/the-trade-lab/security/the-trade-lab-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/the-trade-lab-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://thetradelab.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://thetradelab.ai
- group: company
  title: ''
  type: Blog
  url: https://thetradelab.ai/blog
- group: start
  title: ''
  type: SignUp
  url: https://thetradelab.ai/register
- group: commercial
  title: ''
  type: TermsOfService
  url: https://thetradelab.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://thetradelab.ai/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/the-trade-lab/terms/the-trade-lab-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/the-trade-lab-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/the-trade-lab/privacy/the-trade-lab-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/the-trade-lab-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/the-trade-lab/eligibility/the-trade-lab-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/the-trade-lab-eligibility.yml
created: '2026-10-21'
description: The Trade Lab provides an AI‑assisted platform for international trade compliance, offering tools such as HTS lookup, duty calculation, tariff‑engineering analysis, customs document generation, and trade intelligence. Users can classify products, estimate landed costs across multiple markets, and access AI‑driven customs research, all within a unified workspace designed for importers, exporters, and compliance teams.
image: https://thetradelab.ai/api/og?title=The%20Trade%20Lab&subtitle=Current%20HTS%20data%2C%20duty%20calculations%2C%20landed%20cost%2C%20and%20trade%20compliance%20workflows.&category=default&badge=Trade%20Compliance
layout: provider
modified: '2026-10-21'
name: The Trade Lab
nav: Providers
network: true
overview: 'The Trade Lab is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Trade Compliance, International Trade, and Software-as-a-Service.


  The Trade Lab''s developer surface includes engineering blog, signup flow, and 10 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 13.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 15.1
      score: 7.9
      weight: 0.15
    base: 14.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.72
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/the-trade-lab/the-trade-lab-2026-11-03T144551.png
security:
- kind: domain-security
  name: The Trade Lab Domain Security
  slug: the-trade-lab-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: the-trade-lab
tags:
- Company
- Artificial Intelligence
- Trade Compliance
- International Trade
- Software-as-a-Service
website: https://thetradelab.ai
---
