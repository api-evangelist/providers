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
  href: https://artifacts.apis.io/getjones/vendors/getjones-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getjones-vendors.yml
- group: agent
  href: https://artifacts.apis.io/getjones/llms/getjones-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getjones-llms.txt
- group: other
  href: https://artifacts.apis.io/getjones/hosts/getjones-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getjones-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getjones.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getjones.com/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://getjones.com/pricing/
- group: docs
  title: ''
  type: Documentation
  url: https://dev.getjones.com/
- group: auth
  href: https://artifacts.apis.io/getjones/security/getjones-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getjones-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getjones.com
coverage:
  checked: '2026-12-02'
  detail: OpenAPI endpoint returned HTML shell requiring JavaScript, no machine-readable spec found.
  evidence:
  - status: 200
    url: https://dev.getjones.com/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-02'
description: Getjones provides insurance compliance solutions for the built world, serving property managers, general contractors, homebuilders, owners, and asset managers. Their platform streamlines COI management, offers policy review, and integrates with major construction software like Procore, MRI, and Yardi. Trusted by over 300 industry leaders, Getjones aims to make insurance compliance effortless and reliable across real estate and construction sectors.
image: https://getjones.com/wp-content/uploads/uploads-3-0/24-sparkle.svg
layout: provider
modified: '2026-12-02'
name: Getjones
nav: Providers
network: true
overview: 'Getjones is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Insurance, Compliance, Real Estate, and Construction.


  Getjones'' developer surface includes pricing, documentation, and 7 more developer resources.'
random_paper: 23
score:
  band: minimal
  composite: 2.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.04
      facet: regulatory
      mean: 16.6
      score: 3.0
      weight: 0.15
    base: 4.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.6
  coverage:
    artifact_dirs: 9
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 46.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 2.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 3.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/getjones/getjones-2026-12-08T212108.png
security:
- kind: domain-security
  name: Getjones Domain Security
  slug: getjones-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: getjones
tags:
- Insurance
- Compliance
- Real Estate
- Construction
website: https://getjones.com
---
