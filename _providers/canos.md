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
- description: Canos provides a precision cancer care platform for dogs, offering blood‑based screening and molecular monitoring. Documentation is available at the company website.
  name: Canos API
  slug: canos-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/canos/hosts/canos-hosts.yml
  title: ''
  type: Hosts
  url: hosts/canos-hosts.yml
- group: other
  href: https://artifacts.apis.io/canos/vendors/canos-vendors.yml
  title: ''
  type: Vendors
  url: vendors/canos-vendors.yml
- group: other
  title: ''
  type: Leadership
  url: https://www.canos.ai/team
- group: auth
  href: https://artifacts.apis.io/canos/security/canos-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/canos-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.canos.ai
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.canos.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.canos.ai/terms
- group: start
  title: ''
  type: SignUp
  url: https://www.canos.ai/signup
- group: docs
  title: ''
  type: Documentation
  url: https://www.canos.ai/science
- group: operate
  title: ''
  type: Support
  url: https://www.canos.ai/faq
coverage:
  checked: '2026-12-13'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract is published on api.canos.ai or any discovered docs host.
  evidence:
  - status: error
    url: https://api.canos.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-13'
description: Canos advances precision cancer care for dogs by offering blood‑based cancer screening and molecular monitoring. Their Guardian product screens dogs for cancer signals from a single blood draw, while the OncoTrack trial follows those signals through treatment and remission, aiming to improve early detection and outcomes for canine patients.
image: https://www.canos.ai/images/vets-border-collie.jpg
layout: provider
modified: '2026-12-13'
name: Canos
nav: Providers
network: true
overview: 'Canos is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Veterinary, Cancer, Precision Medicine, and Diagnostics.


  Canos'' developer surface includes signup flow, documentation, support, and 7 more developer resources.'
random_paper: 12
score:
  band: emerging
  composite: 13.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.53
      facet: regulatory
      mean: 15.1
      score: 11.6
      weight: 0.15
    base: 14.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.71
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 58.9
    operational_transparency: 0.0
  previous_composite: 13.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Canos Domain Security
  slug: canos-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: canos
tags:
- Company
- Veterinary
- Cancer
- Precision Medicine
- Diagnostics
website: https://www.canos.ai
---
