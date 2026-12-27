---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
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
- group: other
  title: Marketo
  type: ParentCompany
  url: https://apis.io/providers/marketo/
- group: auth
  href: https://artifacts.apis.io/tout/security/tout-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tout-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/tout/well-known/tout-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tout-well-known.yml
- group: agent
  href: https://artifacts.apis.io/tout/llms/tout-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tout-llms.txt
- group: company
  title: ''
  type: Website
  url: https://toutapp.com
created: '2026-07-17'
description: Tout (ToutApp) was a sales engagement platform offering email tracking, templates, and analytics for sales teams, and a 500 Global portfolio company. ToutApp was acquired by Marketo in 2017 and became Marketo Sales Connect; toutapp.com now 301-redirects to the Marketo Sales Connect product page on business.adobe.com following Adobe's acquisition of Marketo. Tout no longer operates a standalone developer or API surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tout.png
layout: provider
modified: '2026-07-21'
name: Tout
nav: Providers
network: true
overview: Tout is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Sales, Sales Engagement, Email Tracking, and Marketing.
random_paper: 20
score:
  band: minimal
  composite: 3.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 5.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.44
  coverage:
    artifact_dirs: 5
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
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 3.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tout/tout-2026-09-02T163959.png
security:
- kind: domain-security
  name: Tout Domain Security
  slug: tout-domain-security
  summary_line: TLSv1.3 · DMARC
slug: tout
tags:
- Company
- Sales
- Sales Engagement
- Email Tracking
- Marketing
- Acquired
website: https://toutapp.com
---
