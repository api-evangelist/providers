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
- group: agent
  href: https://artifacts.apis.io/pear-commerce/llms/pear-commerce-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pear-commerce-llms.txt
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.pearcommerce.com/terms-conditions-pixel
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pearcommerce.com/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.pearcommerce.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://developers.pearcommerce.com/
- group: other
  href: https://artifacts.apis.io/pear-commerce/hosts/pear-commerce-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pear-commerce-hosts.yml
- group: other
  href: https://artifacts.apis.io/pear-commerce/vendors/pear-commerce-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/pear-commerce-vendors.yml
- group: auth
  href: https://artifacts.apis.io/pear-commerce/security/pear-commerce-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pear-commerce-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.pearcommerce.com
coverage:
  checked: '2026-12-19'
  detail: Root domain https://pear-commerce.com returned no response, providing no API documentation or contracts.
  evidence:
  - status: 0
    url: https://pear-commerce.com
  reason: no-developer-program
  state: none
created: '2026-12-18'
description: Pear Commerce provides a retail ecommerce enablement platform that connects omnichannel consumer packaged goods (CPG) brands with retailers. The solution offers shoppable media, where‑to‑buy functionality, and closed‑loop data analytics to help brands capture a greater share of wallet. By integrating product content, inventory, and shopper insights, Pear Commerce empowers merchants to meet shoppers wherever they are, driving higher conversion and loyalty across online and offline channels.
image: https://cdn.prod.website-files.com/64cc5a89d4d4629cd9a9c005/6a99aa59edaf2aa2b9d00542_OGMeta_PearCommerce_260903.png
layout: provider
modified: '2026-12-18'
name: Pear Commerce
nav: Providers
network: true
overview: 'Pear Commerce is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E-Commerce, Retail, Platform, and B2B.


  Pear Commerce''s developer surface includes engineering blog, documentation, and 7 more developer resources.'
random_paper: 32
score:
  band: minimal
  composite: 10.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 11.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.6
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 9.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 1.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Pear Commerce Domain Security
  slug: pear-commerce-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pear-commerce
tags:
- Company
- E-Commerce
- Retail
- Platform
- B2B
website: https://www.pearcommerce.com
---
