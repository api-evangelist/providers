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
- group: company
  title: ''
  type: Website
  url: https://www.apiday.com
- group: company
  title: ''
  type: Blog
  url: https://www.apiday.com/resources/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.apiday.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/apiday
- group: start
  title: ''
  type: Login
  url: https://app.apiday.com
- group: operate
  title: ''
  type: Support
  url: https://www.apiday.com/contact-us
- group: auth
  href: https://artifacts.apis.io/apiday/security/apiday-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apiday-domain-security.yml
- group: other
  href: https://artifacts.apis.io/apiday/privacy/apiday-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/apiday-privacy-policy.yml
created: '2026-07-17'
description: Apiday is an ESG (Environmental, Social, and Governance) software platform built for private markets. It combines AI-powered automation with expert guidance so investors, fund managers, and portfolio companies can streamline sustainability reporting, comply with regulatory frameworks (SFDR, EU Taxonomy, EDCI, PRI, ILPA), automate ESG questionnaires and due-diligence requests, calculate GHG emissions against 3,000+ benchmarks, and turn ESG obligations into measurable value creation. The company reports that over 500 investors and 5,000 companies use the platform across private equity, venture capital, private credit, institutional LP, and infrastructure asset classes. Backed by Speedinvest. Apiday does not currently publish a public developer API, OpenAPI specification, SDKs, or developer portal; this profile captures the company's identity and public web surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/apiday.png
layout: provider
modified: '2026-07-17'
name: Apiday
nav: Providers
network: true
overview: 'Apiday is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, ESG, Sustainability, Reporting, and Compliance.


  Apiday''s developer surface includes engineering blog, support, and 6 more developer resources.'
random_paper: 32
score:
  band: minimal
  composite: 10.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 11.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.31
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 10.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/apiday/apiday-2026-07-25T200616.png
security:
- kind: domain-security
  name: Apiday Domain Security
  slug: apiday-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: apiday
tags:
- Company
- ESG
- Sustainability
- Reporting
- Compliance
- Private Markets
- Fintech
- Carbon Accounting
website: https://www.apiday.com
---
