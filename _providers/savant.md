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
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/savant/security/savant-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/savant-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://heysavant.com/
- group: docs
  title: ''
  type: Documentation
  url: https://heysavant.com/guides
- group: operate
  title: ''
  type: StatusPage
  url: https://heysavant.com/status
- group: operate
  title: ''
  type: ChangeLog
  url: https://heysavant.com/changelogs
- group: operate
  title: ''
  type: Support
  url: https://heysavant.com/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://heysavant.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://heysavant.com/privacy
- group: commercial
  href: https://artifacts.apis.io/savant/terms/savant-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/savant-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/savant/privacy/savant-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/savant-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/savant/eligibility/savant-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/savant-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/savant/ai-preferences/savant-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/savant-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/savant/data-license/savant-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/savant-data-license.yml
created: '2026-07-17'
description: Savant (heysavant.com) is a Y Combinator (Spring 2026) startup building an operational memory layer for AI-native enterprises. It integrates with existing company tools such as Slack, Salesforce, and Google Workspace to capture both documented and undocumented operational knowledge, including procedures, exceptions, judgment calls, and edge cases, then structures that knowledge and serves it to employees and AI agents at critical decision moments. Founded in 2026 in San Francisco by Anthony Kim (CEO) and Kevin Yu (CTO), Savant positions itself as the company brain that every AI-native enterprise runs on. As of this profile the company publishes a marketing site, product guides, a changelog, a status page, and support and legal pages, but exposes no public developer API, SDK, or API reference surface.
image: https://heysavant.com/savant-og-image.png
layout: provider
modified: '2026-07-21'
name: Savant
nav: Providers
network: true
overview: 'Savant is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Knowledge Management, Artificial Intelligence, AI Agents, and Enterprise Knowledge.


  Savant''s developer surface includes documentation, changelog, support, and 10 more developer resources.'
random_paper: 13
score:
  band: emerging
  composite: 16.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 15.1
      score: 7.9
      weight: 0.15
    base: 17.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.64
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 48.2
    operational_transparency: 28.6
  previous_composite: 16.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/savant/savant-2026-09-02T154442.png
security:
- kind: domain-security
  name: Savant Domain Security
  slug: savant-domain-security
  summary_line: TLSv1.2 · DMARC
slug: savant
tags:
- Company
- Knowledge Management
- Artificial Intelligence
- AI Agents
- Enterprise Knowledge
- Operational Memory
- Y Combinator
website: https://heysavant.com/
---
