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
    event_surface_described: documented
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 4.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Neoflo provides AI‑native finance automation APIs documented at the developer portal.
  name: Neoflo API
  slug: neoflo-api
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/neofloai/vendors/neofloai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/neofloai-vendors.yml
- group: agent
  href: https://artifacts.apis.io/neofloai/llms/neofloai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/neofloai-llms.txt
- group: other
  href: https://artifacts.apis.io/neofloai/a2a/neofloai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/neofloai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/neofloai/well-known/neofloai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/neofloai-well-known.yml
- group: other
  href: https://artifacts.apis.io/neofloai/hosts/neofloai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/neofloai-hosts.yml
- group: design
  title: ''
  type: Webhooks
  url: https://neoflo.ai/resources/glossary/webhook
- group: commercial
  title: ''
  type: Pricing
  url: https://neoflo.ai/why-neoflo/pricing
- group: docs
  title: ''
  type: APIReference
  url: https://docs.neoflo.ai/reference/fields
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.neoflo.ai/onboarding/sign-in
- group: docs
  title: ''
  type: Documentation
  url: https://docs.neoflo.ai/
- group: auth
  href: https://artifacts.apis.io/neofloai/security/neofloai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/neofloai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/neofloai/security/neofloai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/neofloai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://neoflo.ai/
- group: company
  title: ''
  type: Blog
  url: https://neoflo.ai/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://neoflo.ai/legal/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://neoflo.ai/legal/terms-and-conditions
coverage:
  checked: '2026-12-23'
  detail: No OpenAPI/AsyncAPI/GraphQL spec found at the API host; only 404 responses for common spec URLs.
  evidence:
  - status: 404
    url: https://api.neoflo.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-23'
description: Neoflo.ai is an AI-native finance partner that transforms accounts payable, accounts receivable, and month‑end close processes. Leveraging large‑language models and domain‑specific agents, it automates routine financial tasks, provides real‑time insights, and augments finance teams with forward‑deployed accountants. The platform offers private tables for CFOs, integrates with ERP systems like SAP, Oracle, NetSuite, and Workday, and delivers a secure, cloud‑based solution for modern finance operations.
image: https://framerusercontent.com/images/F4GQYhdhej5DXwb3kufakP2NsQ.png
layout: provider
modified: '2026-12-23'
name: Neoflo.ai
nav: Providers
network: true
overview: 'Neoflo.ai is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Artificial Intelligence, Automation, Accounts Payable, and Accounts Receivable.


  Neoflo.ai''s developer surface includes pricing, API reference, getting-started guide, documentation, engineering blog, and 11 more developer resources.'
random_paper: 5
score:
  band: emerging
  composite: 19.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 19.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.65
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 64.3
    operational_transparency: 7.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Neoflo.ai Domain Security
  slug: neofloai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Neoflo.ai Trust Center
  slug: neofloai-trust-center
  summary_line: trust center published
slug: neofloai
tags:
- Finance
- Artificial Intelligence
- Automation
- Accounts Payable
- Accounts Receivable
- ERP Integration
website: https://neoflo.ai/
---
