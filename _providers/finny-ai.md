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
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/finny-ai/plans/finny-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/finny-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/finny-ai/llms/finny-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/finny-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/finny-ai/well-known/finny-ai-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/finny-ai-www-security.txt
- group: auth
  href: https://artifacts.apis.io/finny-ai/well-known/finny-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/finny-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/finny-ai/well-known/finny-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/finny-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/finny-ai/hosts/finny-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/finny-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/finny-ai/vendors/finny-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/finny-ai-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://finny.com/security/disclosure-policy
- group: auth
  href: https://artifacts.apis.io/finny-ai/security/finny-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/finny-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/finny-ai/security/finny-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/finny-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://finny.com/
- group: company
  title: ''
  type: Blog
  url: https://finny.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://finny.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://finny.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://finny.com/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://finny.com/compliance
coverage:
  checked: '2026-12-16'
  detail: Documentation is public but provides no machine‑readable OpenAPI, AsyncAPI, GraphQL, or gRPC specifications.
  evidence:
  - status: 0
    url: https://api.finny.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-16'
description: FINNY AI provides an AI‑powered growth platform for financial advisors, automating prospecting, personalized outreach, and client acquisition. The service aggregates millions of data points to identify high‑value prospects, delivers tailored messaging, and manages follow‑up sequences, allowing advisors to focus on relationship building. FINNY’s tools include lead generation, email automation, analytics, and compliance features, all accessible via a web dashboard and integrated APIs for custom workflows.
image: https://finny-cdn.s3.us-east-2.amazonaws.com/finny.com/images/brand/og-default.png
layout: provider
modified: '2026-12-16'
name: FINNY AI
nav: Providers
network: true
overview: 'FINNY AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Fintech, Marketing, and Growth.


  FINNY AI''s developer surface includes engineering blog, pricing, support, and 13 more developer resources.'
plans:
- name: FINNY AI Plans Pricing
  plan_count: 2
  slug: finny-ai-plans-pricing
random_paper: 35
score:
  band: emerging
  composite: 18.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 17.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.47
  coverage:
    artifact_dirs: 9
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 66.1
    operational_transparency: 9.5
  previous_composite: 18.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: FINNY AI Domain Security
  slug: finny-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: FINNY AI Vulnerability Disclosure
  slug: finny-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: finny-ai
tags:
- Company
- Artificial Intelligence
- Fintech
- Marketing
- Growth
website: https://finny.com/
---
