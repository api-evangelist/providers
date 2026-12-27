---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: docs
  title: ''
  type: Documentation
  url: https://dev.perlstreet.com/
- group: auth
  title: ''
  type: Compliance
  url: https://trust.oneleet.com/perl-street
- group: auth
  href: https://artifacts.apis.io/perl-street/security/perl-street-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/perl-street-trust-center.yml
- group: other
  href: https://artifacts.apis.io/perl-street/hosts/perl-street-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/perl-street-hosts.yml
- group: build
  href: https://artifacts.apis.io/perl-street/integrations/perl-street-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/perl-street-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/perl-street/vendors/perl-street-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/perl-street-vendors.yml
- group: auth
  href: https://artifacts.apis.io/perl-street/security/perl-street-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/perl-street-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://perlstreet.com/
- group: start
  title: ''
  type: Login
  url: https://app.perlstreet.com/login
- group: company
  title: ''
  type: Blog
  url: https://www.perlstreet.com/resources
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.perlstreet.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.perlstreet.com/terms-of-use
- group: operate
  title: ''
  type: Support
  url: https://www.perlstreet.com/contact-us
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/perl-street/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.perlstreet.com/privacy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://www.perlstreet.com/subscription-agreement
coverage:
  checked: '2026-12-23'
  detail: Perl Street sells a login-only renewable-energy finance SaaS (app.perlstreet.com) and an invite-only storage product site (dev.perlstreet.com); no API reference, OpenAPI, GraphQL, MCP or llms.txt is published on any of its hosts, and api.perlstreet.com does not resolve.
  evidence:
  - status: 200
    url: https://www.perlstreet.com/
  - status: 200
    url: https://dev.perlstreet.com/
  - status: 404
    url: https://dev.perlstreet.com/openapi.json
  - status: 200
    url: https://app.perlstreet.com/
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Perl Street, Inc. builds financial infrastructure for distributed energy and renewable infrastructure assets, with products for project origination, SPV management, asset tracking (AssetTrack), an asset ERP (AssetERP), embedded project financing and an Excel connector for finance teams. Offices in Austin, Texas and Sydney, Australia. It publishes no public API or developer program; its platform at app.perlstreet.com is login-only and its behind-the-meter storage product at dev.perlstreet.com is access by invitation.
image: https://cdn.prod.website-files.com/662a66c859b2f2a361e095a1/6924aec50b43eef27e5f3c76_open%20graph%20(19).png
layout: provider
modified: '2026-12-23'
name: Perl Street
nav: Providers
network: true
overview: 'Perl Street is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Renewable Energy, Clean Energy Finance, Project Finance, and Distributed Energy.


  Perl Street''s developer surface includes documentation, engineering blog, support, and 13 more developer resources.'
plans:
- name: Perl Street Plans Pricing
  plan_count: 0
  slug: perl-street-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 0
  name: Perl Street Rate Limits
  slug: perl-street-rate-limits
score:
  band: emerging
  composite: 16.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.77
      facet: regulatory
      mean: 13.2
      score: 18.3
      weight: 0.15
    base: 16.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.93
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 48.2
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 18.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Perl Street Domain Security
  slug: perl-street-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Perl Street Trust Center
  slug: perl-street-trust-center
  summary_line: SOC 2
slug: perl-street
tags:
- Company
- Renewable Energy
- Clean Energy Finance
- Project Finance
- Distributed Energy
- Asset Management
- Fintech
website: https://perlstreet.com/
---
