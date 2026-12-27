---
access_model:
  confidence: low
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    mcp_server: verified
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 32.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/igods-com/mcp/igods-com-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/igods-com-hosted-mcp.yml
- group: agent
  href: https://artifacts.apis.io/igods-com/well-known/igods-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/igods-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/igods-com/hosts/igods-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/igods-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/igods-com/vendors/igods-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/igods-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.igods.com/legal/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.igods.com/legal/privacy/
- group: auth
  href: https://artifacts.apis.io/igods-com/security/igods-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/igods-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://igods.com/
- group: operate
  title: ''
  type: Support
  url: https://www.igods.com/contact-us/
- group: commercial
  href: https://artifacts.apis.io/igods-com/terms/igods-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/igods-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/igods-com/privacy/igods-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/igods-com-privacy-policy.yml
coverage:
  checked: '2026-10-30'
  detail: iGods is a boutique internet marketing agency offering consulting services and does not provide a public developer program or API.
  evidence:
  - status: 200
    url: https://www.igods.com/
  reason: not-a-software-company
  state: none
created: '2026-10-30'
description: iGods Internet Marketing Inc. is a boutique internet marketing agency founded in 1997, specializing in technical SEO, Google Analytics 4 implementation, Google Tag Manager, WordPress development, and applied AI solutions. The company offers custom dashboards, SEO audits, and consulting services to enterprise clients across automotive, entertainment, financial, healthcare, and insurance sectors. With over two decades of experience, iGods helps businesses migrate to GA4, optimize site performance, and leverage data-driven insights.
image: https://www.igods.com/wp-content/uploads/cropped-igods-logo-224x107-wp.webp
layout: provider
modified: '2026-10-30'
name: igods-com
nav: Providers
network: true
overview: 'igods-com is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Internet-Marketing, SEO, Analytics, and WordPress.


  igods-com''s developer surface includes support and 10 more developer resources.'
plans:
- name: igods-com Plans Pricing
  plan_count: 0
  slug: igods-com-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 0
  name: igods-com Rate Limits
  slug: igods-com-rate-limits
score:
  band: emerging
  composite: 11.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 11.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.56
  coverage:
    artifact_dirs: 23
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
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
  previous_composite: 11.6
  provenance:
    conformance: unknown
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/igods-com/igods-com-2026-11-03T133641.png
security:
- kind: authentication
  name: igods-com Authentication
  slug: igods-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: igods-com Domain Security
  slug: igods-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: igods-com
tags:
- Company
- Internet-Marketing
- SEO
- Analytics
- WordPress
- Consulting
website: https://igods.com/
---
