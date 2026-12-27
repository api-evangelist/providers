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
- group: auth
  href: https://artifacts.apis.io/agvend/security/agvend-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agvend-domain-security.yml
- group: design
  href: https://artifacts.apis.io/agvend/lifecycle/agvend-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/agvend-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.agvend.com/
- group: company
  title: ''
  type: Website
  url: https://agvend.com
- group: company
  title: ''
  type: Blog
  url: https://www.agvend.com/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.agvend.com/privacy-policy/
- group: operate
  title: ''
  type: HelpCenter
  url: https://agvendhelp.zendesk.com/hc/en-us
- group: operate
  title: ''
  type: Support
  url: https://agvendhelp.zendesk.com/hc/en-us
- group: docs
  title: ''
  type: APIReference
  url: https://agvendhelp.zendesk.com/hc/en-us/articles/16434028871693-Using-AgVend-APIs
- group: company
  title: ''
  type: Careers
  url: https://www.agvend.com/careers/
- group: other
  href: https://artifacts.apis.io/agvend/privacy/agvend-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/agvend-privacy-policy.yml
created: '2026-07-17'
description: AgVend is an agricultural technology company founded in 2017 (Austin, TX) that provides digital engagement and commerce software to agricultural retailers, cooperatives, manufacturers, and distributors. Its white-labeled Grower Portal (web and mobile) gives ag retailers a branded storefront, CRM, sales enablement, digital billing, and integrated payments, while its Nexus product extends the platform to manufacturers and distributors across the ag supply chain. The platform integrates with major ag and energy ERPs, agronomy planning tools, and grain and financing systems, and exposes an API Access Driver that lets customers pull structured platform data into external reporting and BI tools such as Power BI. Backed by 8vc and Tidemark.
image: https://www.agvend.com/wp-content/uploads/2024/04/homepage-banner-v3.jpg
layout: provider
modified: '2026-07-17'
name: Agvend
nav: Providers
network: true
overview: 'Agvend is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Agriculture, AgTech, Digital Commerce, and Grower Portal.


  Agvend''s developer surface includes engineering blog, support, API reference, and 8 more developer resources.'
random_paper: 29
score:
  band: minimal
  composite: 9.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.97
      facet: regulatory
      mean: 19.5
      score: 6.4
      weight: 0.15
    base: 11.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.76
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 48.2
    operational_transparency: 11.9
  previous_composite: 9.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 6.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/agvend/agvend-2026-07-25T195330.png
security:
- kind: domain-security
  name: Agvend Domain Security
  slug: agvend-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: agvend
tags:
- Company
- Agriculture
- AgTech
- Digital Commerce
- Grower Portal
- Ag Retail
- Payments
- ERP Integration
website: https://agvend.com
---
