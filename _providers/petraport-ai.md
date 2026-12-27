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
    agentic_commerce: self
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
  score: 3.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for SoldByAI platform providing AI-driven commerce capabilities.
  name: Petraport AI API
  slug: petraport-ai-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/petraport-ai/plans/petraport-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/petraport-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/petraport-ai/llms/petraport-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/petraport-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/petraport-ai/well-known/petraport-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/petraport-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/petraport-ai/hosts/petraport-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/petraport-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/petraport-ai/vendors/petraport-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/petraport-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/petraport-ai/security/petraport-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/petraport-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://petraport.ai/
- group: company
  title: ''
  type: Blog
  url: https://petraport.ai/blog
- group: start
  title: ''
  type: Login
  url: https://petraport.ai/sign-in?returnTo=%2F
- group: commercial
  title: ''
  type: Pricing
  url: https://petraport.ai/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://petraport.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://petraport.ai/terms
coverage:
  checked: '2026-11-20'
  detail: Provider docs are public but no machine‑readable OpenAPI, AsyncAPI, GraphQL or gRPC spec was found despite probing common spec endpoints.
  evidence:
  - status: 525
    url: https://api.petraport.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-20'
description: SoldByAI is an agent commerce platform for brands, enabling AI-driven product discovery, recommendation, and purchase path analysis. The service continuously tests real answers from leading AI engines, fixes errors at the source, and provides insights on how many orders AI brings. It offers merchants tools to get their products found, recommended, and sold through AI channels, with a focus on data privacy and compliance.
image: https://soldby.ai/api/og?title=Get+in+front+of+AI+shopping&subtitle=Get+recommended.+Get+bought.+Know+where+orders+came+from.
layout: provider
modified: '2026-11-20'
name: SoldByAI
nav: Providers
network: true
overview: 'SoldByAI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Commerce, Marketing, Privacy, and Analytics.


  SoldByAI''s developer surface includes engineering blog, pricing, and 10 more developer resources.'
plans:
- name: SoldByAI Plans Pricing
  plan_count: 4
  slug: petraport-ai-plans-pricing
random_paper: 0
score:
  band: emerging
  composite: 18.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 19.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.32
  coverage:
    artifact_dirs: 11
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SoldByAI Domain Security
  slug: petraport-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: petraport-ai
tags:
- Artificial Intelligence
- Commerce
- Marketing
- Privacy
- Analytics
- Company
website: https://petraport.ai/
---
