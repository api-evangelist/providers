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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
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
  score: 6.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Rise Science's sleep and energy tracking platform, as documented on the developer portal.
  name: Rise Science API
  slug: rise-science-api
artifact_total: 2
common:
- group: design
  href: https://artifacts.apis.io/rise-science/conformance/rise-science-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rise-science-conformance.yml
- group: agent
  href: https://artifacts.apis.io/rise-science/llms/rise-science-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rise-science-llms.txt
- group: agent
  href: https://artifacts.apis.io/rise-science/well-known/rise-science-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rise-science-well-known.yml
- group: other
  href: https://artifacts.apis.io/rise-science/hosts/rise-science-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/rise-science-hosts.yml
- group: other
  href: https://artifacts.apis.io/rise-science/vendors/rise-science-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/rise-science-vendors.yml
- group: company
  title: ''
  type: Blog
  url: https://www.risescience.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://dev.risescience.com/
- group: auth
  href: https://artifacts.apis.io/rise-science/security/rise-science-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rise-science-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.risescience.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.risescience.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.risescience.com/terms
- group: operate
  title: ''
  type: Support
  url: https://help.risescience.com/hc/en-us
coverage:
  checked: '2026-12-21'
  detail: Developer portal at dev.risescience.com renders documentation via JavaScript, preventing machine-readable spec extraction.
  evidence:
  - status: 200
    url: https://dev.risescience.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-20'
description: Rise Science provides an energy and sleep tracking subscription app that helps users improve sleep quality and daily energy levels. The platform offers personalized guidance, sleep hygiene tips, and expert‑curated content to unlock better rest and productivity. It integrates with mobile devices and offers a subscription model for ongoing support and insights.
image: https://www.risescience.com/assets/6022f852b670541ae6668881_Home-2.png
layout: provider
modified: '2026-12-20'
name: Rise Science
nav: Providers
network: true
overview: 'Rise Science is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Sleep, Energy, Health Tech, and Mobile App.


  Rise Science''s developer surface includes engineering blog, documentation, support, and 9 more developer resources.'
random_paper: 10
score:
  band: emerging
  composite: 15.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.39
      facet: regulatory
      mean: 13.2
      score: 15.8
      weight: 0.15
    base: 15.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.66
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 15.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Rise Science Domain Security
  slug: rise-science-domain-security
  summary_line: TLSv1.3 · DMARC
slug: rise-science
tags:
- Company
- Sleep
- Energy
- Health Tech
- Mobile App
website: https://www.risescience.com/
---
