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
    agentic_commerce: platform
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: design
  href: https://artifacts.apis.io/genopalate/conformance/genopalate-conformance.yml
  title: ''
  type: Conformance
  url: conformance/genopalate-conformance.yml
- group: agent
  href: https://artifacts.apis.io/genopalate/llms/genopalate-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/genopalate-llms.txt
- group: agent
  href: https://artifacts.apis.io/genopalate/well-known/genopalate-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/genopalate-well-known.yml
- group: other
  href: https://artifacts.apis.io/genopalate/hosts/genopalate-hosts.yml
  title: ''
  type: Hosts
  url: hosts/genopalate-hosts.yml
- group: other
  href: https://artifacts.apis.io/genopalate/vendors/genopalate-vendors.yml
  title: ''
  type: Vendors
  url: vendors/genopalate-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.genopalate.com/pages/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.genopalate.com/pages/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.genopalate.com/blogs/press
- group: start
  title: ''
  type: Login
  url: https://www.genopalate.com/account/login
- group: auth
  href: https://artifacts.apis.io/genopalate/security/genopalate-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/genopalate-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.genopalate.com/
created: '2026-12-02'
description: GenoPalate provides personalized nutrition recommendations based on DNA analysis. Customers can submit their genetic data to receive tailored diet, supplement, and lifestyle guidance aimed at improving health outcomes. The company offers DNA testing kits, detailed insight reports, and custom vitamin formulations, leveraging scientific research to support behavior change and wellness.
image: https://cdn.shopify.com/s/files/1/0272/9689/0928/files/website-circle-img.jpg?v=1756927044
layout: provider
modified: '2026-12-02'
name: GenoPalate
nav: Providers
network: true
overview: GenoPalate is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Nutrition, DNA, Health, and Personalized.
random_paper: 16
score:
  band: emerging
  composite: 13.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.09
      facet: regulatory
      mean: 12.1
      score: 11.5
      weight: 0.15
    base: 13.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.34
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.3
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 11.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/genopalate/genopalate-2026-12-08T211716.png
security:
- kind: domain-security
  name: GenoPalate Domain Security
  slug: genopalate-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: genopalate
tags:
- Company
- Nutrition
- DNA
- Health
- Personalized
website: https://www.genopalate.com/
---
