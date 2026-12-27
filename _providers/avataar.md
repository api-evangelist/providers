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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Avataar platform providing AI-native transformation services.
  name: Avataar API
  slug: avataar-api
artifact_total: 2
common:
- group: operate
  href: https://artifacts.apis.io/avataar/changelog/avataar-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/avataar-changelog.yml
- group: agent
  href: https://artifacts.apis.io/avataar/llms/avataar-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/avataar-llms.txt
- group: agent
  href: https://artifacts.apis.io/avataar/well-known/avataar-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/avataar-well-known.yml
- group: other
  href: https://artifacts.apis.io/avataar/hosts/avataar-hosts.yml
  title: ''
  type: Hosts
  url: hosts/avataar-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.avataar.ai/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.avataar.ai/privacy-policy
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.avataar.ai/knowledge-center/release-notes
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.avataar.ai/knowledge-center/before-getting-started/3d-user
- group: auth
  href: https://artifacts.apis.io/avataar/security/avataar-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/avataar-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.avataar.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://www.avataar.ai/platform-and-technology
- group: company
  title: ''
  type: About
  url: https://www.avataar.ai/about
- group: operate
  title: ''
  type: Contact
  url: https://www.avataar.ai/contact
- group: other
  href: https://artifacts.apis.io/avataar/privacy/avataar-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/avataar-privacy-policy.yml
coverage:
  checked: 2026-09-26
  detail: Documentation pages are rendered HTML; markdown twins exist but contain no machine-readable specs.
  evidence:
  - status: 200
    url: https://docs.avataar.ai/knowledge-center
  reason: js-rendered-docs
  state: unreadable
created: '2026-09-26'
description: Avataar is an AI-native transformation platform based in Bengaluru, India, founded in 2014. It provides a suite of agentic AI tools that automate enterprise workflows, improve operational efficiency, and enable intelligent execution across industries such as finance, manufacturing, healthcare, and retail. The company raised $55.5M in Series B funding and serves large enterprises seeking to modernize their processes with autonomous AI agents.
image: https://assets.zyrosite.com/cdn-cgi/image/format=auto,w=1440,h=756,fit=crop,f=jpeg/Awv4LQyN0yfNwwV0/screenshot-2025-06-25-at-6.52.36a-pm-YD0wjbGPQxFVorNW.png
layout: provider
modified: '2026-09-26'
name: Avataar
nav: Providers
network: true
overview: 'Avataar is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Enterprise, Automation, and AI Agents.


  Avataar''s developer surface includes changelog, getting-started guide, documentation, and 11 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 15.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 16.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.81
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 64.3
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 15.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/avataar/avataar-2026-10-11T101058.png
security:
- kind: domain-security
  name: Avataar Domain Security
  slug: avataar-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: avataar
tags:
- Company
- Artificial Intelligence
- Enterprise
- Automation
- AI Agents
- Bengaluru
website: https://www.avataar.ai/
---
