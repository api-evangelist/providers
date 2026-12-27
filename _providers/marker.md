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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://marker.page
- group: company
  title: ''
  type: About
  url: https://marker.page/about.html
- group: start
  title: ''
  type: SignUp
  url: https://my.marker.page
- group: commercial
  title: ''
  type: TermsOfService
  url: https://marker.page/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://marker.page/privacy.html
- group: auth
  href: https://artifacts.apis.io/marker/security/marker-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/marker-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/marker/terms/marker-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/marker-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/marker/privacy/marker-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/marker-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/marker/eligibility/marker-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/marker-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/marker/ai-preferences/marker-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/marker-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/marker/data-license/marker-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/marker-data-license.yml
created: '2026-07-17'
description: 'Marker is a writing tool for people who believe in writing — a calm, focused space for thinking and writing that acts as your partner and editor from first idea to final draft. Backed by Index Ventures, Marker sits in the future-of-work space and offers a distraction-free web application (my.marker.page) for drafting long-form writing. It is a consumer product web app: as of this enrichment pass it publishes no public developer API, SDKs, developer documentation, or /.well-known discovery surface, so this profile captures its identity and a live domain-security probe only.'
image: https://marker.page/images/opengraph.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.marker.page over HTTP.
  name: Marker MCP Server
  slug: marker
modified: '2026-07-20'
name: Marker
nav: Providers
network: true
overview: 'Marker is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Future Of Work, Writing, Productivity, and Text Editor.


  Marker''s developer surface includes signup flow and 10 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 12.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 13.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.7
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 0.0
    discoverability: 51.7
    operational_transparency: 0.0
  previous_composite: 12.7
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/marker/marker-2026-07-25T230207.png
security:
- kind: domain-security
  name: Marker Domain Security
  slug: marker-domain-security
  summary_line: TLSv1.3 · DMARC
slug: marker
tags:
- Company
- Future Of Work
- Writing
- Productivity
- Text Editor
- Web App
website: https://marker.page
---
