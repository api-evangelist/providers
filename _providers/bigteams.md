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
- description: API for BigTeams athletic scheduling platform
  name: BigTeams API
  slug: bigteams-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/bigteams/hosts/bigteams-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bigteams-hosts.yml
- group: start
  title: ''
  type: Login
  url: https://www.bigteams.com/topics/log-in/
- group: company
  title: ''
  type: Blog
  url: https://www.bigteams.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/BigTeams
- group: auth
  href: https://artifacts.apis.io/bigteams/security/bigteams-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bigteams-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.bigteams.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bigteams.com/big-teams-privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bigteams.com/terms-conditions-big-teams/
- group: commercial
  href: https://artifacts.apis.io/bigteams/terms/bigteams-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bigteams-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bigteams/privacy/bigteams-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bigteams-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bigteams/eligibility/bigteams-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bigteams-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/bigteams/data-license/bigteams-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bigteams-data-license.yml
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://www.nasdaqprivatemarket.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-09-28'
description: BigTeams provides athletic scheduling and team management software for high schools and colleges in the United States and Canada. Founded in 2001, the platform helps athletic directors, coaches, and administrators streamline event scheduling, roster management, eligibility compliance, and communication with athletes and parents. Over 55 years of experience have made BigTeams a leading digital solution in K‑12 athletics, serving thousands of schools across more than 40 states.
image: https://www.bigteams.com/wp-content/uploads/2023/12/BigTeams-baseball-stadium_v2b.jpg
layout: provider
modified: '2026-09-28'
name: BigTeams
nav: Providers
network: true
overview: 'BigTeams is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Athletic Software, K-12, Scheduling, Team Management, and USA.


  BigTeams'' developer surface includes engineering blog and 11 more developer resources.'
random_paper: 4
score:
  band: emerging
  composite: 14.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 14.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.05
  coverage:
    artifact_dirs: 14
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 14.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bigteams/bigteams-2026-10-11T102142.png
security:
- kind: domain-security
  name: BigTeams Domain Security
  slug: bigteams-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bigteams
tags:
- Athletic Software
- K-12
- Scheduling
- Team Management
- USA
- Canada
website: https://www.bigteams.com
---
