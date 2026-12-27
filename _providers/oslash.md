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
- group: company
  title: ''
  type: Website
  url: https://www.oslash.com/
- group: start
  title: ''
  type: SignUp
  url: https://app.oslash.com/
- group: auth
  href: https://artifacts.apis.io/oslash/security/oslash-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oslash-domain-security.yml
created: '2026-07-17'
description: OSlash is a productivity tool that lets teams create short, memorable shortcuts — typed as "o/" followed by a keyword — to instantly find and open their documents, dashboards, and internal tools across 100+ connected apps such as Salesforce, Notion, Jira, GitHub, Figma, Asana, HubSpot, and Linear. Delivered as a Chrome extension with enterprise features like SSO and bank-level encryption, OSlash was backed by Accel. As of this profile the public product is marked "Coming Soon" and the company publishes no developer API, SDK, OpenAPI spec, or documentation surface — this remains an enrichment lead with no scored API artifacts beyond a domain-security probe.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/oslash.png
layout: provider
modified: '2026-07-20'
name: OSlash
nav: Providers
network: true
overview: 'OSlash is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cloud Saas, Productivity, Shortcuts, and Knowledge Management.


  OSlash''s developer surface includes signup flow and 2 more developer resources.'
random_paper: 10
score:
  band: minimal
  composite: 3.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.05
  coverage:
    artifact_dirs: 3
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 3.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/oslash/oslash-2026-08-07T191007.png
security:
- kind: domain-security
  name: OSlash Domain Security
  slug: oslash-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: oslash
tags:
- Company
- Cloud Saas
- Productivity
- Shortcuts
- Knowledge Management
- Browser Extension
- Enterprise
website: https://www.oslash.com/
---
