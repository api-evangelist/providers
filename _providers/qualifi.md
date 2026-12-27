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
  href: https://artifacts.apis.io/qualifi/security/qualifi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/qualifi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.qualifi.hr/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.qualifi.hr/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.qualifi.hr/resources/blog
- group: operate
  title: ''
  type: Support
  url: https://www.qualifi.hr/contact-us
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.qualifi.hr/
- group: auth
  title: ''
  type: Compliance
  url: https://www.qualifi.hr/security-trust
- group: other
  href: https://artifacts.apis.io/qualifi/compliance/qualifi-compliance.yml
  title: ''
  type: Attestations
  url: compliance/qualifi-compliance.yml
created: '2026-07-17'
description: Qualifi is a recruiting and hiring platform that streamlines candidate screening through asynchronous, voice-based phone interviews, automated scheduling, and live video interviews. Recruiters send candidates a pre-recorded phone screen, review responses on their own schedule, and move qualified applicants forward faster, reducing time-to-hire while keeping the candidate experience high. Qualifi offers 50+ applicant tracking system (ATS) integrations, a "Qualifi Copilot" that surfaces the tool directly inside your ATS, and Google/Microsoft calendar sync. The company is a Techstars portfolio company and is SOC 2 Type II certified.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/qualifi.png
layout: provider
modified: '2026-07-20'
name: Qualifi
nav: Providers
network: true
overview: 'Qualifi is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Recruiting, Hiring, Human Resources, and Interviewing.


  Qualifi''s developer surface includes pricing, engineering blog, support, and 5 more developer resources.'
random_paper: 27
score:
  band: minimal
  composite: 9.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.79
      facet: regulatory
      mean: 18.8
      score: 6.9
      weight: 0.15
    base: 11.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.54
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 9.5
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/qualifi/qualifi-2026-09-02T152558.png
security:
- kind: domain-security
  name: Qualifi Domain Security
  slug: qualifi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Qualifi Trust Center
  slug: qualifi-trust-center
  summary_line: SOC 2 Type II
slug: qualifi
tags:
- Company
- Recruiting
- Hiring
- Human Resources
- Interviewing
- Talent Acquisition
- Applicant Tracking
website: https://www.qualifi.hr/
---
