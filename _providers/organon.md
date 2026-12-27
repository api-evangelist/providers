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
api_count: 1
apis:
- description: No public developer API discovered.
  name: Organon API
  slug: organon-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/organon/hosts/organon-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/organon-hosts.yml
- group: build
  href: https://artifacts.apis.io/organon/integrations/organon-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/organon-integration-edges.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.organon.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.organon.com/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.organon.com/media/press-releases/
- group: auth
  href: https://artifacts.apis.io/organon/security/organon-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/organon-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.organon.com
- group: start
  title: ''
  type: Portal
  url: https://www.organonpro.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/organon
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://www.organon.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-05-04'
description: Organon & Co. is a Fortune 500 global healthcare company focused on improving the health of women throughout their lives. Spun off from Merck in 2021, Organon's portfolio spans women's health, biosimilars, and established medicines across more than 140 markets worldwide. This repository captures any APIs, developer tools, and machine-readable API artifacts associated with Organon. No public developer APIs or documentation portal have been identified at this time.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/organon.png
layout: provider
modified: '2026-05-04'
name: Organon
nav: Providers
network: true
overview: 'Organon is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Fortune 500, Healthcare, Pharmaceuticals, Women''s Health, and Biosimilars.


  Organon''s developer surface includes developer portal and 8 more developer resources.'
random_paper: 36
score:
  band: minimal
  composite: 10.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 10.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.98
  coverage:
    artifact_dirs: 10
    catalog_earned: 29.0
    catalog_earned_first_party: 0.0
    catalog_gap: 86.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 5.4
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 53.6
    operational_transparency: 0.0
  previous_composite: 4.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/organon/organon-2026-06-20T191206.png
security:
- kind: domain-security
  name: Organon Domain Security
  slug: organon-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: organon
tags:
- Fortune 500
- Healthcare
- Pharmaceuticals
- Women's Health
- Biosimilars
website: https://www.organon.com
---
