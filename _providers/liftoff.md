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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://www.onliftoff.com
- group: agent
  href: https://artifacts.apis.io/liftoff/llms/liftoff-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/liftoff-llms.txt
- group: auth
  href: https://artifacts.apis.io/liftoff/security/liftoff-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/liftoff-domain-security.yml
- group: start
  title: ''
  type: SignUp
  url: https://app.onliftoff.com/join-hiring-waitlist
- group: start
  title: ''
  type: Login
  url: https://app.onliftoff.com/login
- group: operate
  title: ''
  type: Support
  url: mailto:support@liftoff.xyz
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.onliftoff.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.onliftoff.com/privacy
- group: commercial
  href: https://artifacts.apis.io/liftoff/terms/liftoff-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/liftoff-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/liftoff/privacy/liftoff-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/liftoff-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/liftoff/eligibility/liftoff-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/liftoff-eligibility.yml
created: '2026-07-17'
description: Liftoff (onliftoff.com, formerly liftoff.xyz) is a B2B network-based hiring and networking platform for startup leaders and hiring managers. Rather than cold applications or job-board sourcing, companies create a job search, attach a self-set "Match Incentive" referral bonus, and share the search link with their own network or with Liftoff's curated "Top Connectors" — senior leaders who refer pre-vetted candidates from their professional circles. Candidates surface through 2nd- and 3rd-degree trusted connections, and companies pay on a success-only basis, with fees due after a new hire completes 90 days. Liftoff targets seed-to-Series-B technology companies, primarily in the New York City and San Francisco ecosystems, and positions itself between LinkedIn recruiting and traditional retained search. Backed by Forerunner Ventures. Liftoff publishes no public API, SDK, or developer portal; it does publish an llms.txt for AI agent grounding. Not to be confused with Liftoff Mobile
  (liftoff.io, ad tech) or useLiftoff (useliftoff.com, job-seeker interview practice).
image: https://framerusercontent.com/assets/3N0Cw6PgcqXYs02ke2T6FJTXLo.png
layout: provider
modified: '2026-07-19'
name: Liftoff
nav: Providers
network: true
overview: 'Liftoff is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Hiring, Recruiting, Talent, and Human Resources.


  Liftoff''s developer surface includes signup flow, support, and 9 more developer resources.'
random_paper: 26
score:
  band: minimal
  composite: 10.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 18.8
      score: 9.6
      weight: 0.15
    base: 12.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.64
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
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 10.6
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/liftoff/liftoff-2026-07-25T225101.png
security:
- kind: domain-security
  name: Liftoff Domain Security
  slug: liftoff-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: liftoff
tags:
- Company
- Hiring
- Recruiting
- Talent
- Human Resources
- Professional Networking
- Referrals
- Software-as-a-Service
website: https://www.onliftoff.com
---
