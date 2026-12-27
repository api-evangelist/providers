---
access_model:
  confidence: low
  label: Paid · Requires approval
  onboarding: approval
  pricing: paid
  public: false
  source:
  - plans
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
- group: auth
  href: https://artifacts.apis.io/ebrandvalue/security/ebrandvalue-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ebrandvalue-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ebrandvalue.com
- group: start
  title: ''
  type: Login
  url: https://app.ebrandvalue.com
- group: commercial
  title: ''
  type: Pricing
  url: https://www.ebrandvalue.com/en/pricing/
- group: operate
  title: ''
  type: Support
  url: https://www.ebrandvalue.com/en/contact-us/
- group: company
  title: ''
  type: Blog
  url: https://www.ebrandvalue.com/en/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ebrandvalue.com/en/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ebrandvalue.com/en/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/eBrandValue
- group: company
  title: ''
  type: BlogRSS
  url: https://www.ebrandvalue.com/latest/feed/
- group: commercial
  href: https://artifacts.apis.io/ebrandvalue/plans/ebrandvalue-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ebrandvalue-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ebrandvalue/conformance/ebrandvalue-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ebrandvalue-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ebrandvalue/llms/ebrandvalue-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ebrandvalue-llms.txt
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ebrandvalue
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/eBrandValue
- group: commercial
  href: https://artifacts.apis.io/ebrandvalue/terms/ebrandvalue-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ebrandvalue-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ebrandvalue/privacy/ebrandvalue-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ebrandvalue-privacy-policy.yml
coverage:
  checked: '2026-08-13'
  detail: eBrandValue ships only an end-user SaaS dashboard — its 398-URL sitemap contains no developer, docs or API path, the word "API" appears nowhere on the product, pricing, why-us or terms pages, app.ebrandvalue.com is a customer sign-in wall, and docs.ebrandvalue.com is a Google Workspace alias that redirects to Google Drive sign-in rather than a documentation host.
  evidence:
  - status: 404
    url: https://www.ebrandvalue.com/openapi.json
  - status: 404
    url: https://app.ebrandvalue.com/openapi.json
  - status: 404
    url: https://app.ebrandvalue.com/graphql
  - status: 404
    url: https://www.ebrandvalue.com/.well-known/agent-card.json
  - status: 404
    url: https://www.ebrandvalue.com/llms.txt
  - status: 200
    url: https://www.ebrandvalue.com/sitemap.xml
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: eBrandValue is a brand intelligence and social media analytics platform that converts real-time social data into actionable marketing metrics. It measures brand mindshare, tracks competitive market-share fluctuations, predicts sales weeks in advance, surfaces influencers and effective marketing tactics, and provides crisis and reputation support. The product is delivered as a SaaS web dashboard with one-click export of data and visualizations for reports and presentations. eBrandValue does not currently publish a public developer API, OpenAPI specification, or client SDKs; access is through the hosted application. Clients include major consumer brands and financial institutions.
image: https://www.ebrandvalue.com/static/img/social-ebrandvalue-new.jpg
layout: provider
modified: '2026-08-13'
name: Ebrandvalue
nav: Providers
network: true
overview: 'Ebrandvalue is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Brand Analytics, Social Media Analytics, Brand Intelligence, and Marketing.


  Ebrandvalue''s developer surface includes pricing, support, engineering blog, and 14 more developer resources.'
plans:
- name: Ebrandvalue Plans Pricing
  plan_count: 3
  slug: ebrandvalue-plans-pricing
random_paper: 1
score:
  band: emerging
  composite: 23.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 23.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.49
  coverage:
    artifact_dirs: 12
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 70.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 23.5
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ebrandvalue/ebrandvalue-2026-07-25T212728.png
security:
- kind: domain-security
  name: Ebrandvalue Domain Security
  slug: ebrandvalue-domain-security
  summary_line: TLSv1.3 · DMARC
slug: ebrandvalue
tags:
- Company
- Brand Analytics
- Social Media Analytics
- Brand Intelligence
- Marketing
- Sales Prediction
- Reputation Management
- Software-as-a-Service
website: https://www.ebrandvalue.com
---
