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
api_count: 1
apis:
- description: Kleinschmidt offers API integration solutions for logistics and retail industries as described on their API Integration page.
  name: Kleinschmidt API
  slug: kleinschmidt-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/kleinschmidt/llms/kleinschmidt-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kleinschmidt-llms.txt
- group: other
  href: https://artifacts.apis.io/kleinschmidt/vendors/kleinschmidt-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kleinschmidt-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.kleinschmidtinc.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.kleinschmidtinc.com/privacypolicy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.kleinschmidtinc.com/news/
- group: auth
  href: https://artifacts.apis.io/kleinschmidt/security/kleinschmidt-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kleinschmidt-domain-security.yml
- group: other
  href: https://artifacts.apis.io/kleinschmidt/hosts/kleinschmidt-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kleinschmidt-hosts.yml
- group: company
  title: ''
  type: Website
  url: https://www.kleinschmidtinc.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.kleinschmidtinc.com/documentation/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.kleinschmidtinc.com/documentation/
- group: company
  title: ''
  type: Blog
  url: https://www.kleinschmidtinc.com/blog/
coverage:
  checked: '2026-11-17'
  detail: API documentation page is rendered with JavaScript and provides no machine‑readable spec.
  evidence:
  - status: 200
    url: https://www.kleinschmidtinc.com/solutions/api-integration/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-15'
description: 'Kleinschmidt provides managed EDI and API data integration for trucking, logistics, rail and ocean shipping: X12 EDI integration, API integration with trading partners, document conversion, customs and trade compliance (ACE, ACI, eManifest), Freight Launch for small carriers, and Capacity IQ freight-capacity intelligence. Source: https://www.kleinschmidtinc.com/ (2026-11-16).'
image: https://www.kleinschmidtinc.com/wp-content/uploads/2023/01/img-1447084057-1024x1024-1.webp
layout: provider
modified: '2026-11-15'
name: Kleinschmidt
nav: Providers
network: true
overview: 'Kleinschmidt is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Automation, Industrial, Control Systems, and Manufacturing.


  Kleinschmidt''s developer surface includes documentation, engineering blog, and 9 more developer resources.'
random_paper: 39
score:
  band: emerging
  composite: 13.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 14.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.2
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kleinschmidt/kleinschmidt-2026-12-08T223009.png
security:
- kind: domain-security
  name: Kleinschmidt Domain Security
  slug: kleinschmidt-domain-security
  summary_line: TLSv1.3 · DMARC
slug: kleinschmidt
tags:
- Company
- Automation
- Industrial
- Control Systems
- Manufacturing
website: https://www.kleinschmidtinc.com/
---
