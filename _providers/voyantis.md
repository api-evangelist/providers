---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/voyantis/llms/voyantis-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/voyantis-llms.txt
- group: other
  href: https://artifacts.apis.io/voyantis/hosts/voyantis-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/voyantis-hosts.yml
- group: build
  href: https://artifacts.apis.io/voyantis/integrations/voyantis-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/voyantis-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/voyantis/vendors/voyantis-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/voyantis-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://www.voyantis.ai/blog/plg-company-elite-onboarding-experience
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Voyantis
- group: auth
  href: https://artifacts.apis.io/voyantis/security/voyantis-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/voyantis-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/voyantis/security/voyantis-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/voyantis-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.voyantis.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.voyantis.ai/resources/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.voyantis.ai/legal/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://app.voyantis.ai/
- group: operate
  title: ''
  type: Support
  url: https://www.voyantis.ai/book-a-consultation
- group: company
  title: ''
  type: AboutUs
  url: https://www.voyantis.ai/about-us
- group: company
  title: ''
  type: Careers
  url: https://www.voyantis.ai/careers
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/voyantis
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@Voyantis-ai
- group: other
  title: ''
  type: EquityZen
  url: https://equityzen.com/company/voyantis
coverage:
  checked: '2026-12-24'
  detail: www.voyantis.ai calls the platform "Fully API-driven" but links no developer docs, and docs.voyantis.ai is a Webflow password-protected page (401 "Protected page"); no OpenAPI, GraphQL, AsyncAPI or MCP surface answered on www, app or api hosts, and the github.com/voyantis org holds no contract files.
  evidence:
  - status: 401
    url: https://docs.voyantis.ai/
  - status: 200
    url: https://www.voyantis.ai/product/platform
  - status: 200
    url: https://www.voyantis.ai/llms.txt
  reason: customer-only-docs
  state: gated
created: '2026-12-24'
description: Voyantis (Voyantis Ltd.) is an AI decisioning platform for performance marketing and growth teams. It turns first-party customer data into predictive intelligence, such as predicted lifetime value (pLTV) and conversion signals, that optimizes paid acquisition bidding, activation, retargeting and lifecycle programs. Its Acquire product sends predictive signals to ad networks to optimize paid campaigns, and its Engage product orchestrates lifecycle marketing decisions. The company is listed on secondary markets such as EquityZen.
image: https://cdn.prod.website-files.com/695bba16060d8bdf2746bedc/69e07da3eb24ced53e2e06e8_Open%20graph%20image.png
layout: provider
modified: '2026-12-24'
name: Voyantis
nav: Providers
network: true
overview: 'Voyantis is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Marketing Technology, Predictive Analytics, and Customer Lifetime Value.


  Voyantis'' developer surface includes getting-started guide, engineering blog, support, YouTube channel, and 14 more developer resources.'
plans:
- name: Voyantis Plans Pricing
  plan_count: 0
  slug: voyantis-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 0
  name: Voyantis Rate Limits
  slug: voyantis-rate-limits
score:
  band: emerging
  composite: 14.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 14.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.5
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 55.4
    operational_transparency: 4.8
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Voyantis Domain Security
  slug: voyantis-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Voyantis Trust Center
  slug: voyantis-trust-center
  summary_line: trust center published
slug: voyantis
tags:
- Company
- Artificial Intelligence
- Marketing Technology
- Predictive Analytics
- Customer Lifetime Value
- Performance Marketing
- Growth
website: https://www.voyantis.ai/
---
