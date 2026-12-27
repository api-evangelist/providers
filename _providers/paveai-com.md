---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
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
- group: commercial
  href: https://artifacts.apis.io/paveai-com/plans/paveai-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/paveai-com-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/paveai-com/hosts/paveai-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/paveai-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/paveai-com/integrations/paveai-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/paveai-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/paveai-com/vendors/paveai-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/paveai-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/paveai-com/security/paveai-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/paveai-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.paveai.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.paveai.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.paveai.com/terms
- group: start
  title: ''
  type: Login
  url: https://www.paveai.com/signin
- group: commercial
  title: ''
  type: Pricing
  url: https://www.paveai.com/smb
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.paveai.com/privacy
coverage:
  checked: '2026-12-23'
  detail: paveai.com is a marketing site for a Google Analytics reporting product with a /signin app; no docs, API host (api.paveai.com does not resolve), llms.txt or developer program is published.
  evidence:
  - status: 200
    url: https://www.paveai.com/
  - status: 404
    url: https://www.paveai.com/api
  - status: 404
    url: https://www.paveai.com/llms.txt
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: PaveAI (Pave Metrics, Inc.) is an automated marketing analytics service that turns Google Analytics data into AI-generated insights and reports for SMB and e-commerce sites, agencies and enterprises, and connects ad platforms such as Adwords, Facebook Ads and Twitter Ads. It consumes the Google Analytics API on behalf of its users but publishes no public developer API, documentation or SDK.
layout: provider
modified: '2026-12-23'
name: PaveAI
nav: Providers
network: true
overview: 'PaveAI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Analytics, Marketing Analytics, Google Analytics, and Artificial Intelligence.


  PaveAI''s developer surface includes pricing and 10 more developer resources.'
plans:
- name: PaveAI Plans Pricing
  plan_count: 4
  slug: paveai-com-plans-pricing
random_paper: 34
score:
  band: emerging
  composite: 16.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.55
      facet: regulatory
      mean: 15.1
      score: 11.4
      weight: 0.15
    base: 16.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.25
  coverage:
    artifact_dirs: 7
    catalog_earned: 37.0
    catalog_earned_first_party: 12.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PaveAI Domain Security
  slug: paveai-com-domain-security
  summary_line: TLSv1.3
slug: paveai-com
tags:
- Company
- Analytics
- Marketing Analytics
- Google Analytics
- Artificial Intelligence
- Reporting
- E-Commerce
website: https://www.paveai.com/
---
