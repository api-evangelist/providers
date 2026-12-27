---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    error_semantics: documented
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
  score: 7.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: build
  href: https://artifacts.apis.io/lexterai/integrations/lexterai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/lexterai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/lexterai/vendors/lexterai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/lexterai-vendors.yml
- group: operate
  href: https://artifacts.apis.io/lexterai/rate-limits/lexterai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lexterai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/lexterai/plans/lexterai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lexterai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/lexterai/conventions/lexterai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/lexterai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/lexterai/authentication/lexterai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lexterai-authentication.yml
- group: operate
  href: https://artifacts.apis.io/lexterai/lifecycle/lexterai-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/lexterai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/lexterai/lifecycle/lexterai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/lexterai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/lexterai/errors/lexterai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lexterai-problem-types.yml
- group: other
  href: https://artifacts.apis.io/lexterai/hosts/lexterai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/lexterai-hosts.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.github.com/en/github-cli/github-cli/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.lexter.ai/
- group: auth
  href: https://artifacts.apis.io/lexterai/security/lexterai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lexterai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.lexter.ai
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.lexter.ai/ajuda/
- group: company
  title: ''
  type: Blog
  url: https://blog.lexter.ai
- group: commercial
  title: ''
  type: Pricing
  url: https://www.lexter.ai/#planos
- group: start
  title: ''
  type: SignUp
  url: https://plataforma.lexter.ai/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.lexter.ai/termosdeuso.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lexter.ai/politicadeprivacidade.html
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/lexter-ai/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@LexterAi
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/lexter.ai/
coverage:
  checked: '2026-12-23'
  detail: Lexter's site (www.lexter.ai, help center) documents no developer API, SDK or MCP server and names "API" only for the Meta WhatsApp API it uses; docs.lexter.ai is a private GitHub Pages site that redirects to a GitHub sign-in, and api.lexter.ai (an undocumented host) answers only "alive!" at its root, so no contract is published.
  evidence:
  - status: 200
    url: https://www.lexter.ai
  - status: 404
    url: https://www.lexter.ai/llms.txt
  - status: 302
    url: https://docs.lexter.ai/
  - status: 200
    url: https://api.lexter.ai/
  - status: 200
    url: https://www.lexter.ai/ajuda/
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Lexter (Lexter.ai, legal entity Juristech Inteligencia Artificial Ltda, CNPJ 37.727.974/0001-81) is a Brazilian, Y Combinator-backed legal-tech company. Its product is "Laura", a virtual legal specialist trained with artificial intelligence. Laura works out the context of a case and handles technical legal tasks such as drafting pleadings and contracts, researching case law and summarizing documents, so that law firms can spend their time winning cases. Lexter's site says its earlier Assistente Lexter product, including its Word add-in, will be discontinued on 2027-01-22 and no longer accepts new sign-ups. Lexter does not publish a public developer API or API documentation.
image: https://www.lexter.ai/assets/images/NmHM2Ak8DEzVLeD13DHQ2tQuoRI.png
layout: provider
modified: '2026-12-23'
name: Lexter
nav: Providers
network: true
overview: 'Lexter is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Legal Tech, Artificial Intelligence, Law Firms, and Document Automation.


  Lexter''s developer surface includes authentication, getting-started guide, documentation, engineering blog, pricing, signup flow, YouTube channel, and 16 more developer resources.'
plans:
- name: Lexter Plans Pricing
  plan_count: 1
  slug: lexterai-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 2
  name: Lexter Rate Limits
  slug: lexterai-rate-limits
score:
  band: thin
  composite: 26.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 26.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.78
  coverage:
    artifact_dirs: 15
    catalog_earned: 43.0
    catalog_earned_first_party: 16.0
    catalog_gap: 72.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 48.2
    operational_transparency: 26.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Lexter Authentication
  slug: lexterai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Lexter Domain Security
  slug: lexterai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: lexterai
tags:
- Company
- Legal Tech
- Artificial Intelligence
- Law Firms
- Document Automation
- Brazil
website: https://www.lexter.ai
---
