---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://ginger.com/'', ''status'': 301, ''note'': ''declared website redirects to https://organizations.headspace.com/ — a different registrable domain (ginger.com -> headspace.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/ginger/llms/ginger-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ginger-llms.txt
- group: agent
  href: https://artifacts.apis.io/ginger/well-known/ginger-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ginger-well-known.yml
- group: other
  href: https://artifacts.apis.io/ginger/hosts/ginger-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/ginger-hosts.yml
- group: other
  href: https://artifacts.apis.io/ginger/vendors/ginger-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/ginger-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.headspace.com/terms-and-conditions
- group: operate
  href: https://help.headspace.com/hc/en-us
  title: ''
  type: Support
  url: https://help.headspace.com/hc/en-us?_gl=1*1aqy2o5*_gcl_au*MzQ0NDg3OTkyLjE2OTU4MjYzMDg
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://organizations.headspace.com/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://organizations.headspace.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://help.headspace.com/
- group: auth
  href: https://artifacts.apis.io/ginger/security/ginger-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ginger-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://organizations.headspace.com/
coverage:
  checked: '2026-12-19'
  detail: The provider offers mental health services and has no public API surface.
  evidence:
  - note: homepage reachable but no API documentation found
    status: 200
    url: https://organizations.headspace.com/
  reason: not-a-software-company
  state: none
created: '2026-07-17'
description: Ginger (formerly Ginger.io) was a behavioral and emotional health company offering on-demand mental health support — coaching, therapy, and psychiatry — delivered through a mobile app and an employer/health-plan benefits model. Surfaced in the API Evangelist network as a Techstars portfolio lead, Ginger merged with Headspace in 2021 to form Headspace Health; the ginger.com domain now redirects to Headspace for Organizations (organizations.headspace.com). Enrichment probing on 2026-07-19 found no independent public API, developer portal, OpenAPI, SDKs, or /.well-known discovery surface — every /.well-known path resolves to a soft-404 Headspace marketing page. This profile is retained as an acquired-company record; the only genuine machine-derivable artifact is the live domain-security posture of ginger.com.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ginger.png
layout: provider
modified: '2026-07-19'
name: Ginger
nav: Providers
network: true
overview: 'Ginger is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mental Health, Behavioral Health, Healthcare, and Wellness.


  Ginger''s developer surface includes support, engineering blog, documentation, and 8 more developer resources.'
random_paper: 36
score:
  band: emerging
  composite: 12.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 12.1
      score: 12.2
      weight: 0.15
    base: 12.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.22
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 12.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ginger/ginger-2026-07-25T215825.png
security:
- kind: domain-security
  name: Ginger Domain Security
  slug: ginger-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ginger
tags:
- Company
- Mental Health
- Behavioral Health
- Healthcare
- Wellness
- Telehealth
- Coaching
- Acquired
website: https://organizations.headspace.com/
---
