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
artifact_total: 2
common:
- group: auth
  title: ''
  type: Security
  url: https://schoolscope.co/terms
- group: agent
  href: https://artifacts.apis.io/schoolscope-co/llms/schoolscope-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/schoolscope-co-llms.txt
- group: auth
  href: https://artifacts.apis.io/schoolscope-co/well-known/schoolscope-co-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/schoolscope-co-security.txt
- group: agent
  href: https://artifacts.apis.io/schoolscope-co/well-known/schoolscope-co-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/schoolscope-co-well-known.yml
- group: other
  href: https://artifacts.apis.io/schoolscope-co/hosts/schoolscope-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/schoolscope-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/schoolscope-co/vendors/schoolscope-co-vendors.yml
  title: ''
  type: Vendors
  url: vendors/schoolscope-co-vendors.yml
- group: auth
  href: https://artifacts.apis.io/schoolscope-co/security/schoolscope-co-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/schoolscope-co-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/schoolscope-co/security/schoolscope-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/schoolscope-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://schoolscope.co/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://schoolscope.co/developers
- group: docs
  title: ''
  type: Documentation
  url: https://schoolscope.co/developers
- group: docs
  title: ''
  type: APIReference
  url: https://schoolscope.co/developers
- group: operate
  title: ''
  type: Support
  url: https://schoolscope.co/contact
- group: company
  title: ''
  type: Blog
  url: https://schoolscope.co/press
- group: operate
  title: ''
  type: Roadmap
  url: https://schoolscope.co/roadmap
- group: commercial
  title: ''
  type: TermsOfService
  url: https://schoolscope.co/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://schoolscope.co/privacy
created: '2026-11-23'
description: SchoolScope provides comprehensive California school ratings and test score data, aggregating information from 34 public datasets and additional national sources. It offers searchable profiles for public, charter, private, and alternative schools, presenting metrics such as test results, attendance, suspensions, graduation rates, and equity indicators. Users can explore schools by grade level, location, and demographic factors, with transparent methodology and data sources disclosed. The platform emphasizes data quality, equity, and open access without paid promotions or premium listings.
layout: provider
modified: '2026-11-23'
name: SchoolScope
nav: Providers
network: true
overview: 'SchoolScope is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Education, Data, School Ratings, California, and Public Data.


  SchoolScope''s developer surface includes documentation, API reference, support, engineering blog, and 13 more developer resources.'
random_paper: 1
score:
  band: emerging
  composite: 18.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.35
      facet: regulatory
      mean: 18.4
      score: 20.7
      weight: 0.15
    base: 18.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.37
  coverage:
    artifact_dirs: 9
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 62.5
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 20.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SchoolScope Domain Security
  slug: schoolscope-co-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: SchoolScope Vulnerability Disclosure
  slug: schoolscope-co-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: schoolscope-co
tags:
- Education
- Data
- School Ratings
- California
- Public Data
website: https://schoolscope.co/
---
