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
- group: build
  href: https://artifacts.apis.io/swadesh/integrations/swadesh-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/swadesh-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/swadesh/hosts/swadesh-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/swadesh-hosts.yml
- group: other
  href: https://artifacts.apis.io/swadesh/vendors/swadesh-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/swadesh-vendors.yml
- group: auth
  href: https://artifacts.apis.io/swadesh/security/swadesh-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/swadesh-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.swadesh.co/
- group: auth
  title: ''
  type: Security
  url: https://www.swadesh.co/security
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cdn.prod.website-files.com/65081bbe5ecb8c6069ac9195/65081bbe5ecb8c6069ac9407_Swadesh%20-%20Terms%20of%20Service%20-%2020230525.pdf
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cdn.prod.website-files.com/65081bbe5ecb8c6069ac9195/65081bbe5ecb8c6069ac943f_Privacy%20Policy%20-%20Clean%20version.pdf
created: '2026-12-23'
description: Swadesh (Swadesh Digital Pvt Ltd, Y Combinator-backed) is a fintech for Indian expats and immigrants moving to the United States, offering a US checking account that can be opened from India with a passport and visa, a no-credit-check credit builder card, low-cost remittance to India, and AT&T or T-Mobile US SIM cards delivered and activated from India. The company publishes no public developer API, documentation or developer portal on its website.
image: https://cdn.prod.website-files.com/631afb130a8862c0a917867f/64c0e4a5d04805c75afb063c_Landing_thumbnail.png
layout: provider
modified: '2026-12-23'
name: Swadesh
nav: Providers
network: true
overview: Swadesh is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Banking, Credit Building, and Remittances.
plans:
- name: Swadesh Plans Pricing
  plan_count: 0
  slug: swadesh-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 0
  name: Swadesh Rate Limits
  slug: swadesh-rate-limits
score:
  band: minimal
  composite: 8.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 20.4
      score: 13.2
      weight: 0.15
    base: 9.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.38
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 9.5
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
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 13.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Swadesh Domain Security
  slug: swadesh-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: swadesh
tags:
- Company
- Fintech
- Banking
- Credit Building
- Remittances
- Immigrants
- India
- Y Combinator
website: https://www.swadesh.co/
---
