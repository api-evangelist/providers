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
- group: agent
  href: https://artifacts.apis.io/civica/well-known/civica-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/civica-well-known.yml
- group: other
  href: https://artifacts.apis.io/civica/hosts/civica-hosts.yml
  title: ''
  type: Hosts
  url: hosts/civica-hosts.yml
- group: other
  href: https://artifacts.apis.io/civica/vendors/civica-vendors.yml
  title: ''
  type: Vendors
  url: vendors/civica-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.civica.com/en-gb/policies-and-statements/terms--conditions/
- group: operate
  title: ''
  type: Support
  url: https://support.civica.com/s/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.civica.com/en-gb/policies-and-statements/privacy-notice/
- group: company
  title: ''
  type: Newsroom
  url: https://www.civica.com/en-gb/news/
- group: auth
  href: https://artifacts.apis.io/civica/security/civica-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/civica-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://civica.com
coverage:
  checked: '2026-12-13'
  detail: Documentation pages return HTML with no machine‑readable API spec, and attempts to fetch OpenAPI files from the API host all return 404.
  evidence:
  - status: 200
    url: https://pages.civica.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-13'
description: Civica provides software solutions and digital services for the public sector, helping governments and public organisations deliver better services to citizens. Their platform includes case management, licensing, benefits administration, and community engagement tools, all designed to improve efficiency, transparency, and citizen experience. Civica serves a global client base across health, education, local government, and social care, offering cloud‑based and on‑premises deployments tailored to public sector needs.
image: https://www.civica.com/globalassets/photography-on-brand/block-wise/homepage-banner-block/website-homepage-banner-fallback-imgae.png
layout: provider
modified: '2026-12-13'
name: Civica
nav: Providers
network: true
overview: 'Civica is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Public Sector, Software, Government, and Digital Services.


  Civica''s developer surface includes support and 8 more developer resources.'
random_paper: 23
score:
  band: minimal
  composite: 9.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.57
      facet: regulatory
      mean: 13.3
      score: 17.1
      weight: 0.15
    base: 9.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.91
  coverage:
    artifact_dirs: 7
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
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 17.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Civica Domain Security
  slug: civica-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: civica
tags:
- Company
- Public Sector
- Software
- Government
- Digital Services
website: https://civica.com
---
