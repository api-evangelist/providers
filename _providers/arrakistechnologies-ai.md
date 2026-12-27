---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/arrakistechnologies-ai/llms/arrakistechnologies-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/arrakistechnologies-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/arrakistechnologies-ai/hosts/arrakistechnologies-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/arrakistechnologies-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/arrakistechnologies-ai/vendors/arrakistechnologies-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/arrakistechnologies-ai-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.arrakistechnologies.ai/security
- group: auth
  href: https://artifacts.apis.io/arrakistechnologies-ai/security/arrakistechnologies-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/arrakistechnologies-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/arrakistechnologies-ai/security/arrakistechnologies-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/arrakistechnologies-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.arrakistechnologies.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.arrakistechnologies.ai/terms-of-service
- group: company
  title: ''
  type: Newsroom
  url: https://www.arrakistechnologies.ai/news
- group: company
  title: ''
  type: About
  url: https://www.arrakistechnologies.ai/about
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/arrakis-corp/
coverage:
  checked: '2026-12-09'
  detail: Arrakis sells forward-deployed AI agents behind a "Request a demo" mailto; its site (www.arrakistechnologies.ai, mirrored at arrakis.tech) and its 27-page llms.txt index name no API, docs, SDK or MCP surface, and api./docs. subdomains do not resolve.
  evidence:
  - status: 200
    url: https://www.arrakistechnologies.ai/
  - status: 200
    url: https://www.arrakistechnologies.ai/llms.txt
  - status: 200
    url: https://www.arrakistechnologies.ai/platform
  - status: 0
    url: https://api.arrakistechnologies.ai/
  - status: 404
    url: https://www.arrakistechnologies.ai/pricing
  reason: no-developer-program
  state: none
created: '2026-12-09'
description: Arrakis (Arrakis Technologies) is a European industrial-AI company that builds and runs AI agents inside real-world operations -- shipping, mining, energy, aerospace and defense, manufacturing and construction. Its Arrakis OS platform connects a customer's ERPs and unstructured data into a 'context twin' and runs agents in workflow harnesses with permissions, approvals and an audit trail, deployed in the customer's cloud or on-prem by forward-deployed engineers. It publishes no public API, SDK or developer program.
image: https://cdn.sanity.io/images/tve13hzb/production/4117e0654d4e57896e0cdd3dbbdb6077583de315-1200x630.png?w=1200&h=630&fm=jpg&q=82&fit=crop&auto=format
layout: provider
modified: '2026-12-09'
name: Arrakis
nav: Providers
network: true
overview: Arrakis is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Agents, Industrial, and Enterprise Software.
plans:
- name: Arrakis Plans Pricing
  plan_count: 0
  slug: arrakistechnologies-ai-plans-pricing
random_paper: 0
score:
  band: minimal
  composite: 9.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.01
      facet: regulatory
      mean: 15.1
      score: 15.0
      weight: 0.15
    base: 9.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.91
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 9.5
  previous_composite: 9.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Arrakis Domain Security
  slug: arrakistechnologies-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Arrakis Trust Center
  slug: arrakistechnologies-ai-trust-center
  summary_line: trust center published
slug: arrakistechnologies-ai
tags:
- Company
- Artificial Intelligence
- AI Agents
- Industrial
- Enterprise Software
website: https://www.arrakistechnologies.ai/
---
