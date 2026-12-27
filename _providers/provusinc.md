---
access_model:
  confidence: high
  label: Contact Sales
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - https://provus.ai/pricing/
  - https://provus.ai/cpq-express/
  trial: true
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
artifact_total: 3
common:
- group: operate
  href: https://artifacts.apis.io/provusinc/rate-limits/provusinc-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/provusinc-rate-limits.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://provus.ai/feed/
- group: company
  title: ''
  type: Website
  url: https://provus.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.provus.ai
- group: company
  title: ''
  type: Blog
  url: https://provus.ai/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://provus.ai/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://provus.ai/product-demo/
- group: operate
  title: ''
  type: Support
  url: https://provus.ai/contact-us/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://provus.ai/terms-of-service/
- group: agent
  href: https://artifacts.apis.io/provusinc/llms/provusinc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/provusinc-llms.txt
- group: auth
  href: https://artifacts.apis.io/provusinc/security/provusinc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/provusinc-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/provusinc/plans/provusinc-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/provusinc-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/provusinc/lifecycle/provusinc-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/provusinc-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/provusinc/terms/provusinc-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/provusinc-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/provusinc/eligibility/provusinc-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/provusinc-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/provusinc/ai-preferences/provusinc-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/provusinc-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/provusinc/data-license/provusinc-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/provusinc-data-license.yml
coverage:
  checked: '2026-08-13'
  detail: Provus publishes no developer portal or spec at all — the entire product reference is a Document360 knowledge base at docs.provus.ai that 302s every path to https://docs.provus.ai/login, and the product itself ships as a Salesforce AppExchange managed package whose integration surface is Salesforce's, not Provus'.
  evidence:
  - status: 302
    url: https://docs.provus.ai/
  - status: 404
    url: https://provus.ai/.well-known/agent-card.json
  - status: 404
    url: https://provus.ai/openapi.json
  - status: 404
    url: https://developer.provus.ai/
  - status: 200
    url: https://api.github.com/orgs/provusinc
  reason: customer-only-docs
  state: gated
created: '2026-07-17'
description: Provus (Provusinc) is an agentic AI Configure, Price, Quote (CPQ) platform built specifically for services organizations — professional services, consulting, and asset-based services firms. The platform turns unstructured inputs such as emails, RFPs, and call notes into structured, accurate services quotes, and runs a set of AI agents (Quote Optimizer, Deal Predictor, Proposal Response, Deal Rescue, and Provus Admin) that monitor deals, optimize pricing, assess risk, and protect margin. Provus ships two products — CPQ Express for growing teams and Enterprise Services CPQ for large organizations — with native connectors to Salesforce, HubSpot, Kantata, NetSuite, and DocuSign. It is backed by Norwest Venture Partners and reports managing over $5B in enterprise services revenue across customers including Thoughtworks, Trace3, and Prolifics. Provus does not currently publish a public developer API, OpenAPI specification, or developer portal; integration is delivered through native
  prebuilt connectors and a Salesforce AppExchange managed package, and product help documentation is hosted on a Document360 knowledge base at docs.provus.ai that 302s the entire site to a login. Provus names an internal "Profet API" in its published sub-processor list, but that service is not documented, versioned, or reachable publicly.
image: https://provus.ai/wp-content/uploads/2021/08/Provus-Blue-Logo.png
layout: provider
modified: '2026-10-06'
name: Provus
nav: Providers
network: true
overview: 'Provus is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, CPQ, Services Quoting, Professional Services, and Pricing.


  Provus'' developer surface includes documentation, engineering blog, pricing, signup flow, support, and 12 more developer resources.'
plans:
- name: Provus Plans Pricing
  plan_count: 2
  slug: provusinc-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 0
  name: Provus Rate Limits
  slug: provusinc-rate-limits
score:
  band: emerging
  composite: 16.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 18.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.46
  coverage:
    artifact_dirs: 14
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 16.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/provusinc/provusinc-2026-09-02T152244.png
security:
- kind: domain-security
  name: Provus Domain Security
  slug: provusinc-domain-security
  summary_line: TLSv1.3 · DMARC
slug: provusinc
tags:
- Company
- CPQ
- Services Quoting
- Professional Services
- Pricing
- AI Agents
- Sales
- Software-as-a-Service
website: https://provus.ai
---
