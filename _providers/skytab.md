---
access_model:
  confidence: low
  label: Free · Requires approval
  onboarding: approval
  pricing: free
  public: false
  source:
  - plans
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
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/skytab/plans/skytab-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/skytab-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/skytab/hosts/skytab-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/skytab-hosts.yml
- group: build
  href: https://artifacts.apis.io/skytab/integrations/skytab-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/skytab-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/skytab/vendors/skytab-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/skytab-vendors.yml
- group: auth
  href: https://artifacts.apis.io/skytab/security/skytab-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/skytab-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dine.shift4.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://dine.shift4.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://dine.shift4.com/blog
- group: build
  title: ''
  type: Integrations
  url: https://dine.shift4.com/features/third-party-integrations
- group: build
  title: ''
  type: Integrations
  url: https://www.shift4.com/marketplace
- group: build
  title: ''
  type: Integrations
  url: https://www.shift4.com/marketplace-partner
- group: operate
  title: ''
  type: Support
  url: https://dine.shift4.com/resource-center
- group: operate
  title: ''
  type: Contact
  url: https://dine.shift4.com/contact
- group: operate
  title: ''
  type: StatusPage
  url: https://status.shift4.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dine.shift4.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.shift4.com/pdf/Shift4-Dine-POS-System-Service-Agreement.pdf?refresh=20261001
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://shift4.privacy.saymine.io/Shift4
- group: other
  title: ''
  type: X
  url: https://x.com/shift4
created: '2026-12-21'
description: SkyTab was Shift4's restaurant point-of-sale platform; skytab.com and skytabpos.com now redirect to dine.shift4.com, where the product is sold as Shift4 Dine, an all-in-one restaurant POS covering table and quick service, online and mobile ordering, QR code order-and-pay, kiosks, reservations and waitlist, loyalty and marketing, labor management, reporting and built-in Shift4 payment processing. Third-party apps connect to the POS through the Shift4 Marketplace, whose integration program is joined through a partner application form on shift4.com; no public POS API reference or machine-readable contract is linked from the Shift4 Dine or Shift4 sites. Shift4's separate payments APIs are profiled under the shift4 and shift4-payments providers.
image: https://dine.shift4.com/favicon.ico
layout: provider
modified: '2026-12-24'
name: Shift4 Dine (formerly SkyTab)
nav: Providers
network: true
overview: 'Shift4 Dine (formerly SkyTab) is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Point-of-Sale, Restaurant, Hospitality, and Payments.


  Shift4 Dine (formerly SkyTab)''s developer surface includes pricing, engineering blog, support, and 15 more developer resources.'
plans:
- name: Shift4 Dine (formerly SkyTab) Plans Pricing
  plan_count: 1
  slug: skytab-plans-pricing
random_paper: 14
score:
  band: emerging
  composite: 15.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 19.5
      score: 12.2
      weight: 0.15
    base: 16.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.5
  coverage:
    artifact_dirs: 8
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 14.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Shift4 Dine (formerly SkyTab) Domain Security
  slug: skytab-domain-security
  summary_line: TLSv1.3 · DMARC
slug: skytab
tags:
- Company
- Point-of-Sale
- Restaurant
- Hospitality
- Payments
- Marketplace
- Shift4
website: https://dine.shift4.com/
---
