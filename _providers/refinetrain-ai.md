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
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/refinetrain-ai/hosts/refinetrain-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/refinetrain-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/refinetrain-ai/vendors/refinetrain-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/refinetrain-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/refinetrain-ai/security/refinetrain-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/refinetrain-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.refinetrain.ai/
coverage:
  checked: '2026-12-23'
  detail: refinetrain.ai is a single-page services site for a founder-led custom AI agent studio whose only call to action is a Book-a-call form; it links no docs, API, SDK, GitHub or developer pages, its sitemap lists only the homepage, and api.refinetrain.ai does not resolve.
  evidence:
  - status: 200
    url: https://www.refinetrain.ai/
  - status: 200
    url: https://www.refinetrain.ai/sitemap.xml
  - status: 404
    url: https://www.refinetrain.ai/llms.txt
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: 'Refine Train (refinetrain.ai) is a Y Combinator-backed, Singapore-based, founder-led studio that designs, builds and runs custom agentic AI systems for enterprises: customer-support QA agents that grade conversations against a client''s own scorecard, self-maintaining knowledge bases that detect duplicate and contradictory articles, contract and policy compliance checks that cite exact policy lines, Shopify shopping assistants and WhatsApp field-inspection agents. It sells bespoke engagements booked through a contact form and publishes no public API, SDK or developer program.'
image: https://refinetrain.ai/assets/refine-train-social-card.png
layout: provider
modified: '2026-12-23'
name: Refine Train
nav: Providers
network: true
overview: Refine Train is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Agents, Automation, and Customer Service.
random_paper: 22
score:
  band: minimal
  composite: 2.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.95
      facet: regulatory
      mean: 15.1
      score: 2.1
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.87
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Refine Train Domain Security
  slug: refinetrain-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: refinetrain-ai
tags:
- Company
- Artificial Intelligence
- AI Agents
- Automation
- Customer Service
- Knowledge Management
- Compliance
- Y Combinator
website: https://www.refinetrain.ai/
---
