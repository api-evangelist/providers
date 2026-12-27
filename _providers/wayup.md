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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/wayup/security/wayup-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wayup-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wayup.com
- group: start
  title: ''
  type: SignUp
  url: https://www.wayup.com/register
- group: start
  title: ''
  type: Login
  url: https://www.wayup.com/login
- group: operate
  title: ''
  type: Support
  url: https://www.wayup.com/contact
- group: operate
  title: ''
  type: HelpCenter
  url: https://wayup.helpscoutdocs.com/
- group: company
  title: ''
  type: Blog
  url: https://www.wayup.com/s/entry-level-jobs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.wayup.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.wayup.com/privacy
- group: commercial
  href: https://artifacts.apis.io/wayup/terms/wayup-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/wayup-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/wayup/privacy/wayup-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/wayup-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/wayup/eligibility/wayup-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/wayup-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/wayup/ai-preferences/wayup-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/wayup-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/wayup/data-license/wayup-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/wayup-data-license.yml
created: '2026-07-17'
description: WayUp is a US early-career job and internship marketplace that connects college students and recent graduates with roles at 3,800+ vetted employers. Founded as Campus Job and rebranded WayUp in 2015, it was acquired by campus-recruiting company Yello in 2021. Candidates upload a resume and are matched to entry-level jobs, internships, and virtual career fairs, while employers use WayUp for early-talent sourcing and diversity recruiting. As of this profile WayUp publishes no public developer API or developer portal; its surface is a consumer web application plus a Help Scout knowledge base. It was surfaced as a portfolio company of Slow Ventures.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/wayup.png
layout: provider
modified: '2026-07-21'
name: wayup
nav: Providers
network: true
overview: 'wayup is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Job, Recruiting, Early Career, and Internships.


  wayup''s developer surface includes signup flow, support, engineering blog, and 11 more developer resources.'
random_paper: 6
score:
  band: emerging
  composite: 14.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 15.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.8
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 14.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/wayup/wayup-2026-09-02T170518.png
security:
- kind: domain-security
  name: wayup Domain Security
  slug: wayup-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: wayup
tags:
- Company
- Job
- Recruiting
- Early Career
- Internships
- Careers
- Talent Acquisition
website: https://wayup.com
---
