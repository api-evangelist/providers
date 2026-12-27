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
    dynamic_client_registration: true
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 17.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/drexel-university/vendors/drexel-university-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/drexel-university-vendors.yml
- group: agent
  href: https://artifacts.apis.io/drexel-university/well-known/drexel-university-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/drexel-university-well-known.yml
- group: other
  href: https://artifacts.apis.io/drexel-university/hosts/drexel-university-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/drexel-university-hosts.yml
- group: build
  href: https://artifacts.apis.io/drexel-university/integrations/drexel-university-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/drexel-university-integration-edges.yml
- group: operate
  title: ''
  type: Support
  url: https://www.online.drexel.edu/support/supporting-documents.aspx
- group: build
  title: ''
  type: SDKs
  url: https://drexel.edu/academics/libraries
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://drexel.edu/privacy/
- group: company
  title: ''
  type: Newsroom
  url: http://drexel.edu/news
- group: other
  title: ''
  type: Leadership
  url: https://drexel.edu/about/leadership
- group: company
  title: ''
  type: BlogRSS
  url: https://drexel.edu/feed.xml
- group: auth
  href: https://artifacts.apis.io/drexel-university/security/drexel-university-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/drexel-university-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://drexel.edu
- group: other
  title: ''
  type: ITServices
  url: https://drexel.edu/it/
- group: start
  title: ''
  type: Portal
  url: https://one.drexel.edu
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/school/drexel-university/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/drexel-university
- group: other
  title: ''
  type: ProductPage
  url: https://drexel.edu/it/services/catalog/drexelone-portal/
- group: other
  title: ''
  type: ProductPage
  url: https://catalog.drexel.edu
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://drexel.edu
  reason: no-machine-readable-spec
  state: unreadable
created: '2025-03-01'
description: Drexel University is a private research university in Philadelphia, Pennsylvania, with roughly 24,000 students and a Carnegie R1 (very high research activity) classification. Drexel is internationally known for its cooperative education (co-op) program, which embeds full-time professional work experience into undergraduate degrees. Core enterprise systems run on Ellucian Banner, surfaced to students and staff through the DrexelOne portal. Drexel does not publish a public developer API, OpenAPI specification, SDK, or open data portal; the organization's GitHub org (drexel-university) currently lists no public repositories, and library, catalog, and IT service pages do not expose documented integration endpoints. This profile is maintained as a tier-3 no-public-API index entry.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/drexel-university.png
layout: provider
modified: '2026-10-06'
name: Drexel University
nav: Providers
network: true
overview: 'Drexel University is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Higher Education, University, Research, Philadelphia, and Undergraduate Programs.


  Drexel University''s developer surface includes support, developer portal, GitHub presence, and 15 more developer resources.'
random_paper: 11
score:
  band: minimal
  composite: 10.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.03
      facet: regulatory
      mean: 18.4
      score: 11.5
      weight: 0.15
    base: 11.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.65
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 6.6
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 51.8
    operational_transparency: 4.8
  previous_composite: 4.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 11.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/drexel-university/drexel-university-2026-06-20T180224.png
security:
- kind: domain-security
  name: Drexel University Domain Security
  slug: drexel-university-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: drexel-university
tags:
- Higher Education
- University
- Research
- Philadelphia
- Undergraduate Programs
- Graduate Programs
- Cooperative Education
- Research University
- Online Education
website: https://drexel.edu
---
