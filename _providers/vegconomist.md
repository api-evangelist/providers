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
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: platform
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
  score: 22.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/vegconomist/well-known/vegconomist-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vegconomist-well-known.yml
- group: other
  href: https://artifacts.apis.io/vegconomist/hosts/vegconomist-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/vegconomist-hosts.yml
- group: other
  href: https://artifacts.apis.io/vegconomist/vendors/vegconomist-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/vegconomist-vendors.yml
- group: auth
  href: https://artifacts.apis.io/vegconomist/security/vegconomist-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vegconomist-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vegconomist.com/
- group: operate
  title: ''
  type: Support
  url: https://vegconomist.com/contact/
- group: other
  title: ''
  type: Imprint
  url: https://vegconomist.com/imprint/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vegconomist.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vegconomist.com/terms-and-conditions/
- group: other
  title: ''
  type: Advertising
  url: https://vegconomist.com/rate-card/
- group: company
  title: ''
  type: Newsletter
  url: https://vegconomist.com/newsletter/
- group: company
  title: ''
  type: LinkedIn
  url: http://linkedin.com/company/18543244/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@vegconomist
- group: other
  title: ''
  type: Venue
  url: https://equityzen.com/company/vegconomist
created: '2026-12-24'
description: 'vegconomist is an English-language B2B trade magazine covering the vegan and alternative-protein business: plant-based meat, fish, dairy and egg alternatives, cultivated meat, fermentation, ingredients, retail, food service, investments and fundraising, and non-food categories such as textiles, leather alternatives and cosmetics. It publishes daily news, interviews and a newsletter, with a German sister edition at vegconomist.de. Per its imprint, the site is published by ProVeg e.V., Berlin, Germany. It publishes no public API.'
image: https://vegconomist.de/wp-content/uploads/sites/2/vegconomist-magazine.png
layout: provider
mcp_servers:
- description: vegconomist.com publishes an OAuth 2.0 Protected Resource Metadata document (RFC 9728) at /.well-known/oauth-protected-resource naming an MCP resource at https://vegconomist.com/wp-json/easy-mcp-ai/v1
  name: vegconomist MCP server (WordPress Easy MCP AI plugin endpoint)
  slug: vegconomist-mcp-server-wordpress-easy-mcp-ai-plugin-endpoint
modified: '2026-12-24'
name: vegconomist
nav: Providers
network: true
overview: 'vegconomist is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Media, Publishing, Vegan, and Plant-Based.


  vegconomist''s developer surface includes support, YouTube channel, and 12 more developer resources.'
random_paper: 38
score:
  band: minimal
  composite: 9.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 9.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.36
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 51.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: vegconomist Domain Security
  slug: vegconomist-domain-security
  summary_line: TLSv1.3 · DMARC
slug: vegconomist
tags:
- Company
- Media
- Publishing
- Vegan
- Plant-Based
- Alternative Protein
- Food Industry
- News
website: https://vegconomist.com/
---
