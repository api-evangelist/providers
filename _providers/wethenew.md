---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Wethenew's Partner API (part of its Tech Connectors for B2B sellers) connects a partner's own tools to the Wethenew marketplace for real-time data synchronization, such as inventory and orders. Partne
  name: Wethenew Partner API
  slug: partner-api
artifact_total: 3
common:
- group: build
  href: https://artifacts.apis.io/wethenew/integrations/wethenew-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/wethenew-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/wethenew/authentication/wethenew-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wethenew-authentication.yml
- group: other
  href: https://artifacts.apis.io/wethenew/hosts/wethenew-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/wethenew-hosts.yml
- group: other
  href: https://artifacts.apis.io/wethenew/vendors/wethenew-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/wethenew-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/wethenew
- group: auth
  href: https://artifacts.apis.io/wethenew/security/wethenew-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wethenew-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wethenew.com/en
- group: operate
  title: ''
  type: Support
  url: https://wethenew.gorgias.help/en-US
- group: operate
  title: ''
  type: HelpCenter
  url: https://wethenew.com/en/faq
- group: commercial
  title: ''
  type: TermsOfService
  url: https://wethenew.com/en/conditions-generales/conditions-generales-d-utilisation
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wethenew.com/en/conditions-generales/politique-de-confidentialite
- group: commercial
  title: ''
  type: LegalNotice
  url: https://wethenew.com/en/conditions-generales/mentions-legales
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/wethenewfr
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/wethenew/
coverage:
  checked: '2026-12-25'
  detail: Wethenew's B2B site advertises a Partner API with "detailed API documentation" and keys managed in its supplier portal, but it links to no public docs, base URL or contract, so the reference sits behind the partner portal.
  evidence:
  - status: 200
    url: https://business.wethenew.com/en/solutions
  - status: 200
    url: https://business.wethenew.com/
  - status: 200
    url: https://wethenew.com/en
  reason: partner-login
  state: gated
created: '2026-12-25'
description: Wethenew is a Paris-based online marketplace for authentic limited-edition sneakers and streetwear. Buyers shop authenticated sneakers, shoes, streetwear and accessories, with 48-hour delivery, through the website and a mobile app. Sellers list items through a Seller Space. The site wethenew.com is published by AA Project, a French simplified joint stock company (SAS) registered in Nanterre and based at 23 rue Nollet, Paris, and it runs on Shopify. Wethenew publishes no public developer API or documentation.
image: https://wethenew.com/favicon-70x70.png
layout: provider
modified: '2026-12-25'
name: Wethenew
nav: Providers
network: true
overview: 'Wethenew is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E-Commerce, Marketplace, Sneakers, and Streetwear.


  Wethenew''s developer surface includes authentication, support, and 12 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 14.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 14.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.87
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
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
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Wethenew Authentication
  slug: wethenew-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Wethenew Domain Security
  slug: wethenew-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: wethenew
tags:
- Company
- E-Commerce
- Marketplace
- Sneakers
- Streetwear
- Resale
- Fashion
- Retail
website: https://wethenew.com/en
---
