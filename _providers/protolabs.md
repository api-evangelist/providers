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
    delegated_identity: served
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
  score: 10.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: design
  href: https://artifacts.apis.io/protolabs/conformance/protolabs-conformance.yml
  title: ''
  type: Conformance
  url: conformance/protolabs-conformance.yml
- group: agent
  href: https://artifacts.apis.io/protolabs/well-known/protolabs-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/protolabs-well-known.yml
- group: other
  href: https://artifacts.apis.io/protolabs/hosts/protolabs-hosts.yml
  title: ''
  type: Hosts
  url: hosts/protolabs-hosts.yml
- group: other
  href: https://artifacts.apis.io/protolabs/vendors/protolabs-vendors.yml
  title: ''
  type: Vendors
  url: vendors/protolabs-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.protolabs.com/legal-notices/
- group: operate
  title: ''
  type: Support
  url: https://www.protolabs.com/help-center/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.protolabs.com/help-center/pricing-and-payment-options/
- group: company
  title: ''
  type: Newsroom
  url: https://www.protolabs.com/about-us/press/
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.protolabs.com/resources/release-notes/
- group: company
  title: ''
  type: Blog
  url: https://www.protolabs.com/resources/blog/
- group: auth
  href: https://artifacts.apis.io/protolabs/security/protolabs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/protolabs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.protolabs.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.protolabs.com/resources
- group: commercial
  href: https://artifacts.apis.io/protolabs/terms/protolabs-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/protolabs-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/protolabs/eligibility/protolabs-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/protolabs-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/protolabs/ai-preferences/protolabs-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/protolabs-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/protolabs/data-license/protolabs-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/protolabs-data-license.yml
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://www.protolabs.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-12'
description: Protolabs provides rapid prototyping and on‑demand production services, offering digital manufacturing across injection molding, CNC machining, 3D printing, and sheet‑metal fabrication. Customers can upload CAD files, receive instant quotes, and order low‑volume production parts with fast lead times. The company serves engineers, product developers, and manufacturers worldwide, emphasizing quick turnaround, material variety, and automated manufacturing workflows.
image: https://www.protolabs.com/media/0dopqiik/home-meta.jpg
layout: provider
modified: '2026-10-12'
name: Protolabs
nav: Providers
network: true
overview: 'Protolabs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Manufacturing, Rapid Prototyping, Digital Manufacturing, and Engineering.


  Protolabs'' developer surface includes support, pricing, changelog, engineering blog, documentation, and 12 more developer resources.'
random_paper: 22
score:
  band: emerging
  composite: 18.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.31
      facet: regulatory
      mean: 15.1
      score: 17.2
      weight: 0.15
    base: 17.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.16
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 50.0
    operational_transparency: 14.3
  previous_composite: 18.2
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/protolabs/protolabs-2026-11-03T141647.png
security:
- kind: domain-security
  name: Protolabs Domain Security
  slug: protolabs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: protolabs
tags:
- Company
- Manufacturing
- Rapid Prototyping
- Digital Manufacturing
- Engineering
website: https://www.protolabs.com
---
