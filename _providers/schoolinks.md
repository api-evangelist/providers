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
- group: agent
  href: https://artifacts.apis.io/schoolinks/llms/schoolinks-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/schoolinks-llms.txt
- group: auth
  href: https://artifacts.apis.io/schoolinks/well-known/schoolinks-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/schoolinks-support-security.txt
- group: agent
  href: https://artifacts.apis.io/schoolinks/well-known/schoolinks-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/schoolinks-well-known.yml
- group: other
  href: https://artifacts.apis.io/schoolinks/hosts/schoolinks-hosts.yml
  title: ''
  type: Hosts
  url: hosts/schoolinks-hosts.yml
- group: other
  href: https://artifacts.apis.io/schoolinks/vendors/schoolinks-vendors.yml
  title: ''
  type: Vendors
  url: vendors/schoolinks-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.schoolinks.com/terms-of-use
- group: operate
  title: ''
  type: Support
  url: https://support.schoolinks.com/en/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.schoolinks.com/
- group: auth
  title: ''
  type: Security
  url: https://www.schoolinks.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.schoolinks.com/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://app.schoolinks.com/login/k12
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SchooLinks
- group: auth
  href: https://artifacts.apis.io/schoolinks/security/schoolinks-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/schoolinks-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/schoolinks/security/schoolinks-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/schoolinks-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://schoolinks.com
coverage:
  checked: '2026-12-17'
  detail: Provider has no discoverable machine‑readable API specification; documentation pages are absent.
  evidence:
  - status: 200
    url: https://schoolinks.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-17'
description: SchooLinks provides a comprehensive College & Career Readiness Platform for K‑12 schools and districts. The SaaS solution helps counselors manage student caseloads, track college and career planning milestones, ensure state compliance, and connect students with industry partners via AI‑driven insights and recommendations. Features include real‑time reporting dashboards, AI agents for alerts and nudges, industry partnership portals, and secure single sign‑on integration, all designed to streamline counseling workflows and improve student outcomes across the United States.
image: https://cdn.prod.website-files.com/6746d31a9f09e71b8d50a8e9/6777ecc0a3b57bc92a2715ad_Screenshot%202025-01-03%20at%207.56.58%E2%80%AFAM.png
layout: provider
modified: '2026-12-17'
name: SchooLinks
nav: Providers
network: true
overview: 'SchooLinks is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Education, Software-as-a-Service, College Readiness, K-12, and Artificial Intelligence.


  SchooLinks'' developer surface includes support and 14 more developer resources.'
random_paper: 5
score:
  band: emerging
  composite: 17.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 18.4
      score: 21.4
      weight: 0.15
    base: 16.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.26
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 4.7
    discoverability: 66.1
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 21.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SchooLinks Domain Security
  slug: schoolinks-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: SchooLinks Vulnerability Disclosure
  slug: schoolinks-vulnerability-disclosure
  summary_line: no policy recorded
slug: schoolinks
tags:
- Education
- Software-as-a-Service
- College Readiness
- K-12
- Artificial Intelligence
website: https://schoolinks.com
---
