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
  type: BlogRSS
  url: https://uplevelteam.com/blog/rss.xml
- group: company
  title: ''
  type: Website
  url: https://uplevelteam.com
- group: company
  title: ''
  type: Blog
  url: https://uplevelteam.com/resources
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://uplevelteam.com/privacy-policy
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.uplevelteam.com/
- group: auth
  title: ''
  type: Compliance
  url: https://trust.uplevelteam.com/
- group: company
  title: ''
  type: Careers
  url: https://uplevelteam.com/careers
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/uplevelteam
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/uplevelteam/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@uplevelplatform
- group: operate
  href: https://artifacts.apis.io/uplevelteam/changelog/uplevelteam-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/uplevelteam-changelog.yml
- group: agent
  href: https://artifacts.apis.io/uplevelteam/llms/uplevelteam-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/uplevelteam-llms.txt
- group: agent
  href: https://artifacts.apis.io/uplevelteam/well-known/uplevelteam-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/uplevelteam-well-known.yml
- group: auth
  href: https://artifacts.apis.io/uplevelteam/security/uplevelteam-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/uplevelteam-domain-security.yml
- group: other
  href: https://artifacts.apis.io/uplevelteam/privacy/uplevelteam-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/uplevelteam-privacy-policy.yml
created: '2026-07-17'
description: 'Uplevel is an engineering intelligence platform for enterprises — an operating system for engineering transformation that helps leaders see team performance clearly, solve root causes, and sustain improvement in the AI era. The platform pulls data from existing tools and uses machine learning to produce engineering metrics and actionable insights: DORA metrics, time allocation and ML issue classification, deep-work and interruption measurement, developer-experience metrics, and AI-impact analysis, framed by the company''s WAVE framework of engineering KPIs. Founded in 2018 and led by CEO Joe Levy, Uplevel is backed by Norwest Venture Partners, Madrona Ventures, and Voyager Capital. Uplevel serves enterprise customers such as Xactly, Accolade, Braze, Avalara, and Qualtrics; it operates an internal API behind the product (api.uplevelteam.com, AWS API Gateway) but publishes no public developer API surface.'
image: https://uplevelteam.com/hubfs/OG%20Images%20(1).png
layout: provider
modified: '2026-10-06'
name: Uplevel
nav: Providers
network: true
overview: 'Uplevel is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Engineering Intelligence, Developer Productivity, Developer Experience, and DORA Metrics.


  Uplevel''s developer surface includes engineering blog, YouTube channel, changelog, and 12 more developer resources.'
random_paper: 28
score:
  band: emerging
  composite: 13.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 15.1
      score: 11.7
      weight: 0.15
    base: 13.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.06
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 19.0
  previous_composite: 13.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/uplevelteam/uplevelteam-2026-09-02T165036.png
security:
- kind: domain-security
  name: Uplevel Domain Security
  slug: uplevelteam-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Uplevel Trust Center
  slug: uplevelteam-trust-center
  summary_line: SOC 2, GDPR, CCPA
slug: uplevelteam
tags:
- Company
- Engineering Intelligence
- Developer Productivity
- Developer Experience
- DORA Metrics
- Software Engineering
- Analytics
- Software-as-a-Service
website: https://uplevelteam.com
---
