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
    mcp_server: verified
    mcp_tool_quality: three_quarters
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 11.1
  scored_at: '2026-12-20'
api_count: 1
apis:
- description: Brazilian CPF lookup — returns full name, birth date, and gender for any CPF
  name: CPFHub
  slug: cpfhub
artifact_total: 3
common:
- group: company
  title: ''
  type: Blog
  url: https://www.cpfhub.io/blog
- group: auth
  href: https://artifacts.apis.io/cpfhub/security/cpfhub-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cpfhub-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cpfhub.io
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
created: '2026-05-28'
description: Brazilian CPF lookup — returns full name, birth date, and gender for any CPF
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cpfhub.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.cpfhub.io over HTTP; 3 tools listed.
  name: CPFHub MCP Server
  slug: cpfhub
modified: '2026-10-06'
name: CPFHub
nav: Providers
network: true
overview: 'CPFHub is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Government and Public APIs.


  CPFHub''s developer surface includes engineering blog and 3 more developer resources.'
random_paper: 32
score:
  band: minimal
  composite: 5.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.5
      facet: regulatory
      mean: 13.3
      score: 3.3
      weight: 0.15
    base: 7.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.82
  coverage:
    artifact_dirs: 5
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.5
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 50.0
    operational_transparency: 0.0
  previous_composite: 5.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 3.3
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cpfhub/cpfhub-2026-06-20T175156.png
security:
- kind: domain-security
  name: CPFHub Domain Security
  slug: cpfhub-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cpfhub
tags:
- Government
- Public APIs
website: https://cpfhub.io
---
