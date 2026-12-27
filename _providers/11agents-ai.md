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
    mcp_server: documented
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 3.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/11agents-ai/mcp/11agents-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/11agents-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/11agents-ai/well-known/11agents-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/11agents-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/11agents-ai/hosts/11agents-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/11agents-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/11agents-ai/vendors/11agents-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/11agents-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/11agents-ai/packages/11agents-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/11agents-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/11agents-ai/packages/11agents-ai-packages.yml
  title: ''
  type: Packages
  url: packages/11agents-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/11agents-ai/security/11agents-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/11agents-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://11agents.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://11agents.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://11agents.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://11agents.ai/#pricing
- group: start
  title: ''
  type: SignUp
  url: https://11agents.ai/login
- group: operate
  title: ''
  type: Support
  url: https://11agents.ai/#faq
- group: commercial
  href: https://artifacts.apis.io/11agents-ai/terms/11agents-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/11agents-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/11agents-ai/privacy/11agents-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/11agents-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/11agents-ai/eligibility/11agents-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/11agents-ai-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/11agents-ai/data-license/11agents-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/11agents-ai-data-license.yml
coverage:
  checked: '2026-10-31'
  detail: The site provides product information but no public developer program or API documentation.
  evidence:
  - status: 200
    url: https://11agents.ai/
  reason: no-developer-program
  state: none
created: '2026-10-31'
description: 11agents is a startup offering a suite of eleven specialized AI agents that handle every growth marketing channel. Each agent runs on a dedicated desktop device and is offered as a one‑time hire for $999 per year, including hardware and the first year of service. The product launches on Kickstarter in Q3 2026 and aims to simplify GTM operations for businesses by providing AI‑driven SEO, social, advertising, and content agents. The company’s website presents the product details, pricing, FAQ, privacy policy, and terms of service.
image: https://11agents.ai/hero-hardware.png
layout: provider
mcp_servers:
- description: Remote MCP server at app.11agents.ai.
  name: 11agents MCP Server
  slug: 11agents-ai-mcp-yml
modified: '2026-10-31'
name: 11agents
nav: Providers
network: true
overview: '11agents is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Marketing, Automation, Software-as-a-Service, and Startups.


  11agents'' developer surface includes pricing, signup flow, support, and 14 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 14.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 15.1
      score: 7.9
      weight: 0.15
    base: 15.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.89
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 51.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/11agents-ai/11agents-ai-2026-12-08T090405.png
security:
- kind: domain-security
  name: 11agents Domain Security
  slug: 11agents-ai-domain-security
  summary_line: TLSv1.3 · HSTS
slug: 11agents-ai
tags:
- Artificial Intelligence
- Marketing
- Automation
- Software-as-a-Service
- Startups
- Go-To-Market
website: https://11agents.ai/
---
