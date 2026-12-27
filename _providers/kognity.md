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
- group: design
  href: https://artifacts.apis.io/kognity/conformance/kognity-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kognity-conformance.yml
- group: agent
  href: https://artifacts.apis.io/kognity/llms/kognity-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kognity-llms.txt
- group: other
  href: https://artifacts.apis.io/kognity/hosts/kognity-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kognity-hosts.yml
- group: other
  href: https://artifacts.apis.io/kognity/vendors/kognity-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kognity-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kognity.com/privacy-and-security/
- group: commercial
  title: ''
  type: Pricing
  url: https://kognity.com/pricing/
- group: start
  title: ''
  type: GettingStarted
  url: https://kognity.com/get-started/
- group: docs
  title: ''
  type: Documentation
  url: https://kognity.com/resources/content-type/guides/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/kognity
- group: auth
  href: https://artifacts.apis.io/kognity/security/kognity-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kognity-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kognity.com/
- group: other
  href: https://artifacts.apis.io/kognity/privacy/kognity-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kognity-privacy-policy.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 401
    url: https://go.kognity.com/api/mcp
  - status: 200
    url: https://kognity.com/
  reason: no-developer-program
  state: none
created: '2026-10-15'
description: Kognity provides a digital curriculum and online learning platform for schools, offering interactive textbooks, built‑in assessments, and analytics. Trusted by over 2,000 schools worldwide, it supports IB, IGCSE, NGSS and other curricula, helping educators deliver engaging, standards‑aligned content and track student progress.
layout: provider
modified: '2026-10-15'
name: Kognity
nav: Providers
network: true
overview: 'Kognity is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Education, EdTech, Curriculum, Learning Platform, and Software-as-a-Service.


  Kognity''s developer surface includes pricing, getting-started guide, documentation, and 9 more developer resources.'
random_paper: 13
score:
  band: emerging
  composite: 15.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.01
      facet: regulatory
      mean: 18.4
      score: 11.7
      weight: 0.15
    base: 16.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.42
  coverage:
    artifact_dirs: 11
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 51.8
    operational_transparency: 4.8
  previous_composite: 15.4
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 11.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kognity/kognity-2026-11-03T134502.png
security:
- kind: domain-security
  name: Kognity Domain Security
  slug: kognity-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: kognity
tags:
- Education
- EdTech
- Curriculum
- Learning Platform
- Software-as-a-Service
- Company
website: https://kognity.com/
---
