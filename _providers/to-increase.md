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
  href: https://artifacts.apis.io/to-increase/llms/to-increase-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/to-increase-llms.txt
- group: other
  href: https://artifacts.apis.io/to-increase/hosts/to-increase-hosts.yml
  title: ''
  type: Hosts
  url: hosts/to-increase-hosts.yml
- group: other
  href: https://artifacts.apis.io/to-increase/vendors/to-increase-vendors.yml
  title: ''
  type: Vendors
  url: vendors/to-increase-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://staedean.com/trust-center
- group: operate
  title: ''
  type: Support
  url: https://support.to-increase.com/ticsm
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://staedean.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://staedean.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://staedean.com/news
- group: company
  title: ''
  type: Blog
  url: https://staedean.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.staedean.com/docs/optional-setup-for-customer-policy
- group: docs
  title: ''
  type: Documentation
  url: https://docs.to-increase.com/
- group: auth
  href: https://artifacts.apis.io/to-increase/security/to-increase-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/to-increase-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://staedean.com/
- group: other
  href: https://artifacts.apis.io/to-increase/privacy/to-increase-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/to-increase-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/to-increase/compliance/to-increase-compliance.yml
  title: ''
  type: Attestations
  url: compliance/to-increase-compliance.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://to-increase.com/mcp
  - status: 401
    url: https://support.to-increase.com/api/mcp
  - status: 200
    url: https://to-increase.com/
  reason: no-developer-program
  state: none
created: '2026-10-21'
description: STAEDEAN provides Dynamics 365 ERP solutions tailored for equipment rental, manufacturing, and life sciences sectors. The company offers comprehensive software suites covering equipment rental management, life sciences compliance, manufacturing operations, data management, and extensive resources such as blogs, case studies, and webinars. Their platform includes pricing information, support plans, documentation, and a trust center, reflecting a robust enterprise resource planning ecosystem.
image: https://staedean.com/hubfs/General/Logos/Staedean-logo-320x80.png
layout: provider
modified: '2026-10-21'
name: STAEDEAN
nav: Providers
network: true
overview: 'STAEDEAN is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, ERP, Equipment Rental, Manufacturing, and Life Sciences.


  STAEDEAN''s developer surface includes support, pricing, engineering blog, getting-started guide, documentation, and 10 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 15.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 12.1
      score: 9.4
      weight: 0.15
    base: 15.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.41
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 9.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/to-increase/to-increase-2026-11-03T144824.png
security:
- kind: domain-security
  name: STAEDEAN Domain Security
  slug: to-increase-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: to-increase
tags:
- Company
- ERP
- Equipment Rental
- Manufacturing
- Life Sciences
website: https://staedean.com/
---
