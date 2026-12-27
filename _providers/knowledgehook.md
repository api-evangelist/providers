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
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/knowledgehook/well-known/knowledgehook-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/knowledgehook-well-known.yml
- group: other
  href: https://artifacts.apis.io/knowledgehook/hosts/knowledgehook-hosts.yml
  title: ''
  type: Hosts
  url: hosts/knowledgehook-hosts.yml
- group: other
  href: https://artifacts.apis.io/knowledgehook/vendors/knowledgehook-vendors.yml
  title: ''
  type: Vendors
  url: vendors/knowledgehook-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.knowledgehook.com/terms/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.knowledgehook.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.knowledgehook.com/privacy-center/
- group: company
  title: ''
  type: Newsroom
  url: https://www.knowledgehook.com/media/
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.knowledgehook.com/release-notes/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/knowledgehook
- group: auth
  href: https://artifacts.apis.io/knowledgehook/security/knowledgehook-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/knowledgehook-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.knowledgehook.com
- group: operate
  title: ''
  type: Support
  url: https://support.knowledgehook.com/hc/en-us
coverage:
  checked: '2026-12-05'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract could be retrieved from the API host (api.knowledgehook.com) despite probing standard spec endpoints.
  evidence:
  - status: DNS error (curl exit 6)
    url: https://api.knowledgehook.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-05'
description: Knowledgehook provides a digital learning platform that helps K‑10 teachers and school districts improve mathematics achievement. Through short learning cycles, teachers receive real‑time data on student understanding, enabling targeted interventions within a week. The service is used across Canada, the United States and Latin America, supporting publicly funded school systems with analytics, curriculum‑aligned content, and teacher professional development.
image: https://www.knowledgehook.com/images/knowledgehook-raising-math-achievement.jpg
layout: provider
modified: '2026-12-05'
name: Knowledgehook
nav: Providers
network: true
overview: 'Knowledgehook is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Education, Mathematics, K-10, Learning Platform, and Canada.


  Knowledgehook''s developer surface includes changelog, support, and 10 more developer resources.'
random_paper: 33
score:
  band: emerging
  composite: 13.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 18.4
      score: 17.4
      weight: 0.15
    base: 13.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.52
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 4.7
    discoverability: 50.0
    operational_transparency: 33.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/knowledgehook/knowledgehook-2026-12-08T223136.png
security:
- kind: domain-security
  name: Knowledgehook Domain Security
  slug: knowledgehook-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: knowledgehook
tags:
- Education
- Mathematics
- K-10
- Learning Platform
- Canada
website: https://www.knowledgehook.com
---
