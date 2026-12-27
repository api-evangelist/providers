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
- group: company
  title: ''
  type: Blog
  url: https://www.hireguide.com/blog
- group: other
  title: HireVue
  type: ParentCompany
  url: https://apis.io/providers/hirevue/
- group: auth
  href: https://artifacts.apis.io/hireguide/security/hireguide-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/hireguide-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.hireguide.com/
- group: auth
  href: https://artifacts.apis.io/hireguide/security/hireguide-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hireguide-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.hireguide.com/
created: '2026-07-17'
description: Hireguide is a structured-interviewing and hiring-intelligence platform, originally a Techstars-backed startup, that helped talent teams run consistent, evidence-based interviews with guided question banks, scorecards, interview recording and AI-assisted candidate evaluation grounded in industrial-organizational hiring science. Hireguide's team and technology were acquired by HireVue in 2026; the primary domain now redirects to HireVue's AI Interviewer platform, while trust.hireguide.com remains live and Hireguide-branded, publishing the company's compliance posture (SOC 2 Type 2, GDPR, CCPA, EU AI Act, NIST AI RMF). This profile was added to the API Evangelist network as a Techstars portfolio lead; no independent public developer/API surface was found for Hireguide.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/hireguide.png
layout: provider
modified: '2026-10-06'
name: Hireguide
nav: Providers
network: true
overview: 'Hireguide is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Hiring, Recruiting, Interviewing, and Talent Acquisition.


  Hireguide''s developer surface includes engineering blog and 5 more developer resources.'
random_paper: 30
score:
  band: minimal
  composite: 5.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.98
      facet: regulatory
      mean: 18.8
      score: 5.6
      weight: 0.15
    base: 7.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.86
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 5.9
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 5.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hireguide/hireguide-2026-07-25T221247.png
security:
- kind: domain-security
  name: Hireguide Domain Security
  slug: hireguide-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: trust-center
  name: Hireguide Trust Center
  slug: hireguide-trust-center
  summary_line: SOC 2 Type 2, GDPR, CCPA, EU AI Act, NIST AI RMF
slug: hireguide
tags:
- Company
- Hiring
- Recruiting
- Interviewing
- Talent Acquisition
- Human Resources
- Artificial Intelligence
- Structured Interviews
website: https://www.hireguide.com/
---
