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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/jobcrawls-com/security/jobcrawls-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/jobcrawls-com-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/jobcrawls-com/llms/jobcrawls-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jobcrawls-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/jobcrawls-com/well-known/jobcrawls-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/jobcrawls-com-security.txt
- group: auth
  href: https://artifacts.apis.io/jobcrawls-com/well-known/jobcrawls-com-jobcrawls-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/jobcrawls-com-jobcrawls-security.txt
- group: agent
  href: https://artifacts.apis.io/jobcrawls-com/well-known/jobcrawls-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/jobcrawls-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/jobcrawls-com/hosts/jobcrawls-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/jobcrawls-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/jobcrawls-com/vendors/jobcrawls-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/jobcrawls-com-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://www.jobcrawls.com/en/for-employers/job-ad/registered-nurse
- group: company
  title: ''
  type: Newsroom
  url: https://www.jobcrawls.com/en/employers/media
- group: other
  title: ''
  type: Leadership
  url: https://www.jobcrawls.com/en/about/team
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/spina-a-d
- group: auth
  href: https://artifacts.apis.io/jobcrawls-com/security/jobcrawls-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/jobcrawls-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/jobcrawls-com/security/jobcrawls-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jobcrawls-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://jobcrawls.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.jobcrawls.com/en/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.jobcrawls.com/en/terms
coverage:
  checked: '2026-11-13'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found after probing known endpoints and documentation pages.
  evidence:
  - status: 404
    url: https://www.jobcrawls.com/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-12'
description: JobCrawls is a Finnish‑based job aggregation platform that indexes thousands of job listings across Finland and remote opportunities worldwide. It provides searchable listings, salary insights, employer information, and tools for job seekers to track applications. The service is free for users and offers data reuse under a Creative Commons licence, with detailed usage guidelines for journalists, researchers, and AI assistants.
image: https://www.jobcrawls.com/og/home-en.png?v=2G5i8G4cmNU-
layout: provider
modified: '2026-11-12'
name: JobCrawls
nav: Providers
network: true
overview: 'JobCrawls is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Job Search, Finland, Remote Jobs, Data Reuse, and Technology.


  JobCrawls'' developer surface includes signup flow and 15 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 15.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.68
      facet: regulatory
      mean: 15.1
      score: 19.6
      weight: 0.15
    base: 14.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.03
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 0.0
    discoverability: 69.6
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - finland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: JobCrawls Domain Security
  slug: jobcrawls-com-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: JobCrawls Vulnerability Disclosure
  slug: jobcrawls-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: jobcrawls-com
tags:
- Job Search
- Finland
- Remote Jobs
- Data Reuse
- Technology
website: https://jobcrawls.com/
---
