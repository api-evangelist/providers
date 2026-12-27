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
  href: https://artifacts.apis.io/hexagon-bio/hosts/hexagon-bio-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/hexagon-bio-hosts.yml
- group: other
  href: https://artifacts.apis.io/hexagon-bio/vendors/hexagon-bio-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/hexagon-bio-vendors.yml
- group: other
  title: ''
  type: Leadership
  url: https://www.hexagonbio.com/team/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hexagonbio
- group: auth
  href: https://artifacts.apis.io/hexagon-bio/security/hexagon-bio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hexagon-bio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.hexagonbio.com
- group: company
  title: ''
  type: Blog
  url: https://www.hexagonbio.com/news/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hexagonbio.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hexagonbio.com/terms-of-use/
coverage:
  checked: '2026-12-19'
  detail: Hexagon Bio publishes no API, SDK, or developer documentation surface on its website.
  evidence:
  - status: 200
    url: https://www.hexagonbio.com
  reason: not-a-software-company
  state: none
created: '2026-07-17'
description: 'Hexagon Bio is a Menlo Park, California biotechnology company developing novel payloads for antibody-drug conjugates (ADCs) in oncology. The company designs next-generation ADC payloads intended to overcome resistance to current payloads and to expand the range of cancer indications ADCs can treat. Backed by SoftBank Vision Fund, Hexagon Bio operates a therapeutics pipeline and research platform rather than a public developer program: it publishes no API, SDK, or developer documentation surface. This profile was surfaced as a portfolio-company lead and enriched from Hexagon Bio''s own public website (company, pipeline, science/platform, and news pages).'
image: https://www.hexagonbio.com/favicon.ico
layout: provider
modified: '2026-07-19'
name: Hexagon Bio
nav: Providers
network: true
overview: 'Hexagon Bio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health Tech, Biotechnology, Oncology, and Antibody-Drug Conjugates.


  Hexagon Bio''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 25
score:
  band: minimal
  composite: 8.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.78
      facet: regulatory
      mean: 12.1
      score: 6.9
      weight: 0.15
    base: 9.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.7
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 2.3
    discoverability: 50.0
    operational_transparency: 4.8
  previous_composite: 8.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hexagon-bio/hexagon-bio-2026-07-25T221114.png
security:
- kind: domain-security
  name: Hexagon Bio Domain Security
  slug: hexagon-bio-domain-security
  summary_line: TLSv1.3
slug: hexagon-bio
tags:
- Company
- Health Tech
- Biotechnology
- Oncology
- Antibody-Drug Conjugates
- Drug Discovery
- Therapeutics
website: https://www.hexagonbio.com
---
