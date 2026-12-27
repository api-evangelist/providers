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
    mcp_server: documented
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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: OAuth-protected remote Model Context Protocol endpoint on dropsolid.com (scopes mcp:read, mcp:write, mcp:publish), advertised via RFC 9728 protected-resource metadata.
  name: Dropsolid MCP Server
  slug: dropsolid-mcp-server
artifact_total: 4
common:
- group: other
  href: https://artifacts.apis.io/dropsolid/vendors/dropsolid-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dropsolid-vendors.yml
- group: auth
  title: ''
  type: Compliance
  url: https://dropsolid.com/en/security
- group: agent
  href: https://artifacts.apis.io/dropsolid/well-known/dropsolid-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dropsolid-well-known.yml
- group: other
  href: https://artifacts.apis.io/dropsolid/hosts/dropsolid-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dropsolid-hosts.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.dropsolid.com/
- group: auth
  title: ''
  type: Security
  url: https://dropsolid.com/en/security
- group: company
  title: ''
  type: Newsroom
  url: https://dropsolid.com/en/press
- group: start
  title: ''
  type: GettingStarted
  url: https://support.dropsolid.io/getting-started/overview/
- group: auth
  href: https://artifacts.apis.io/dropsolid/security/dropsolid-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/dropsolid-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/dropsolid/security/dropsolid-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dropsolid-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dropsolid.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.dropsolid.com/
- group: operate
  title: ''
  type: Support
  url: https://support.dropsolid.io/
- group: company
  title: ''
  type: Blog
  url: https://dropsolid.com/en/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dropsolid.com/en/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dropsolid.com/en/terms-and-conditions
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/dropsolid
created: '2026-11-24'
description: Dropsolid is a Belgian digital experience platform (DXP) company that combines managed Drupal hosting and DevOps, Mautic-based marketing automation, a customer data platform with personalization, and Dropsolid AI. It publishes user and platform documentation at support.dropsolid.io and docs.dropsolid.com, and serves an OAuth-protected remote MCP endpoint at dropsolid.com/mcp; no public REST API reference or OpenAPI contract was found.
layout: provider
mcp_servers:
- description: OAuth-protected remote MCP endpoint served from dropsolid.com and advertised by its own 401 WWW-Authenticate challenge and protected-resource metadata. No tool list is published and the live tools/lis
  name: Dropsolid MCP Server
  slug: dropsolid-mcp-server
modified: '2026-11-24'
name: Dropsolid
nav: Providers
network: true
overview: 'Dropsolid is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Digital Experience Platform, Drupal, Marketing Automation, and Personalization.


  Dropsolid''s developer surface includes getting-started guide, documentation, support, engineering blog, and 13 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 21.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    base: 20.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.78
  coverage:
    artifact_dirs: 8
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 66.7
    operational_transparency: 28.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - belgium
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Dropsolid Domain Security
  slug: dropsolid-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Dropsolid Trust Center
  slug: dropsolid-trust-center
  summary_line: ISO 27001, GDPR
slug: dropsolid
tags:
- Company
- Digital Experience Platform
- Drupal
- Marketing Automation
- Personalization
- MCP
- Hosting
website: https://dropsolid.com/
---
