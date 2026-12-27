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
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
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
  score: 22.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://collegepulse.com
- group: company
  title: ''
  type: About
  url: https://collegepulse.com/about/
- group: company
  title: ''
  type: Blog
  url: https://collegepulse.com/blog/page/1
- group: operate
  title: ''
  type: Support
  url: https://collegepulse.com/#contactus
- group: commercial
  title: ''
  type: TermsOfService
  url: https://collegepulse.com/terms
- group: other
  title: ''
  type: Methodology
  url: https://collegepulse.com/methodology
- group: company
  title: ''
  type: Careers
  url: https://collegepulse.com/careers/
- group: auth
  href: https://artifacts.apis.io/collegepulse/security/collegepulse-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/collegepulse-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/collegepulse/terms/collegepulse-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/collegepulse-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/collegepulse/eligibility/collegepulse-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/collegepulse-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/collegepulse/ai-preferences/collegepulse-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/collegepulse-ai-preferences.yml
created: '2026-07-17'
description: College Pulse is an American market research and data analytics firm that specializes in survey-based insights from college students. Through an online student panel of 800,000+ verified undergraduates across 1,500+ campuses in all 50 states, it has collected 130+ million survey responses and offers custom research, brand trackers, and syndicated reports to brands, media, and nonprofit organizations. Its work is used by outlets and institutions including The New York Times, the Knight Foundation, FiveThirtyEight, Forbes, Dell, GE, and Chegg. College Pulse is a research services company and does not currently publish a public developer API, SDKs, or developer documentation; this profile captures its public web surface and domain security posture.
image: https://collegepulse.com/cp-website-min.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.collegepulse.com over HTTP.
  name: Collegepulse MCP Server
  slug: collegepulse
modified: '2026-07-18'
name: Collegepulse
nav: Providers
network: true
overview: 'Collegepulse is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Market Research, Surveys, Polling, and Higher Education.


  Collegepulse''s developer surface includes engineering blog, support, and 9 more developer resources.'
random_paper: 4
score:
  band: minimal
  composite: 8.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.71
      facet: regulatory
      mean: 18.4
      score: 7.0
      weight: 0.15
    base: 10.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.46
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 58.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 8.5
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/collegepulse/collegepulse-2026-07-25T210050.png
security:
- kind: domain-security
  name: Collegepulse Domain Security
  slug: collegepulse-domain-security
  summary_line: TLSv1.3 · DMARC
slug: collegepulse
tags:
- Company
- Market Research
- Surveys
- Polling
- Higher Education
- College Students
- Data
- Insights
website: https://collegepulse.com
---
