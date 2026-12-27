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
- group: other
  href: https://artifacts.apis.io/professional-fighters-league/hosts/professional-fighters-league-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/professional-fighters-league-hosts.yml
- group: other
  href: https://artifacts.apis.io/professional-fighters-league/vendors/professional-fighters-league-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/professional-fighters-league-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://pflmma.com/news
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.pflmma.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/forgeglobal
- group: auth
  href: https://artifacts.apis.io/professional-fighters-league/security/professional-fighters-league-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/professional-fighters-league-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pflmma.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pflmma.com/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pflmma.com/privacy-policy
- group: docs
  title: ''
  type: Documentation
  url: https://pflmma.com/about
- group: operate
  title: ''
  type: Support
  url: https://pflmma.com/contact
coverage:
  checked: '2026-12-20'
  detail: Developer portal at https://portal.pflmma.com redirects to a login page requiring authentication
  evidence:
  - status: 302
    url: https://portal.pflmma.com/
  reason: auth-required
  state: gated
created: '2026-12-19'
description: Professional Fighters League (PFL) is a global mixed martial arts organization that operates a professional combat sports league with a season format, international divisions, and a digital streaming platform. The league showcases top MMA talent worldwide and provides fans with a structured competition, rankings, and events across multiple regions.
image: https://pflmma-prod.s3.us-east-1.amazonaws.com/assets/img/base/news-thumb.jpg
layout: provider
modified: '2026-12-19'
name: Professional Fighters League
nav: Providers
network: true
overview: 'Professional Fighters League is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Sports, MMA, Entertainment, and Streaming.


  Professional Fighters League''s developer surface includes documentation, support, and 9 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 13.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 14.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.4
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
    developer_ergonomics: 23.3
    discoverability: 57.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Professional Fighters League Domain Security
  slug: professional-fighters-league-domain-security
  summary_line: TLSv1.3 · DMARC
slug: professional-fighters-league
tags:
- Company
- Sports
- MMA
- Entertainment
- Streaming
website: https://pflmma.com/
---
