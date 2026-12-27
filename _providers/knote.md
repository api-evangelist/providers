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
  href: https://artifacts.apis.io/knote/security/knote-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/knote-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://knote.com
created: '2026-07-17'
description: 'Knote is a small New York-based startup backed by 500 Global, surfaced through the 500 Global portfolio and added to the API Evangelist network as an enrichment lead. Third-party company databases describe it inconsistently: Tracxn profiles Knote as a knowledge-management platform that raised roughly $150K from 500 Global, while Dealroom describes it as an AI-powered email summarization and management tool. No first-party description could be confirmed. As of the 2026-07-19 enrichment pass the knote.com web property is offline — the domain resolves (Cloudflare nameservers, an EC2 A record, live Google Workspace MX and an SPF record including Mailgun and Mailchimp) but refuses connections on both port 80 and port 443, so no homepage, developer portal, documentation, API reference, or machine-readable specification could be retrieved. No corporate GitHub organization, package-registry client library, or public API surface was found; the GitHub repositories named "Knote" are unrelated
  third-party note-taking and Kubernetes-course projects. This profile therefore carries only what could be independently verified: the funding and identity facts above plus a live DNS/TLS domain-security probe. It should be treated as a dormant or defunct lead and re-checked if the domain returns to service.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/knote.png
layout: provider
modified: '2026-07-19'
name: Knote
nav: Providers
network: true
overview: Knote is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Knowledge Management, Notes, Productivity, and Collaboration.
random_paper: 25
score:
  band: minimal
  composite: 2.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.05
      facet: regulatory
      mean: 15.1
      score: 1.4
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.77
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
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 2.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Knote Domain Security
  slug: knote-domain-security
  summary_line: no transport/DNS hardening detected
slug: knote
tags:
- Company
- Knowledge Management
- Notes
- Productivity
- Collaboration
- 500 Global
- Dormant
website: https://knote.com
---
