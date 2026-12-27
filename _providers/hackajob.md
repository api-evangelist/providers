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
  type: Website
  url: https://hackajob.com/
- group: company
  title: ''
  type: Blog
  url: https://hackajob.com/talent/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hackajob.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hackajob.com/privacy-policy
- group: start
  title: ''
  type: SignUp
  url: https://hackajob.com/talent/sign-up
- group: start
  title: ''
  type: Login
  url: https://hackajob.com/talent/login
- group: operate
  title: ''
  type: Support
  url: https://hackajob.com/contact-us
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hackajob
- group: agent
  href: https://artifacts.apis.io/hackajob/llms/hackajob-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hackajob-llms.txt
- group: auth
  href: https://artifacts.apis.io/hackajob/security/hackajob-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/hackajob-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.hackajob.com/
- group: auth
  href: https://artifacts.apis.io/hackajob/security/hackajob-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hackajob-domain-security.yml
- group: other
  href: https://artifacts.apis.io/hackajob/privacy/hackajob-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hackajob-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/hackajob/compliance/hackajob-compliance.yml
  title: ''
  type: Attestations
  url: compliance/hackajob-compliance.yml
created: '2026-07-17'
description: Hackajob is a UK-founded (2015) tech-recruitment platform that connects jobseekers and employers across the UK and US using AI hiring agents. Its flagship product, Archer, is an always-on AI sourcing agent that finds, qualifies, and introduces high-fit passive candidates directly into an employer's ATS, complemented by agents Chase (AI recruiter) and Thena (applicant screening). Alongside the AI agents it runs an On-Demand contract hiring marketplace, a Talent Intelligence / hiring-insights product, an Upskill skills-assessment tool, and public jobs and company directories drawing on a talent network of 1.5M+ vetted knowledge workers. Hackajob does not currently publish a public developer API or SDK; this profile captures its public web, security, and trust surface. Added to the API Evangelist network as a Techstars portfolio lead and enriched from real public sources.
image: https://hackajob.com/og-default.png
layout: provider
modified: '2026-07-19'
name: Hackajob
nav: Providers
network: true
overview: 'Hackajob is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Recruiting, Hiring, Talent, and Job.


  Hackajob''s developer surface includes engineering blog, signup flow, support, and 11 more developer resources.'
random_paper: 19
score:
  band: emerging
  composite: 16.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.86
      facet: regulatory
      mean: 18.8
      score: 13.1
      weight: 0.15
    base: 17.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.49
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 16.5
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hackajob/hackajob-2026-07-25T220519.png
security:
- kind: domain-security
  name: Hackajob Domain Security
  slug: hackajob-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Hackajob Trust Center
  slug: hackajob-trust-center
  summary_line: SOC 2, ISO 27001
slug: hackajob
tags:
- Company
- Recruiting
- Hiring
- Talent
- Job
- Human Resources
- AI Agents
- Contract Hiring
website: https://hackajob.com/
---
