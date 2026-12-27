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
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/getopen-com/llms/getopen-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getopen-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/getopen-com/well-known/getopen-com-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/getopen-com-support-security.txt
- group: agent
  href: https://artifacts.apis.io/getopen-com/well-known/getopen-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getopen-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/getopen-com/hosts/getopen-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getopen-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/getopen-com/integrations/getopen-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/getopen-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/getopen-com/vendors/getopen-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getopen-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/getopen-com/security/getopen-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getopen-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.getopen.com/
- group: company
  title: ''
  type: Blog
  url: https://www.getopen.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.getopen.com/contact-sales
- group: operate
  title: ''
  type: Support
  url: https://www.getopen.com/support
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.getopen.com/en/
- group: start
  title: ''
  type: Login
  url: https://merchant.getopen.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://www.getopen.com/app-status
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.getopen.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.getopen.com/terms-of-use
- group: commercial
  title: Merchant Terms of Service
  type: TermsOfService
  url: https://www.getopen.com/merchant-terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.getopen.com/privacy-policy
created: '2026-12-16'
description: Open (getopen.com) is an AI-native commerce platform for restaurants that brings websites, online ordering and checkout, branded mobile apps, loyalty, gift cards, catering, and email/SMS/push marketing into one system, replacing legacy restaurant software. Merchants manage their storefronts through the merchant.getopen.com dashboard. Open is backed by Sequoia Capital and serves independent and multi-location restaurant brands.
image: https://www.getopen.com/images/open-share-preview.png
layout: provider
modified: '2026-12-16'
name: Open
nav: Providers
network: true
overview: 'Open is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Restaurant, Online Ordering, E-Commerce, and Loyalty.


  Open''s developer surface includes engineering blog, getting-started guide, support, and 15 more developer resources.'
plans:
- name: Open Plans Pricing
  plan_count: 0
  slug: getopen-com-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 0
  name: Open Rate Limits
  slug: getopen-com-rate-limits
score:
  band: emerging
  composite: 20.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 19.5
      score: 18.7
      weight: 0.15
    base: 20.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.1
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 2.2
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 66.1
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Open Domain Security
  slug: getopen-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: getopen-com
tags:
- Company
- Restaurant
- Online Ordering
- E-Commerce
- Loyalty
- Gift Cards
- Marketing
- Artificial Intelligence
website: https://www.getopen.com/
---
