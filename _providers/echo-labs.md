---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
- group: auth
  href: https://artifacts.apis.io/echo-labs/security/echo-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/echo-labs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://el.ai/
- group: operate
  title: ''
  type: ChangeLog
  url: https://el.ai/changelog
- group: operate
  href: https://artifacts.apis.io/echo-labs/changelog/echo-labs-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/echo-labs-changelog.yml
- group: company
  title: ''
  type: Blog
  url: https://el.ai/blog
- group: company
  title: ''
  type: About
  url: https://el.ai/about
- group: other
  title: ''
  type: Research
  url: https://el.ai/research
- group: other
  title: ''
  type: Accessibility
  url: https://el.ai/accessibility
- group: start
  title: ''
  type: Login
  url: https://dash.el.ai/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/echolabsai
- group: company
  title: ''
  type: Twitter
  url: https://x.com/echolabsai
created: '2026-07-17'
description: Echo Labs is a San Francisco-based company building AI-powered media accessibility for higher education. Its platform audits, captions, and audio describes entire institutional video libraries within 24 hours, producing ADA / Title II and WCAG 2.1 AA compliant closed captions and audio descriptions at claimed accuracy above 99 percent and roughly $0.75 per minute — a fraction of legacy vendor pricing. Echo integrates with major learning management systems (7+ LMS platforms) so universities and colleges can bring existing course video into compliance at institutional scale. The company is SOC 2 certified, completed a pre-seed round, and is a Techstars portfolio company. This API Evangelist profile tracks Echo Labs as a company in the network; the provider does not publish a public API or developer portal at this time.
image: https://el.ai/apple-touch-icon.png
layout: provider
modified: '2026-07-19'
name: Echo Labs
nav: Providers
network: true
overview: 'Echo Labs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Accessibility, Captioning, Audio Description, and Higher Education.


  Echo Labs'' developer surface includes changelog, engineering blog, and 9 more developer resources.'
random_paper: 38
score:
  band: minimal
  composite: 4.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.61
      facet: regulatory
      mean: 18.4
      score: 1.0
      weight: 0.15
    base: 6.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.33
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 4.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/echo-labs/echo-labs-2026-07-25T212736.png
security:
- kind: domain-security
  name: Echo Labs Domain Security
  slug: echo-labs-domain-security
  summary_line: TLSv1.3 · DMARC
slug: echo-labs
tags:
- Company
- Accessibility
- Captioning
- Audio Description
- Higher Education
- Video
- WCAG
- ADA Compliance
- Artificial Intelligence
website: https://el.ai/
---
