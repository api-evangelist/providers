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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: design
  href: https://artifacts.apis.io/web-shop-manager/conformance/web-shop-manager-conformance.yml
  title: ''
  type: Conformance
  url: conformance/web-shop-manager-conformance.yml
- group: agent
  href: https://artifacts.apis.io/web-shop-manager/llms/web-shop-manager-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/web-shop-manager-llms.txt
- group: agent
  href: https://artifacts.apis.io/web-shop-manager/well-known/web-shop-manager-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/web-shop-manager-well-known.yml
- group: other
  href: https://artifacts.apis.io/web-shop-manager/hosts/web-shop-manager-hosts.yml
  title: ''
  type: Hosts
  url: hosts/web-shop-manager-hosts.yml
- group: other
  href: https://artifacts.apis.io/web-shop-manager/vendors/web-shop-manager-vendors.yml
  title: ''
  type: Vendors
  url: vendors/web-shop-manager-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://webshopmanager.com/sign-up-for-wsm-text-alerts/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://webshopmanager.com/privacy-policy/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.webshopmanager.com/google-analytics-site-search-tracking-setup
- group: docs
  title: ''
  type: Documentation
  url: https://help.webshopmanager.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/webshopmanager
- group: auth
  href: https://artifacts.apis.io/web-shop-manager/security/web-shop-manager-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/web-shop-manager-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://webshopmanager.com/
- group: company
  title: ''
  type: Blog
  url: https://webshopmanager.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://webshopmanager.com/pricing/
- group: other
  href: https://artifacts.apis.io/web-shop-manager/privacy/web-shop-manager-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/web-shop-manager-privacy-policy.yml
coverage:
  checked: '2026-10-27'
  detail: Homepage loads via JavaScript and provides no machine‑readable API documentation.
  evidence:
  - status: 200
    url: https://webshopmanager.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-27'
description: Web Shop Manager provides a cloud‑based platform that enables merchants to create, manage, and scale their online stores with integrated inventory, order processing, payment gateways, and analytics. The solution offers customizable storefront themes, multi‑channel sales support, and robust APIs for developers to extend functionality, automate workflows, and integrate third‑party services. Targeted at small to medium‑size businesses, it aims to simplify e‑commerce operations while delivering a seamless shopping experience for end‑customers.
image: https://webshopmanager.com/wp-content/uploads/2026/05/wsm-og-default.jpg
layout: provider
modified: '2026-10-27'
name: Web Shop Manager
nav: Providers
network: true
overview: 'Web Shop Manager is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include E-Commerce, Automotive, Software-as-a-Service, and B2B.


  Web Shop Manager''s developer surface includes signup flow, getting-started guide, documentation, engineering blog, pricing, and 10 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 18.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.31
      facet: regulatory
      mean: 15.1
      score: 17.2
      weight: 0.15
    base: 18.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.8
  coverage:
    artifact_dirs: 12
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 46.4
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.8
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/web-shop-manager/web-shop-manager-2026-11-03T150040.png
security:
- kind: domain-security
  name: Web Shop Manager Domain Security
  slug: web-shop-manager-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: web-shop-manager
tags:
- E-Commerce
- Automotive
- Software-as-a-Service
- B2B
website: https://webshopmanager.com/
---
