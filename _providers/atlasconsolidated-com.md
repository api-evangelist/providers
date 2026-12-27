---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Enterprise · Self-serve signup
  onboarding: self-serve
  pricing: enterprise
  public: false
  source:
  - authentication
  - security
  - sandbox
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: HugoHub, Atlas Consolidated's banking-as-a-service platform, offers modular RESTful core banking APIs ("hundreds of specific RESTful endpoints") with a documentation portal (Swagger/OpenAPI specificat
  name: HugoHub Core Banking API
  slug: hugohub-core-banking-api
artifact_total: 6
common:
- group: start
  href: https://artifacts.apis.io/atlasconsolidated-com/sandbox/atlasconsolidated-com-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/atlasconsolidated-com-sandbox.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.atlasconsolidated.com/
- group: auth
  href: https://artifacts.apis.io/atlasconsolidated-com/authentication/atlasconsolidated-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/atlasconsolidated-com-authentication.yml
- group: operate
  href: https://artifacts.apis.io/atlasconsolidated-com/lifecycle/atlasconsolidated-com-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/atlasconsolidated-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/atlasconsolidated-com/lifecycle/atlasconsolidated-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/atlasconsolidated-com-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/atlasconsolidated-com/hosts/atlasconsolidated-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/atlasconsolidated-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/atlasconsolidated-com/vendors/atlasconsolidated-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/atlasconsolidated-com-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.teamtailor.com/
- group: company
  title: ''
  type: Website
  url: https://www.atlasconsolidated.com/
- group: auth
  href: https://artifacts.apis.io/atlasconsolidated-com/security/atlasconsolidated-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/atlasconsolidated-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/atlasconsolidated-com/security/atlasconsolidated-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/atlasconsolidated-com-domain-security.yml
- group: company
  title: ''
  type: About
  url: https://www.atlasconsolidated.com/atlas-consolidated
- group: company
  title: ''
  type: Investors
  url: https://www.atlasconsolidated.com/investor-letters
- group: company
  title: ''
  type: Careers
  url: https://atlasconsolidatedpteltd.teamtailor.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://sg.linkedin.com/company/atlas-consolidated
created: '2026-12-09'
description: Atlas Consolidated (Atlas Consolidated Pte. Ltd.) is a Singapore-headquartered fintech group that builds products and financial institutions aimed at financial literacy, financial inclusion and financial wellbeing. Its portfolio includes HugoHub, a banking-as-a-service platform offering modular core banking, operational controls and user interfaces through a single integration; HugoBank, a digital bank in Pakistan; and Hugosave, a Wealthcare and savings app in Singapore. It has offices in Singapore, the United Kingdom, Switzerland, the UAE, Pakistan and India.
image: https://www.atlasconsolidated.com/images/favIcons/AtlasLogo.png
layout: provider
modified: '2026-12-09'
name: Atlas Consolidated
nav: Providers
network: true
overview: 'Atlas Consolidated is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Banking as a Service, Digital Banking, and Core Banking.


  Atlas Consolidated''s developer surface includes sandbox, authentication, documentation, and 12 more developer resources.'
plans:
- name: Atlas Consolidated Plans Pricing
  plan_count: 0
  slug: atlasconsolidated-com-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 0
  name: Atlas Consolidated Rate Limits
  slug: atlasconsolidated-com-rate-limits
score:
  band: emerging
  composite: 15.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.65
      facet: regulatory
      mean: 20.4
      score: 9.4
      weight: 0.15
    base: 16.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.98
  coverage:
    artifact_dirs: 13
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 57.1
    operational_transparency: 7.1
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
    score: 9.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Atlas Consolidated Authentication
  slug: atlasconsolidated-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Atlas Consolidated Domain Security
  slug: atlasconsolidated-com-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: trust-center
  name: Atlas Consolidated Trust Center
  slug: atlasconsolidated-com-trust-center
  summary_line: SOC 2, ISO 27001
slug: atlasconsolidated-com
tags:
- Company
- Fintech
- Banking as a Service
- Digital Banking
- Core Banking
- Financial Inclusion
- Savings
- Singapore
website: https://www.atlasconsolidated.com/
---
