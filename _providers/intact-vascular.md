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
- group: auth
  href: https://artifacts.apis.io/intact-vascular/well-known/intact-vascular-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/intact-vascular-www-security.txt
- group: agent
  href: https://artifacts.apis.io/intact-vascular/well-known/intact-vascular-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/intact-vascular-well-known.yml
- group: other
  href: https://artifacts.apis.io/intact-vascular/vendors/intact-vascular-vendors.yml
  title: ''
  type: Vendors
  url: vendors/intact-vascular-vendors.yml
- group: other
  href: https://artifacts.apis.io/intact-vascular/hosts/intact-vascular-hosts.yml
  title: ''
  type: Hosts
  url: hosts/intact-vascular-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.usa.philips.com/a-w/terms-of-use
- group: operate
  title: ''
  type: Support
  url: https://www.philips.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.philips.com/a-w/privacy-notice
- group: company
  title: ''
  type: Newsroom
  url: https://www.usa.philips.com/a-w/about/news/home
- group: start
  title: ''
  type: Login
  url: https://www.usa.philips.com/myphilips/login
- group: docs
  title: ''
  type: Documentation
  url: https://dev.philips.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/forgeglobal
- group: company
  title: ''
  type: Website
  url: https://www.usa.philips.com/healthcare/image-guided-therapy/vascular-suite
- group: auth
  href: https://artifacts.apis.io/intact-vascular/security/intact-vascular-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/intact-vascular-domain-security.yml
coverage:
  checked: '2026-12-04'
  detail: Provider docs are only HTML pages without any machine‑readable OpenAPI/AsyncAPI/GraphQL spec.
  evidence:
  - status: 200
    url: https://dev.philips.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-04'
description: Intact Vascular was a medical device company specializing in vascular imaging and therapy solutions. The company was acquired by Philips and its product line is now part of the Philips Vascular Suite, offering image‑guided therapy technologies for peripheral arterial and aortic disease. Intact Vascular’s legacy focuses on intravascular ultrasound and related hardware, serving clinicians in interventional radiology and cardiology.
image: https://images.philips.com/is/image/philipsconsumer/94e01963c140430b839eaa9b00c96faf?wid=1200&hei=630&fit=constrain
layout: provider
modified: '2026-12-04'
name: Intact Vascular
nav: Providers
network: true
overview: 'Intact Vascular is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Medical Devices, Vascular Imaging, Interventional Radiology, and Healthcare.


  Intact Vascular''s developer surface includes support, documentation, and 11 more developer resources.'
random_paper: 33
score:
  band: emerging
  composite: 17.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.29
      facet: regulatory
      mean: 12.1
      score: 14.0
      weight: 0.15
    base: 16.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.27
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 67.9
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 14.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/intact-vascular/intact-vascular-2026-12-08T220842.png
security:
- kind: domain-security
  name: Intact Vascular Domain Security
  slug: intact-vascular-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: intact-vascular
tags:
- Company
- Medical Devices
- Vascular Imaging
- Interventional Radiology
- Healthcare
website: https://www.usa.philips.com/healthcare/image-guided-therapy/vascular-suite
---
