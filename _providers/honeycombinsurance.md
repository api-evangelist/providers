---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
  href: https://artifacts.apis.io/honeycombinsurance/llms/honeycombinsurance-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/honeycombinsurance-llms.txt
- group: other
  href: https://artifacts.apis.io/honeycombinsurance/hosts/honeycombinsurance-hosts.yml
  title: ''
  type: Hosts
  url: hosts/honeycombinsurance-hosts.yml
- group: other
  href: https://artifacts.apis.io/honeycombinsurance/vendors/honeycombinsurance-vendors.yml
  title: ''
  type: Vendors
  url: vendors/honeycombinsurance-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://honeycombinsurance.com/newsroom
- group: auth
  href: https://artifacts.apis.io/honeycombinsurance/security/honeycombinsurance-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/honeycombinsurance-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://honeycombinsurance.com
- group: company
  title: ''
  type: About
  url: https://honeycombinsurance.com/about
- group: company
  title: ''
  type: Careers
  url: https://honeycombinsurance.com/careers
- group: operate
  title: ''
  type: Contact
  url: https://honeycombinsurance.com/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://honeycombinsurance.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://honeycombinsurance.com/terms
- group: docs
  title: ''
  type: Documentation
  url: https://honeycombinsurance.com/insurance-learning-center
coverage:
  checked: '2026-12-04'
  detail: The provider's website serves only HTML pages with no publicly available OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL specifications.
  evidence:
  - status: 200
    url: https://honeycombinsurance.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-03'
description: Honeycombinsurance provides real estate insurance solutions, offering landlord, condo association, and property manager coverage with a focus on simplicity, transparency, and cost efficiency. The company leverages technology to streamline quoting, underwriting, and policy management, serving residential and commercial property owners across multiple states. Their platform includes an online learning center, agent portal, and comprehensive policy options, aiming to improve clarity and reduce risk for property stakeholders.
image: https://cdn.prod.website-files.com/68aff9ff6305c441763ba5bc/699d9461fdf1b53445042e7e_footer-cta_zdo472%20(1).webp
layout: provider
modified: '2026-12-03'
name: Honeycombinsurance
nav: Providers
network: true
overview: 'Honeycombinsurance is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Insurance, Real Estate, Property, and Technology.


  Honeycombinsurance''s developer surface includes documentation and 11 more developer resources.'
random_paper: 12
score:
  band: minimal
  composite: 9.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.04
      facet: regulatory
      mean: 16.6
      score: 9.7
      weight: 0.15
    base: 10.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.94
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 9.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 9.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/honeycombinsurance/honeycombinsurance-2026-12-08T214941.png
security:
- kind: domain-security
  name: Honeycombinsurance Domain Security
  slug: honeycombinsurance-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: honeycombinsurance
tags:
- Company
- Insurance
- Real Estate
- Property
- Technology
website: https://honeycombinsurance.com
---
