---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - rate-limits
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
    markdown_negotiation: true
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
  score: 3.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: company
  title: ''
  type: Website
  url: https://www.jeeva.ai/
- group: start
  title: ''
  type: SignUp
  url: https://app.jeeva.ai/?join-growth=1
- group: start
  title: ''
  type: Login
  url: https://app.jeeva.ai/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.jeeva.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.jeeva.ai/blog
- group: operate
  title: ''
  type: Roadmap
  url: https://www.jeeva.ai/roadmap
- group: build
  title: ''
  type: Integrations
  url: https://www.jeeva.ai/integrations-4
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.jeeva.ai/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.jeeva.ai/privacy-policies
- group: operate
  title: ''
  type: StatusPage
  url: https://www.jeeva.ai/system-status
- group: auth
  href: https://artifacts.apis.io/jeeva-ai/security/jeeva-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/jeeva-ai-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.jeeva.ai/security
- group: auth
  href: https://artifacts.apis.io/jeeva-ai/security/jeeva-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jeeva-ai-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/jeeva-ai/llms/jeeva-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jeeva-ai-llms.txt
- group: docs
  title: ''
  type: Documentation
  url: https://www.jeeva.ai/jeeva-university
- group: start
  title: ''
  type: GettingStarted
  url: https://www.jeeva.ai/quick-start-guide
- group: operate
  title: ''
  type: Support
  url: https://www.jeeva.ai/contact-us
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Involve-AI
- group: commercial
  href: https://artifacts.apis.io/jeeva-ai/plans/jeeva-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/jeeva-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/jeeva-ai/rate-limits/jeeva-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/jeeva-ai-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/jeeva-ai/packages/jeeva-ai-packages.yml
  title: ''
  type: Packages
  url: packages/jeeva-ai-packages.yml
- group: design
  href: https://artifacts.apis.io/jeeva-ai/components/jeeva-ai-components.yml
  title: ''
  type: Components
  url: components/jeeva-ai-components.yml
- group: design
  href: https://artifacts.apis.io/jeeva-ai/lifecycle/jeeva-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/jeeva-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/jeeva-ai/conformance/jeeva-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/jeeva-ai-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/jeeva-ai/terms/jeeva-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/jeeva-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/jeeva-ai/privacy/jeeva-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/jeeva-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/jeeva-ai/compliance/jeeva-ai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/jeeva-ai-compliance.yml
- group: other
  href: https://artifacts.apis.io/jeeva-ai/eligibility/jeeva-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/jeeva-ai-eligibility.yml
coverage:
  checked: '2026-08-14'
  detail: 'Jeeva AI ships an end-user sales-automation SaaS and no developer program: its 705-URL sitemap contains no developer portal, API reference or docs host, no pricing tier grants API access, and the only API host, api.jeeva.ai, is an AWS API Gateway that returns 403 {"message":"Missing Authentication Token"} to every unauthenticated path including /openapi.json, /graphql, /mcp and /.well-known/*.'
  evidence:
  - status: 403
    url: https://api.jeeva.ai/openapi.json
  - status: 404
    url: https://www.jeeva.ai/llms.txt
  - status: 404
    url: https://www.jeeva.ai/.well-known/agent-card.json
  - status: 200
    url: https://www.jeeva.ai/sitemap.xml
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: Jeeva AI builds, deploys, and governs autonomous digital workers — AI agents that perceive, reason, act, and remember context across business systems. Workers are deployed with natural-language (no-code) descriptions and automate workflows across revenue, IT, customer service, operations, finance, security, and HR. Revenue workers are live today; a Worker Builder Platform and IT and customer-service worker categories are in early access on a shared runtime. The platform serves 36,000+ active users and is backed by Sapphire Ventures, Alt Capital and Bonfire Ventures. Jeeva AI is sold as an end-user SaaS product with a free tier, self-serve Growth and Scale plans and a custom Enterprise tier; it publishes no public API, no developer portal, no API reference, no OpenAPI/AsyncAPI/GraphQL definition, no SDK in any package registry and no MCP server. The api.jeeva.ai host is an AWS API Gateway that answers 403 Missing Authentication Token on every path. Coverage here is identity,
  commercial, trust and security posture.
image: https://framerusercontent.com/assets/RErQi3dkoXX4oN1AdLpYpcxBPY.png
layout: provider
modified: '2026-08-14'
name: Jeeva AI
nav: Providers
network: true
overview: 'Jeeva AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Agents, Digital Workers, and Sales Automation.


  Jeeva AI''s developer surface includes signup flow, pricing, engineering blog, documentation, getting-started guide, support, and 22 more developer resources.'
plans:
- name: Jeeva AI Plans Pricing
  plan_count: 4
  slug: jeeva-ai-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 0
  name: Jeeva AI Rate Limits
  slug: jeeva-ai-rate-limits
score:
  band: thin
  composite: 33.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.69
      facet: regulatory
      mean: 15.1
      score: 19.7
      weight: 0.15
    base: 33.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.89
  coverage:
    artifact_dirs: 18
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 84.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 55.4
    operational_transparency: 23.8
  previous_composite: 33.9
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
    score: 19.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/jeeva-ai/jeeva-ai-2026-07-25T223125.png
security:
- kind: domain-security
  name: Jeeva AI Domain Security
  slug: jeeva-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Jeeva AI Trust Center
  slug: jeeva-ai-trust-center
  summary_line: SOC 2, GDPR
slug: jeeva-ai
tags:
- Company
- Artificial Intelligence
- AI Agents
- Digital Workers
- Sales Automation
- Revenue Operations
- No-Code
- Automation
website: https://www.jeeva.ai/
---
