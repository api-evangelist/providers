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
  href: https://artifacts.apis.io/revive/hosts/revive-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/revive-hosts.yml
- group: other
  href: https://artifacts.apis.io/revive/vendors/revive-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/revive-vendors.yml
- group: auth
  href: https://artifacts.apis.io/revive/security/revive-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/revive-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://byrevive.com
- group: operate
  title: ''
  type: Support
  url: https://byrevive.com/contact-us
- group: start
  title: ''
  type: Login
  url: https://app.byrevive.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://byrevive.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://byrevive.com/terms-and-conditions
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/byrevive/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://byrevive.com/privacy-policy
coverage:
  checked: '2026-12-23'
  detail: byrevive.com is a Webflow marketing site for a live-commerce fashion service with no developer, docs or API pages, and api.byrevive.com redirects straight to a "Hemster | Sign In" admin login while app.byrevive.com renders only a username/password login.
  evidence:
  - status: 200
    url: https://byrevive.com
  - status: 302
    url: https://api.byrevive.com/
  - status: 200
    url: https://app.byrevive.com/
  - status: 404
    url: https://byrevive.com/llms.txt
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Revive (operated by Hemster, Inc, Ridgewood, New York) runs Revive Live, a live commerce storefront for fashion brands covering curation, hosting and technology for brands selling through live shopping streams, plus The Atelier, a repair, restoration, alteration and customization service. Revive publishes no public developer program, API documentation or machine-readable API contract; its api.byrevive.com and app.byrevive.com hosts serve only sign-in pages for its own staff and brand partners.
layout: provider
modified: '2026-12-23'
name: Revive
nav: Providers
network: true
overview: 'Revive is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Live Commerce, Fashion, E-Commerce, and Retail.


  Revive''s developer surface includes support and 9 more developer resources.'
random_paper: 17
score:
  band: minimal
  composite: 10.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 10.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.67
  coverage:
    artifact_dirs: 6
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 44.6
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Revive Domain Security
  slug: revive-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: revive
tags:
- Company
- Live Commerce
- Fashion
- E-Commerce
- Retail
- Live Shopping
website: https://byrevive.com
---
