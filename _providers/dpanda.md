---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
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
api_count: 1
apis:
- description: Integration contract for brands not on Shopify, as described on the DPanda platform integrations page. DPanda builds the integration against the brand's own commerce APIs. The page names the operation
  name: DPanda Brand Commerce Integration
  slug: brand-commerce-integration
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/dpanda/plans/dpanda-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dpanda-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/dpanda/hosts/dpanda-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dpanda-hosts.yml
- group: build
  href: https://artifacts.apis.io/dpanda/integrations/dpanda-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/dpanda-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/dpanda/security/dpanda-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dpanda-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.dpanda.in/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.dpanda.in/pricing.html
- group: operate
  title: ''
  type: Support
  url: https://www.dpanda.in/contact-us.html
- group: start
  title: ''
  type: Login
  url: https://app.dpanda.in/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.dpanda.in/policies/terms-and-conditions.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.dpanda.in/policies/privacy-policy.html
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/dpanda
created: '2026-12-09'
description: DPanda (operated by Klip Solutions Pvt. Ltd., India) is a publisher monetisation platform that lets apps and websites turn their traffic into revenue through built-in streams such as commerce, affiliate, lead generation for credit cards and loans, co-branded cards, advertising, services, subscriptions, rewards and payments. It serves banks, NBFCs, airlines, mobility, EV and OEM apps, and also offers brands e-commerce distribution, checkout EMI subvention, ONDC network access, a white-label marketplace and a loan origination system. Brands not on Shopify integrate through REST commerce APIs and webhooks for order-status, inventory and price events, per a Brand Integration Specification shared on request. Backed by Lightspeed Venture Partners and part of Accel Atoms.
image: https://www.dpanda.in/assets/img/dpanda-logo-white-bg.png
layout: provider
modified: '2026-12-09'
name: DPanda
nav: Providers
network: true
overview: 'DPanda is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Monetization, Publishers, E-Commerce, and Affiliate Marketing.


  DPanda''s developer surface includes pricing, support, and 9 more developer resources.'
plans:
- name: DPanda Plans Pricing
  plan_count: 3
  slug: dpanda-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 0
  name: DPanda Rate Limits
  slug: dpanda-rate-limits
score:
  band: emerging
  composite: 20.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.74
      facet: regulatory
      mean: 15.1
      score: 10.2
      weight: 0.15
    base: 20.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.12
  coverage:
    artifact_dirs: 10
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 57.1
    operational_transparency: 0.0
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
    score: 10.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: DPanda Domain Security
  slug: dpanda-domain-security
  summary_line: TLSv1.3 · DMARC
slug: dpanda
tags:
- Company
- Monetization
- Publishers
- E-Commerce
- Affiliate Marketing
- Lead Generation
- Fintech
- ONDC
- India
website: https://www.dpanda.in/
---
