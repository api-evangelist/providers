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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: AI-driven virtual leasing agents API
  name: Uniti AI API
  slug: uniti-ai-api
artifact_total: 3
common:
- group: auth
  title: ''
  type: Compliance
  url: https://trust.getuniti.com/
- group: agent
  href: https://artifacts.apis.io/uniti-ai/llms/uniti-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/uniti-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/uniti-ai/well-known/uniti-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/uniti-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/uniti-ai/hosts/uniti-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/uniti-ai-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getuniti.com/legal/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getuniti.com/legal/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://getuniti.com/company/blog
- group: auth
  href: https://artifacts.apis.io/uniti-ai/security/uniti-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/uniti-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/uniti-ai/security/uniti-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/uniti-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getuniti.com
coverage:
  checked: '2026-12-25'
  detail: The provider’s website presents documentation but no machine‑readable OpenAPI/AsyncAPI/GraphQL spec was found.
  evidence:
  - status: 404
    url: https://getuniti.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-24'
description: Uniti AI provides AI‑driven virtual leasing agents for real‑estate operators, automating inbound calls, texts, emails and chats across voice, SMS, WhatsApp and web. Their platform integrates with property‑management and CRM systems to qualify leads, schedule tours and handle support, aiming to boost revenue and reduce response times for self‑storage, multifamily, co‑working and other real‑estate verticals.
image: https://framerusercontent.com/images/tuqHcgLQ7aOfozJtoKV0ogOo8.jpg
layout: provider
modified: '2026-12-24'
name: Uniti AI
nav: Providers
network: true
overview: 'Uniti AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include AI Agents, Real Estate, Property Management, Customer Service, and Payments.


  Uniti AI''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 0
score:
  band: emerging
  composite: 12.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.81
      facet: regulatory
      mean: 19.5
      score: 14.1
      weight: 0.15
    base: 12.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.04
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 29.8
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
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Uniti AI Domain Security
  slug: uniti-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Uniti AI Trust Center
  slug: uniti-ai-trust-center
  summary_line: SOC 2, PCI DSS, HIPAA
slug: uniti-ai
tags:
- AI Agents
- Real Estate
- Property Management
- Customer Service
- Payments
website: https://getuniti.com
---
