---
access_model:
  confidence: low
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 6.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/opencomment-ai/authentication/opencomment-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/opencomment-ai-authentication.yml
- group: agent
  href: https://artifacts.apis.io/opencomment-ai/llms/opencomment-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/opencomment-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/opencomment-ai/well-known/opencomment-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/opencomment-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/opencomment-ai/hosts/opencomment-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/opencomment-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/opencomment-ai/vendors/opencomment-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/opencomment-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/opencomment-ai/security/opencomment-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/opencomment-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://opencomment.ai/
- group: start
  title: ''
  type: SignUp
  url: https://opencomment.ai/auth/sign-up
- group: commercial
  title: ''
  type: Pricing
  url: https://opencomment.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://opencomment.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://opencomment.ai/privacy
- group: operate
  title: ''
  type: Support
  url: https://opencomment.ai/support
coverage:
  checked: '2026-11-20'
  detail: The provider's documentation site renders via JavaScript and offers no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL specifications.
  evidence:
  - status: 404
    url: https://api.opencomment.ai/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-19'
description: OpenComment AI, founded in 2024, provides a platform that surfaces public activity and context about prospects to help sales and marketing teams engage with personalized outreach. By aggregating LinkedIn posts, comments, and other public signals, it enables users to discover, monitor, and interact with relevant people, turning cold introductions into familiar conversations. The service includes a Chrome extension, automated monitoring, and campaign tools to improve response rates and streamline outreach workflows.
image: https://opencomment.ai/en/opengraph-image?b6acbf71af441eda
layout: provider
modified: '2026-11-19'
name: OpenComment AI
nav: Providers
network: true
overview: 'OpenComment AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Sales, Marketing, Outreach, and Artificial Intelligence.


  OpenComment AI''s developer surface includes authentication, signup flow, pricing, support, and 8 more developer resources.'
random_paper: 36
score:
  band: emerging
  composite: 16.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 16.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.06
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: OpenComment AI Authentication
  slug: opencomment-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: OpenComment AI Domain Security
  slug: opencomment-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: opencomment-ai
tags:
- Company
- Sales
- Marketing
- Outreach
- Artificial Intelligence
website: https://opencomment.ai/
---
