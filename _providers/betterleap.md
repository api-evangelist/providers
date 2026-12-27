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
    markdown_negotiation: true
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
  score: 27.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://betterleap.com/blog/rss.xml
- group: auth
  href: https://artifacts.apis.io/betterleap/security/betterleap-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/betterleap-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.betterleap.com
- group: start
  title: ''
  type: SignUp
  url: https://ai.betterleap.com
- group: start
  title: ''
  type: Login
  url: https://ai.betterleap.com
- group: company
  title: ''
  type: Blog
  url: https://betterleap.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://betterleap.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://betterleap.com/privacy
- group: commercial
  href: https://artifacts.apis.io/betterleap/terms/betterleap-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/betterleap-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/betterleap/privacy/betterleap-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/betterleap-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/betterleap/eligibility/betterleap-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/betterleap-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/betterleap/ai-preferences/betterleap-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/betterleap-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/betterleap/data-license/betterleap-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/betterleap-data-license.yml
created: '2026-07-17'
description: Betterleap is an AI-powered healthcare recruiting platform that automates candidate sourcing, credential verification, and multi-step outreach for talent acquisition teams. Its agentic search lets recruiters describe an ideal candidate conversationally and surfaces qualified matches from a database of 35M+ verified healthcare professionals, with licensing verified through 25+ state board partnerships. The platform autonomously drafts and sends personalized email sequences with follow-ups, integrates with ATS platforms such as Workday, Oracle, and UKG for talent rediscovery and data refresh, and reports recruiting performance and ROI through an insights dashboard. Betterleap is a venture-backed company (a16z portfolio) added to the API Evangelist network; it operates as a SaaS web application and does not currently publish a public developer API.
image: https://www.betterleap.com/favicon.ico
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.betterleap.com over HTTP.
  name: Betterleap MCP Server
  slug: betterleap
modified: '2026-10-06'
name: Betterleap
nav: Providers
network: true
overview: 'Betterleap is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Recruiting, Talent Acquisition, Healthcare, and Artificial Intelligence.


  Betterleap''s developer surface includes signup flow, engineering blog, and 11 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 14.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.72
      facet: regulatory
      mean: 12.1
      score: 7.3
      weight: 0.15
    base: 14.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.09
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 2.3
    discoverability: 58.3
    operational_transparency: 0.0
  previous_composite: 14.1
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/betterleap/betterleap-2026-07-25T202811.png
security:
- kind: domain-security
  name: Betterleap Domain Security
  slug: betterleap-domain-security
  summary_line: TLSv1.3 · DMARC
slug: betterleap
tags:
- Company
- Recruiting
- Talent Acquisition
- Healthcare
- Artificial Intelligence
- Sourcing
- Human Resources
- Software-as-a-Service
website: https://www.betterleap.com
---
