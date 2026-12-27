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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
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
  score: 10.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/penguin-ai/llms/penguin-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/penguin-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/penguin-ai/well-known/penguin-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/penguin-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/penguin-ai/hosts/penguin-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/penguin-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/penguin-ai/vendors/penguin-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/penguin-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.penguinai.co/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.penguinai.co/privacy
- group: other
  title: ''
  type: Leadership
  url: https://www.penguinai.co/blog-tag/leadership
- group: company
  title: ''
  type: Blog
  url: https://www.penguinai.co/blog
- group: auth
  href: https://artifacts.apis.io/penguin-ai/security/penguin-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/penguin-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.penguinai.co
coverage:
  checked: '2026-12-18'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract was found at the API host.
  evidence:
  - status: 404
    url: https://api.penguinai.co/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-18'
description: Penguin AI provides an AI-powered healthcare operating system called GwenOS, enabling payers, providers, and health services to automate prior authorization, coding, claims processing, and policy management. The platform integrates with EHRs, claims platforms, clearinghouses, and payer portals via connectors and APIs, offering AI Workers that read from and write back to these systems, reducing manual effort and improving accuracy. Penguin AI’s solution emphasizes security, governance, and customizable workflows for the healthcare industry.
image: https://cdn.prod.website-files.com/6ac802bf23cd14efc06fc120/6b0dbb004738e68e18889566_og-pink-home.jpg
layout: provider
modified: '2026-12-18'
name: Penguin AI
nav: Providers
network: true
overview: 'Penguin AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Healthcare, Artificial Intelligence, Automation, Claims Processing, and Prior Authorization.


  Penguin AI''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 5
score:
  band: minimal
  composite: 9.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.09
      facet: regulatory
      mean: 12.1
      score: 11.5
      weight: 0.15
    base: 9.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.48
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 11.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Penguin AI Domain Security
  slug: penguin-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: penguin-ai
tags:
- Healthcare
- Artificial Intelligence
- Automation
- Claims Processing
- Prior Authorization
- Company
website: https://www.penguinai.co
---
