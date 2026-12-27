---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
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
artifact_total: 3
common:
- group: auth
  title: ''
  type: Compliance
  url: https://www.terret.ai/security
- group: other
  href: https://artifacts.apis.io/boostupai/hosts/boostupai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/boostupai-hosts.yml
- group: other
  href: https://artifacts.apis.io/boostupai/vendors/boostupai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/boostupai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://terret.ai/terms-and-conditions
- group: auth
  title: ''
  type: Security
  url: https://terret.ai/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://terret.ai/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.terret.ai/resources/tag/news/
- group: auth
  href: https://artifacts.apis.io/boostupai/security/boostupai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/boostupai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/boostupai/security/boostupai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/boostupai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/boostupai/security/boostupai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/boostupai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.terret.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://www.terret.ai/resources
- group: company
  title: ''
  type: Blog
  url: https://www.terret.ai/blogs
- group: commercial
  title: ''
  type: Pricing
  url: https://www.terret.ai/demo
- group: start
  title: ''
  type: SignUp
  url: https://app.boostup.ai/login
coverage:
  checked: '2026-10-02'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found on the provider's hosts; only HTML documentation pages were available.
  evidence:
  - status: 200
    url: https://app.boostup.ai/openapi.json
  - status: 200
    url: https://app.boostup.ai/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-02'
description: BoostUp.ai provides an AI‑driven revenue acceleration platform that combines pipeline forecasting, conversation intelligence, and automated deal‑closing tools. The solution helps sales teams uncover hidden opportunities, prioritize high‑value prospects, and automate follow‑ups, driving higher win rates and faster revenue growth. Powered by advanced machine learning, BoostUp.ai integrates with CRM systems to deliver real‑time insights and actionable recommendations across the sales funnel.
image: https://terret.ai/images/nexus-og-logo-only.jpg
layout: provider
modified: '2026-10-02'
name: BoostUp.ai
nav: Providers
network: true
overview: 'BoostUp.ai is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Revenue, Sales, and Automation.


  BoostUp.ai''s developer surface includes documentation, engineering blog, pricing, signup flow, and 11 more developer resources.'
random_paper: 22
score:
  band: emerging
  composite: 16.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.74
      facet: regulatory
      mean: 15.1
      score: 26.7
      weight: 0.15
    base: 14.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.26
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 50.0
    operational_transparency: 9.5
  previous_composite: 16.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/boostupai/boostupai-2026-11-03T122256.png
security:
- kind: domain-security
  name: BoostUp.ai Domain Security
  slug: boostupai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: BoostUp.ai Vulnerability Disclosure
  slug: boostupai-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: BoostUp.ai Trust Center
  slug: boostupai-trust-center
  summary_line: SOC 2, CSA STAR, FIPS 140
slug: boostupai
tags:
- Company
- Artificial Intelligence
- Revenue
- Sales
- Automation
website: https://www.terret.ai/
---
