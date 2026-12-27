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
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/logiqc-com-au/hosts/logiqc-com-au-hosts.yml
  title: ''
  type: Hosts
  url: hosts/logiqc-com-au-hosts.yml
- group: other
  href: https://artifacts.apis.io/logiqc-com-au/vendors/logiqc-com-au-vendors.yml
  title: ''
  type: Vendors
  url: vendors/logiqc-com-au-vendors.yml
- group: auth
  href: https://artifacts.apis.io/logiqc-com-au/security/logiqc-com-au-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/logiqc-com-au-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.logiqc.com.au/
- group: company
  title: ''
  type: Blog
  url: https://logiqc.com.au/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://logiqc.com.au/pricing-package
- group: operate
  title: ''
  type: Support
  url: https://knowledgebase.logiqc.com.au/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://logiqc.com.au/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://logiqc.com.au/terms-and-conditions
- group: company
  title: ''
  type: Blog
  url: https://logiqc.com.au/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://logiqc.com.au/pricing-package
- group: operate
  title: ''
  type: Support
  url: https://knowledgebase.logiqc.com.au/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://logiqc.com.au/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://logiqc.com.au/terms-and-conditions
coverage:
  checked: '2026-11-09'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found on the provider's sites.
  evidence:
  - status: 200
    url: https://logiqc.com.au/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-09'
description: Logiqc provides an integrated quality management system for healthcare, community services, and disability sectors. Their platform unifies safety, quality, and risk management, offering tools for compliance, incident tracking, audit trails, and performance analytics. Clients can request demos, access resources, and benefit from a cloud‑based solution that streamlines regulatory reporting and continuous improvement across the organization.
layout: provider
modified: '2026-11-09'
name: Logiqc
nav: Providers
network: true
overview: 'Logiqc is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Quality Management, Healthcare, Community Services, and Risk Management.


  Logiqc''s developer surface includes engineering blog, pricing, support, and 11 more developer resources.'
plans:
- name: Logiqc Plans Pricing
  plan_count: 0
  slug: logiqc-com-au-plans-pricing
random_paper: 22
score:
  band: minimal
  composite: 10.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 10.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.45
  coverage:
    artifact_dirs: 11
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 44.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/logiqc-com-au/logiqc-com-au-2026-12-08T225210.png
security:
- kind: domain-security
  name: Logiqc Domain Security
  slug: logiqc-com-au-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: logiqc-com-au
tags:
- Company
- Quality Management
- Healthcare
- Community Services
- Risk Management
website: https://www.logiqc.com.au/
---
