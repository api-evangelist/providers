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
- group: company
  title: ''
  type: Website
  url: https://pascalailabs.com
- group: other
  title: ''
  type: Product
  url: https://pascalailabs.com/product
- group: auth
  title: ''
  type: Security
  url: https://pascalailabs.com/security
- group: auth
  title: ''
  type: Compliance
  url: https://pascalailabs.com/security
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pascalailabs.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pascalailabs.com/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://pascalailabs.com/news
- group: start
  title: ''
  type: SignUp
  url: https://alpha.pascalailabs.com
- group: auth
  href: https://artifacts.apis.io/pascalailabs/security/pascalailabs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pascalailabs-domain-security.yml
- group: design
  href: https://artifacts.apis.io/pascalailabs/conformance/pascalailabs-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pascalailabs-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pascalailabs/llms/pascalailabs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pascalailabs-llms.txt
- group: commercial
  href: https://artifacts.apis.io/pascalailabs/terms/pascalailabs-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/pascalailabs-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/pascalailabs/privacy/pascalailabs-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pascalailabs-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/pascalailabs/compliance/pascalailabs-compliance.yml
  title: ''
  type: Attestations
  url: compliance/pascalailabs-compliance.yml
- group: other
  href: https://artifacts.apis.io/pascalailabs/eligibility/pascalailabs-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/pascalailabs-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/pascalailabs/ai-preferences/pascalailabs-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/pascalailabs-ai-preferences.yml
created: '2026-07-17'
description: Pascal AI (Pascal AI Labs) is an institutional-finance AI company building context-driven, MCP-native research agents that turn enterprise and market data into investment insights for hedge funds, asset managers, investment banks, and private-markets firms. Pascal sits inside Excel, PowerPoint, Word, email, and the browser through an Agent Control Center, ships 25+ pre-built research agents, maintains a persistent knowledge graph and memory across every document a team has touched, and returns fully cited outputs with RBAC enforcement. It deploys inside the customer VPC or on-premises and exposes an enterprise API & SDK (Python, TypeScript, REST) plus finance-ready MCP connectors. Founded in 2024 in Bangalore, Pascal AI raised a $3.1M seed round in 2025 led by Kalaari Capital with Norwest Venture Partners, Antler, and Info Edge Ventures. It publishes SOC 2 Type II, ISO 27001, and GDPR compliance. No public API specification or developer portal is published; developer surfaces
  are gated to enterprise customers.
image: https://pascalailabs.com/favicon.ico
layout: provider
modified: '2026-07-20'
name: Pascal AI
nav: Providers
network: true
overview: 'Pascal AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Financial Services, Investment Research, and AI Agents.


  Pascal AI''s developer surface includes engineering blog, signup flow, and 14 more developer resources.'
random_paper: 8
score:
  band: emerging
  composite: 20.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.99
      facet: regulatory
      mean: 15.1
      score: 21.7
      weight: 0.15
    base: 19.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.63
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 20.6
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
    score: 21.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pascalailabs/pascalailabs-2026-08-07T191524.png
security:
- kind: domain-security
  name: Pascal AI Domain Security
  slug: pascalailabs-domain-security
  summary_line: TLSv1.3 · DMARC
slug: pascalailabs
tags:
- Company
- Artificial Intelligence
- Financial Services
- Investment Research
- AI Agents
- MCP
- Fintech
- Enterprise
website: https://pascalailabs.com
---
