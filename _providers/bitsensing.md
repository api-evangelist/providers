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
  href: https://artifacts.apis.io/bitsensing/hosts/bitsensing-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bitsensing-hosts.yml
- group: other
  href: https://artifacts.apis.io/bitsensing/vendors/bitsensing-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bitsensing-vendors.yml
- group: build
  href: https://artifacts.apis.io/bitsensing/packages/bitsensing-packages.yml
  title: ''
  type: SDKs
  url: packages/bitsensing-packages.yml
- group: build
  href: https://artifacts.apis.io/bitsensing/packages/bitsensing-packages.yml
  title: ''
  type: Packages
  url: packages/bitsensing-packages.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.bitsensing.com/newsroom
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bitsensing
- group: auth
  href: https://artifacts.apis.io/bitsensing/security/bitsensing-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bitsensing-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.bitsensing.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.bitsensing.com/technology
- group: company
  title: ''
  type: Blog
  url: https://www.bitsensing.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bitsensing.com/legal/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://www.bitsensing.com/contact-us
- group: other
  href: https://artifacts.apis.io/bitsensing/privacy/bitsensing-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bitsensing-privacy-policy.yml
coverage:
  checked: '2026-09-28'
  detail: No OpenAPI or other machine‑readable contract was found at the API host; attempts to fetch https://api.bitsensing.com/openapi.json returned no response.
  evidence:
  - status: 0
    url: https://api.bitsensing.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-09-28'
description: Bitsensing develops radar technology platforms for automotive, smart cities, healthcare and industrial AI. Their radar solutions enable autonomous vehicles, smart infrastructure, and advanced sensing applications, delivering high‑resolution, reliable detection for safety and efficiency. The company offers end‑to‑end radar innovation from concept through mass production, aiming to bring radar everywhere for a smarter, safer world.
image: https://cdn.prod.website-files.com/66d99fc8eaaf745a42126b2e/67320207881386c295d9cf40_OG%20image.webp
layout: provider
modified: '2026-09-28'
name: Bitsensing
nav: Providers
network: true
overview: 'Bitsensing is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Radar, Automotive, Smart Cities, and Healthcare.


  Bitsensing''s developer surface includes documentation, engineering blog, support, and 10 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 11.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.14
      facet: regulatory
      mean: 12.1
      score: 4.5
      weight: 0.15
    base: 12.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.7
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 50.0
    operational_transparency: 4.8
  previous_composite: 11.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 4.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bitsensing/bitsensing-2026-10-11T102420.png
security:
- kind: domain-security
  name: Bitsensing Domain Security
  slug: bitsensing-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bitsensing
tags:
- Company
- Radar
- Automotive
- Smart Cities
- Healthcare
- Artificial Intelligence
website: https://www.bitsensing.com
---
